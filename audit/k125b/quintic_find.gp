default(parisize, 10^9);
forprime(q=11, 3000, if(q%5==1, f=polsubcyclo(q,5); b=bnfinit(f,1); h=b.no; if(h>1, print(q," ",h," ",factor(h)))));
