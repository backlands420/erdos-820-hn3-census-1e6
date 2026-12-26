import numpy as np
wit=np.load('wit.npy'); N=len(wit)-1
good=np.zeros(N+1,dtype=bool); extra_bad=[]
for line in open('gcd_results.txt'):
    n,b=map(int,line.split())
    if b==0: good[n]=True
    else: extra_bad.append((n,b))
idx=np.nonzero(good)[0]
print('N',N,'good count',len(idx),'bad by witness',int((wit[1:]>0).sum()),'bad by gcd only',len(extra_bad))
for k in range(1,7): print('count n<=10^%d:'%k,int((idx<=10**k).sum()))
gaps=np.diff(idx); i=gaps.argmax(); print('largest gap',gaps[i],'after n=',idx[i])
print('first good:',idx[:12].tolist(),'last good:',idx[-5:].tolist())
print('bad-by-gcd-only first 10:',extra_bad[:10])
open('good_n.txt','w').write('\n'.join(map(str,idx.tolist())))
open('bad_witness.txt','w').write('\n'.join(f"{n} {wit[n]}" for n in range(1,N+1) if wit[n]>0))
open('bad_gcd_only.txt','w').write('\n'.join(f"{n} {b}" for n,b in extra_bad))
