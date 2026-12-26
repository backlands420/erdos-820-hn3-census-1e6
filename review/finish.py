import pickle, numpy as np
N=10**8
s=np.ones(N+1,dtype=bool); s[:2]=False; s[4::2]=False
for i in range(3,int(N**.5)+1,2):
    if s[i]: s[i*i::2*i]=False
P=np.nonzero(s)[0].astype(np.uint64); print(len(P))
raw=pickle.load(open('raw.pkl','rb'))
f=open('results.csv','w'); f.write('n,gcd_is_1,gcd_bitlength,small_prime\n')
for n,bl,g in raw:
    if bl==0: f.write(f"{n},1,0,\n"); continue
    limbs=[]; x=g
    while x: limbs.append(x&0xFFFFFFFF); x>>=32
    r=np.zeros(len(P),dtype=np.uint64)
    for l in reversed(limbs):
        r=((r<<np.uint64(32))+np.uint64(l))%P
    idx=np.nonzero(r==0)[0]
    sp=int(P[idx[0]]) if len(idx) else ''
    f.write(f"{n},0,{bl},{sp}\n")
f.close()
