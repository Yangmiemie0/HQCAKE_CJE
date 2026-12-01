from pathlib import Path
import re

root = Path(__file__).resolve().parent
s = (root/'sections'/'00_abstract.tex').read_text(encoding='utf-8-sig')
body = re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}', s, re.S).group(1)
keywords = s.split(r'\textbf{Keywords:}', 1)[1].strip()
front = '\\abstract{' + re.sub(r'\s+', ' ', body).strip() + '}\n'
front += '\\keywords{' + re.sub(r'\s+', ' ', keywords) + '}\n'
(root/'sections'/'00_frontmatter_cje.tex').write_text(front, encoding='utf-8')

s = (root/'references.bib').read_text(encoding='utf-8-sig')
def convert(m):
    key, body = m.groups()
    institution = re.search(r'institution\s*=\s*\{([^\n]+)\}', body)
    number = re.search(r'number\s*=\s*\{([^\n]+)\}', body)
    how = institution.group(1) if institution else ''
    if number:
        how += ', ' + number.group(1)
    return '@misc{' + key + ',\n  howpublished = {' + how + '},' + body
s = re.sub(r'@techreport\{([^,]+),(.*?)(?=\n@|\Z)', convert, s, flags=re.S|re.I)
(root/'references_cje.bib').write_text(s, encoding='utf-8')
