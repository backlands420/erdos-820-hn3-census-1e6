# witnesses: primes p<=B with L_p=lcm(ord_p(2),ord_p(3)) <= N ; mark multiples of L_p
import numpy as np, sys, math
N=int(sys.argv[1]); B=int(sys.argv[2])
spf=np.zeros(B+1,dtype=np.int32)
for i in range(2,int(B**0.5)+1):
    if spf[i]==0:
        idx=np.arange(i*i,B+1,i); sub=spf[idx]; spf[idx[sub==0]]=i
isprime=(spf==0); isprime[:2]=False
primes=np.nonzero(isprime)[0]
def factors(m):
    f=[]
    while m>1:
        q=int(spf[m]) or m
        f.append(q)
        while m%q==0: m//=q
    return f
def order(a,p,fs,pm1):
    o=pm1
    for q in fs:
        while o%q==0 and pow(a,o//q,p)==1: o//=q
    return o
wit=np.zeros(N+1,dtype=np.int64)
for p in primes.tolist():
    if p<5: continue
    pm1=p-1
    fs=factors(pm1)
    o2=order(2,p,fs,pm1)
    if o2>N: continue
    o3=order(3,p,fs,pm1)
    L=o2*o3//math.gcd(o2,o3)
    if L>N: continue
    sl=wit[L::L]
    sl[sl==0]=p
np.save('wit.npy',wit)
print('marked',int((wit[1:]>0).sum()),'of',N)
