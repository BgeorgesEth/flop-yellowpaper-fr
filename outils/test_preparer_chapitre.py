#!/usr/bin/env python3
# SPDX-License-Identifier: CC-BY-4.0
"""Tests de preparer-chapitre.py : python3 outils/test_preparer_chapitre.py"""

import contextlib
import importlib.util
import io
import json
import math
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("chapitre", Path(__file__).with_name("preparer-chapitre.py"))
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


def phrases(marque: str, n: int) -> str:
    return "\n\n".join(f"- **{marque}.{i}** The miner MUST keep {i} receipts for each settlement window it serves." for i in range(n))


def en(n: int) -> str:
    return (c.RACINE / "morceaux" / "en" / f"{n:03d}.md").read_text(encoding="utf-8")


class Format(unittest.TestCase):
    def setUp(self):
        self.textes = {n: phrases(f"X{n}", 25) for n in range(500, 506)}
        self.fiches = c.construire(self.textes, "Texte déjà validé.")
        self.d = [f["fiche"] for f in self.fiches]

    def test_chaque_texte_est_donne_une_seule_fois(self):
        tout = c.SEPARATEUR.join(d["consigne"] for d in self.d)
        for texte in self.textes.values():
            self.assertEqual(tout.count(texte), 1)
        self.assertEqual(tout.count("Règles de traduction"), 1)
        self.assertEqual(tout.count("Texte déjà validé."), 1)
        self.assertTrue(all(len(d["consigne"]) < 1000 for d in self.d[1:]))

    def test_ordre_et_nombre_des_questions(self):
        self.assertEqual([d["role"] for d in self.d], ["traduction"] * 6 + ["controle"] * 2 + ["correction"])
        self.assertEqual([d["passages"] for d in self.d if d["role"] == "controle"], [[1, 3], [4, 6]])   # chacun contrôlé une fois
        controle = next(d["consigne"] for d in self.d if d["role"] == "controle")
        self.assertIn(c.FIN_CONTROLE, controle)
        self.assertNotIn("AUCUNE ERREUR", controle)       # 24/12/2026 : plus de sortie facile, un tableau est exigé

    def test_controles_par_tranches_de_quatre_passages_au_plus(self):
        d = [f["fiche"] for f in c.construire({500 + i: phrases(f"X{i}", 25) for i in range(14)})]
        tranches = [x["passages"] for x in d if x["role"] == "controle"]
        self.assertEqual(tranches[0][0], 1)
        self.assertEqual(tranches[-1][1], 14)
        self.assertTrue(all(b - a + 1 <= c.CONTROLE_PASSAGES for a, b in tranches))
        self.assertTrue(all(tranches[i][1] + 1 == tranches[i + 1][0] for i in range(len(tranches) - 1)))
        self.assertEqual([f["nom"] for f in self.fiches], sorted(f["nom"] for f in self.fiches))

    def test_questions_reperes_et_separateur_restent_intacts(self):
        questions = c.SEPARATEUR.join(d["consigne"] for d in self.d).split(c.SEPARATEUR)
        self.assertEqual(questions, [d["consigne"] for d in self.d])
        self.assertTrue(self.d[0]["consigne"].startswith(self.d[0]["contexte"]))
        self.assertEqual({d["contexte_de"] for d in self.d[1:]}, {self.fiches[0]["nom"]})
        self.assertFalse(any(isinstance(d["morceau"], int) for d in self.d))     # recevoir-tout.py ne les prend pas pour des morceaux

    def test_plusieurs_petits_morceaux_dans_un_passage(self):
        fiches = c.construire({n: phrases(f"Y{n}", 8) for n in (500, 501)})
        self.assertEqual([b["nom"] for b in fiches[0]["fiche"]["blocs"]], ["500", "501"])

    def test_tout_morceau_reel_se_decoupe_a_la_taille_d_une_reponse(self):
        maxi, trop_longs = c.passage_max(c.JETONS_REPONSE), []
        for f in sorted((c.RACINE / "morceaux" / "en").glob("*.md")):
            if any(len(b["texte"]) > maxi for b in c.blocs_du_morceau(int(f.stem), f.read_text(encoding="utf-8").strip(), maxi)):
                trop_longs.append(f.stem)
        self.assertEqual(trop_longs, [])

    def test_un_passage_tient_dans_la_reponse(self):
        for d in self.d:
            if d["role"] == "traduction":
                self.assertLess(d["car_en"] * 1.30 / c.CAR_CONTROLE, d["max_jetons"])


class Budget(unittest.TestCase):
    def test_formule_gn(self):
        self.assertAlmostEqual(c.gn(1200), 29.54 * 1200 + 0.0004096 * 1200 ** 2)
        self.assertLess(abs(c.gn(1200) - 36_000), 100)            # l'ordre de grandeur mesuré aujourd'hui

    def test_controle_identique_a_acheter_mjs(self):
        fiches = c.construire({500: phrases("X", 25), 501: phrases("Y", 25)})
        d, lignes = [f["fiche"] for f in fiches], c.budget(fiches)
        caracteres = len(d[0]["consigne"]) + d[0]["car_en"] * c.RATIO_FR_MAX + len(d[1]["consigne"])
        self.assertEqual(lignes[1]["controle"], math.ceil(caracteres / 3) + d[1]["max_jetons"])
        self.assertAlmostEqual(lignes[-1]["cumul"], sum(l["gn"] for l in lignes))

    def test_refus_contexte_trop_grand(self):
        # Grandes réponses : peu de questions, mais un contexte final au-delà de 38 000.
        with self.assertRaisesRegex(c.Refus, "contexte final"):
            c.construire({500 + i: phrases(f"X{i}", 115) for i in range(5)}, jetons_reponse=4300)

    def test_refus_trop_de_questions(self):
        with self.assertRaisesRegex(c.Refus, "questions"):
            c.construire({500 + i: phrases(f"X{i}", 25) for i in range(16)})   # 16 passages + 4 contrôles + 1 > 20 (24/12/2026)

    def test_refus_morceaux_non_consecutifs(self):
        with self.assertRaisesRegex(c.Refus, "se suivre"):
            c.construire({500: "a", 502: "b"})


