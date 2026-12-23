import cypari2, re
pari=cypari2.Pari()
iv=[]
for l in open('luf_lines.txt'):
    m=re.match(r'# luf p=59 \[(\d+), (\d+)\): ell = 1 mod 59 checked (\d+)',l); iv.append((int(m.group(1)),int(m.group(2)),int(m.group(3))))
iv.sort(); tot=0; bad=0
for a,b,n in iv:
    c=int(pari('my(c=0); forprimestep(q=%d, %d, Mod(1,118), c++); c'%(a,b-1)))
    tot+=c
    if c!=n: bad+=1; print("MISMATCH",a,b,n,c)
print("intervals",len(iv),"total",tot,"mismatches",bad)
