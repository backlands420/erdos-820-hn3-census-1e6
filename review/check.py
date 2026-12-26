import sys, gmpy2
from gmpy2 import mpz
from multiprocessing import Pool
def work(n):
    g = gmpy2.gcd((mpz(1)<<n)-1, mpz(3)**n-1)
    return n, int(g.bit_length()) if g != 1 else 0, g
def main():
    ns = [int(x) for x in open('/home/user/w/820/blind_list.txt').read().split()]
    out = []
    with Pool(3) as p:
        for n, bl, g in p.imap(work, ns, chunksize=1):
            out.append((n, bl, g))
            if g != 1: print(n, bl, flush=True)
    import pickle
    pickle.dump([(n,bl,int(g) if bl and bl<200000 else None) for n,bl,g in out], open('raw.pkl','wb'))
    with open('results_raw.csv','w') as f:
        f.write('n,gcd_is_1,gcd_bitlength\n')
        for n,bl,g in out: f.write(f"{n},{1 if g==1 else 0},{bl}\n")
    print(len(ns), sum(1 for o in out if o[2]==1))
main()
