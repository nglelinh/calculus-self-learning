import sys,re
for p in sys.argv[1:]:
    L=open(p).read().split('\n'); out=[]; i=0; inblock=False
    def blank_before():
        if out and out[-1].strip()!='': out.append('')
    for idx,l in enumerate(L):
        s=l.strip()
        if not inblock and s.startswith('$$'):
            single = s.endswith('$$') and len(s)>4
            blank_before(); out.append(l)
            if single:
                if idx+1<len(L) and L[idx+1].strip()!='' : out.append('')
            else: inblock=True
            continue
        if inblock:
            out.append(l)
            if s.endswith('$$'):
                inblock=False
                if idx+1<len(L) and L[idx+1].strip()!='': out.append('')
            continue
        out.append(l)
    open(p,'w').write('\n'.join(out))
