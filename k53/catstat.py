import sys, flint, time, math
Y=float(sys.argv[2]); LP=float(sys.argv[3])
cats={}; tf={}
for line in open(sys.argv[1]):
    if line.startswith("#"): continue
    m=int(line.split("|")[3])
    if m==1: c="m=1"
    elif m<Y*Y: c="prime<Y^2" + (" <LP" if m<LP else " >=LP")
    else:
        t=time.time(); pr=flint.fmpz(m).is_prime()
        if pr: c="prime" + (" <LP" if m<LP else " >=LP")
        else:
            fc=flint.fmpz(m).factor(); c="comp%d"%len(fc)+(" ok" if all(int(q)<LP for q,e in fc) else " bad")+" %dbits"%(10*(m.bit_length()//10))
        tf[c]=tf.get(c,0)+time.time()-t
    cats[c]=cats.get(c,0)+1
for c in sorted(cats): print("%-25s %6d  time %.2fs"%(c,cats[c],tf.get(c,0)))
