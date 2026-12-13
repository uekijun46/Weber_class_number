import sys,time,numpy as np, ctypes
src=open("span_search_c.py").read()
src=src.split("B=max(1,200000")[0]          # setup only
sys.argv=["x","53","1","7","200:0","1e6","1e10","/dev/null","--lp3"]
exec(src)
Is=[]; 
for I in supports():
    Is.append(I)
    if len(Is)==625: break
I=np.ascontiguousarray(np.array(Is,dtype=np.int32)); S=len(Is)
out=np.zeros((S*len(sg)*len(cs),NL),dtype=np.uint32)
t=time.time()
lib.norms(N,K,P_(la,ctypes.c_uint32),P_(mua,ctypes.c_uint64),P_(Ra,ctypes.c_uint32),S,w,P_(I,ctypes.c_int32),len(sg),P_(sga,ctypes.c_int32),
              len(cs),P_(csa,ctypes.c_int32),P_(inva,ctypes.c_uint32),NL,P_(Lka,ctypes.c_uint32),P_(Lkmod,ctypes.c_uint32),P_(out,ctypes.c_uint32))
dt=time.time()-t
print("K=%d elements %d C norms %.3f us/elt"%(K,len(out),dt/len(out)*1e6))
t=time.time(); by=out.tobytes(); st=4*NL
acc=[int.from_bytes(by[i*st:(i+1)*st],"little") for i in range(len(out))]
print("to int %.3f us/elt"%((time.time()-t)/len(out)*1e6))
import math
print("log10 Mc",math.log10(Mc), "median log10 |N|", sorted(math.log10(max(2,min(x,Mc-x))) for x in acc)[len(acc)//2])
