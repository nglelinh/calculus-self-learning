import re,sys
s=open(sys.argv[1],errors='ignore').read().replace('\r','\n')
d={}
for m in re.finditer(r'Animation (\d+)[^|\n]*\|[^|\n]*\| *(\d+)/(\d+)',s):
    d[int(m.group(1))]=int(m.group(3))
n=max(int(x) for x in re.findall(r"Animation (\d+)", s))+1 if d else 0
tot=[d.get(i,0) for i in range(n)]
print(n, sum(tot))
k=int(sys.argv[2]); target=sum(tot)/k; cuts=[0]; acc=0
for i,t in enumerate(tot):
    acc+=t
    if acc>=target*len(cuts) and len(cuts)<k: cuts.append(i+1)
cuts.append(n)
print(' '.join(f"{a},{b-1}" for a,b in zip(cuts,cuts[1:])))
