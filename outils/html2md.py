"""Extraire <main> en markdown propre. Suffisant pour ces pages : titres, paragraphes,
listes, tableaux, liens, code, gras/italique."""
import re, html, sys

def conv(src: str) -> str:
    m = re.search(r'(?is)<main\b[^>]*>(.*?)</main>', src)
    t = m.group(1) if m else src
    t = re.sub(r'(?is)<(script|style|nav|svg|form|button)\b[^>]*>.*?</\1>', '', t)
    t = re.sub(r'(?is)<!--.*?-->', '', t)

    def cell(c):
        return re.sub(r'\s+', ' ', re.sub(r'(?s)<[^>]+>', '', c)).strip()

    def table(mt):
        rows = re.findall(r'(?is)<tr\b[^>]*>(.*?)</tr>', mt.group(1))
        out, head = [], True
        for r in rows:
            cells = [html.unescape(cell(c)) for c in re.findall(r'(?is)<t[hd]\b[^>]*>(.*?)</t[hd]>', r)]
            if not cells: continue
            out.append('| ' + ' | '.join(cells) + ' |')
            if head:
                out.append('|' + '|'.join([' --- '] * len(cells)) + '|')
                head = False
        return '\n\n' + '\n'.join(out) + '\n\n'
    t = re.sub(r'(?is)<table\b[^>]*>(.*?)</table>', table, t)

    t = re.sub(r'(?is)<pre\b[^>]*>(.*?)</pre>',
               lambda m: '\n\n```\n' + html.unescape(re.sub(r'(?s)<[^>]+>', '', m.group(1))).strip() + '\n```\n\n', t)
    t = re.sub(r'(?is)<code\b[^>]*>(.*?)</code>',
               lambda m: '`' + re.sub(r'(?s)<[^>]+>', '', m.group(1)).strip() + '`', t)
    for n in range(1, 7):
        t = re.sub(r'(?is)<h%d\b[^>]*>(.*?)</h%d>' % (n, n),
                   lambda m: '\n\n' + '#' * n + ' ' + re.sub(r'(?s)<[^>]+>', '', m.group(1)).strip() + '\n\n', t)
    t = re.sub(r'(?is)<(strong|b)\b[^>]*>(.*?)</\1>', lambda m: '**' + re.sub(r'(?s)<[^>]+>', '', m.group(2)).strip() + '**', t)
    t = re.sub(r'(?is)<(em|i)\b[^>]*>(.*?)</\1>', lambda m: '*' + re.sub(r'(?s)<[^>]+>', '', m.group(2)).strip() + '*', t)
    t = re.sub(r'(?is)<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>',
               lambda m: '[' + re.sub(r'(?s)<[^>]+>', '', m.group(2)).strip() + '](' + m.group(1) + ')', t)
    t = re.sub(r'(?is)<li\b[^>]*>(.*?)</li>', lambda m: '\n- ' + re.sub(r'(?s)<[^>]+>', '', m.group(1)).strip(), t)
    t = re.sub(r'(?is)</(p|div|ul|ol|section|blockquote)>', '\n\n', t)
    t = re.sub(r'(?s)<[^>]+>', '', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip() + '\n'

if __name__ == '__main__':
    sys.stdout.write(conv(open(sys.argv[1], errors='ignore').read()))
