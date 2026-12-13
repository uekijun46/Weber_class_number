import pickle,sys
a=pickle.load(open(sys.argv[1],"rb")); b=pickle.load(open(sys.argv[2],"rb"))
key=lambda r:(r[0],tuple(r[1]),r[2],r[3] if not isinstance(r[3],tuple) else tuple(sorted(r[3])))
A=set(map(key,a)); B=set(map(key,b))
print("old %d new %d common %d only-old %d only-new %d"%(len(A),len(B),len(A&B),len(A-B),len(B-A)))
for r in list(A-B)[:3]: print("only old",r)
for r in list(B-A)[:3]: print("only new",r)
