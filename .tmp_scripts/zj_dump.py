import sys, fitz, re
src, out, start_kw, end_kw, maxpages = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
doc = fitz.open(src)
texts = [p.get_text() for p in doc]
print('pages', len(texts))
# find start page: first page after TOC (>p3) containing start_kw as heading
s = next((i for i,t in enumerate(texts) if i>3 and start_kw in t), 0) if start_kw!='-' else 0
e = next((i for i,t in enumerate(texts) if i>s+2 and end_kw in t), min(len(texts), s+maxpages)) if end_kw!='-' else len(texts)
e = min(e+1, s+maxpages, len(texts))
print('range', s+1, e)
with open(out,'w') as f:
    f.write(f'# {src.split("/")[-1]} (fitz pages {s+1}-{e})\n\n')
    for i in range(s,e):
        f.write(f'\n\n<!-- p{i+1} -->\n'+texts[i])
