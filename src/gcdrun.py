import numpy as np, gmpy2, multiprocessing as mp, sys, os
wit=np.load('wit.npy'); N=len(wit)-1
todo=[n for n in range(1,N+1) if wit[n]==0]
CH=1000
def work(chunk):
    out=[]
    for n in chunk:
        g=gmpy2.gcd(gmpy2.mpz(2)**n-1, gmpy2.mpz(3)**n-1)
        out.append((n,0 if g==1 else int(g.bit_length())))
    return out
if __name__=='__main__':
    chunks=[todo[i:i+CH] for i in range(0,len(todo),CH)]
    with mp.Pool(4) as pool, open('gcd_results.txt','w') as f:
        for k,res in enumerate(pool.imap(work,chunks)):
            for n,b in res: f.write(f"{n} {b}\n")
            f.flush()
            if k%20==0: print(k,len(chunks),res[-1][0],flush=True)
    open('DONE','w').write('ok')
