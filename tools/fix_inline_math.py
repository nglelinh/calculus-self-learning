import sys,re
# Protect kramdown escapes inside single-dollar inline math: \{ \} \\ \| \#
def fix_seg(m):
    s=m.group(0)
    s=s.replace('\\\\','\x00')          # \\ -> placeholder
    s=s.replace('\\{','\\lbrace ').replace('\\}','\\rbrace ')
    s=s.replace('\\|','\\Vert ').replace('\\#','\\\\#')
    s=s.replace('\x00','\\\\\\\\')      # placeholder -> \\\\ (kramdown outputs \\)
    return s
pat=re.compile(r'(?<![\\$])\$(?!\$)(?:[^$\\]|\\.)+?\$(?!\$)')
for p in sys.argv[1:]:
    txt=open(p).read()
    if '\\\\\\\\' in txt: print('skip (already fixed?)',p); continue
    out=[];inblock=False;front=0
    for l in txt.split('\n'):
        s=l.strip()
        if s=='---' and front<2: front+=1; out.append(l); continue
        if front<2: out.append(l); continue
        if inblock:
            out.append(l)
            if s.endswith('$$'): inblock=False
            continue
        if s.startswith('$$'):
            out.append(l)
            if not (s.endswith('$$') and len(s)>4): inblock=True
            continue
        out.append(pat.sub(fix_seg,l))
    open(p,'w').write('\n'.join(out))