class GardeFous(unittest.TestCase):
    @staticmethod
    def etat(etat, fr=None, jet=False):
        return {"etat": etat, "fr": fr, "a_un_premier_jet": jet}

    def test_jamais_retraduire_ni_racheter(self):
        etats = {1: self.etat("relu", "x"), 2: self.etat("à traduire", jet=True), 3: self.etat("à traduire")}
        for n in (1, 2):
            with self.assertRaisesRegex(c.Refus, "déjà traduit"):
                c.verifier_plage([n], etats, None)
        c.verifier_plage([3], etats, None)
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "yp-003-p01.reponse.txt").write_text("x", encoding="utf-8")
            with self.assertRaisesRegex(c.Refus, "yp-003-p01"):
                c.verifier_plage([3], etats, Path(t))

    def test_seul_le_francais_relu_et_contigu_est_donne(self):
        etats = {1: self.etat("relu", "un"), 2: self.etat("premier jet, pas encore relu", "deux"), 3: self.etat("relu", "trois"),
                 4: self.etat("relu", "quatre")}
        self.assertEqual(c.precedent_relu(5, etats), ("trois\n\nquatre", [3, 4]))
        self.assertEqual(c.precedent_relu(3, etats), ("", []))

    def test_jamais_dans_la_file_reelle(self):
        with self.assertRaisesRegex(c.Refus, "file réelle"):
            c.verifier_sortie(Path("~/Documents/Technocore-preuves/taches"))


class Retour(unittest.TestCase):
    def test_reponse_coupee_repere_oublie_et_bloc_en_trop(self):
        f = c.FIN_TRADUCTION
        self.assertEqual(c.decouper_reponse(f"[[046]]\nUn\n**[[047]]**\nDeux\n{f}\nbla", ["046", "047"], f), ({"046": "Un", "047": "Deux"}, True))
        self.assertEqual(c.decouper_reponse("[[046]]\nUn\n[[047]]\nDeu", ["046", "047"], f), ({"046": "Un"}, False))
        self.assertEqual(c.decouper_reponse(f"Un\n{f}", ["046"], f), ({"046": "Un"}, True))
        self.assertEqual(c.decouper_reponse(f"Un et deux\n{f}", ["046", "047"], f), ({}, True))
        self.assertEqual(c.decouper_reponse(f"[[099]]\nX\n{f}", ["046"], f), ({}, True))
        self.assertEqual(c.decouper_reponse("AUCUNE CORRECTION NÉCESSAIRE.", ["046"], c.FIN_CORRECTION), ({}, False))

    def test_l_anglais_revient_au_caractere_pres(self):
        """Un mineur parfait qui rendrait l'anglais : recomposer doit redonner les morceaux, y compris un morceau coupé."""
        plage = {n: en(n) for n in (155, 156)}                 # 156 : 4 704 caractères, coupé en plusieurs blocs
        fiches = c.construire(plage)
        self.assertTrue(any("-" in b["nom"] for f in fiches for b in f["fiche"].get("blocs", [])))
        maxi = c.passage_max(c.JETONS_REPONSE)
        source = {b["nom"]: b["texte"] for n, t in plage.items() for b in c.blocs_du_morceau(n, t.strip(), maxi)}
        with tempfile.TemporaryDirectory() as t:
            dossier, sortie = Path(t) / "in", Path(t) / "out"
            dossier.mkdir()
            for f in fiches:
                d = f["fiche"]
                (dossier / f"{f['nom']}.json").write_text(json.dumps(d), encoding="utf-8")
                if d["role"] == "traduction":
                    texte = "\n\n".join(f"[[{b['nom']}]]\n{source[b['nom']]}" for b in d["blocs"]) + "\n" + c.FIN_TRADUCTION
                elif d["role"] == "controle":
                    texte = f"155 | MUST keep | DOIT conserver | OK\n{c.FIN_CONTROLE}"
                else:
                    texte = f"[[155]]\nCorrigé.\n{c.FIN_CORRECTION}"
                (dossier / f"{f['nom']}.reponse.txt").write_text(texte, encoding="utf-8")
            c.recomposer(dossier, sortie)
            for n, original in plage.items():
                self.assertEqual((sortie / f"{n:03d}.md").read_text(encoding="utf-8").split(), original.split())
            self.assertEqual((sortie / "155.corrige.md").read_text(encoding="utf-8"), "Corrigé.\n")
            self.assertFalse((sortie / "156.corrige.md").exists())


class LigneDeCommande(unittest.TestCase):
    def test_un_morceau_deja_traduit_est_refuse_et_rien_n_est_ecrit(self):
        with tempfile.TemporaryDirectory() as t, contextlib.redirect_stderr(io.StringIO()) as erreur:
            self.assertEqual(c.principal(["44", "--sortie", t]), 1)
            self.assertEqual(list(Path(t).iterdir()), [])
        self.assertIn("déjà traduit", erreur.getvalue())


if __name__ == "__main__":
    unittest.main()
