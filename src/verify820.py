# Verifies the census: python3 verify820.py good_n.txt bad_witness.txt bad_gcd_only.txt [sample_size]
# (1) every bad_witness row (n,p): p>=5 prime divides both 2^n-1 and 3^n-1  (pow(2,n,p)==1 and pow(3,n,p)==1)
# (2) good/bad/gcd-only partition 1..N with no overlap
# (3) a random sample of good n and gcd-only n recomputed with exact big-integer gcd
import sys,random,gmpy2
good=set(map(int,open(sys.argv[1]).read().split()))
bw=[tuple(map(int,l.split())) for l in open(sys.argv[2])]
go={int(l.split()[0]):int(l.split()[1]) for l in open(sys.argv[3])}
k=int(sys.argv[4]) if len(sys.argv)>4 else 200
bad=0
for n,p in bw:
    if p<5 or not gmpy2.is_prime(p) or pow(2,n,p)!=1 or pow(3,n,p)!=1: bad+=1
N=max(good|{n for n,_ in bw}|set(go))
S=good|{n for n,_ in bw}|set(go)
print('witness rows',len(bw),'invalid',bad,'| partition complete:',len(S)==N==len(good)+len(bw)+len(go))
random.seed(1)
for n in random.sample(sorted(good),k):
    assert gmpy2.gcd(gmpy2.mpz(2)**n-1,gmpy2.mpz(3)**n-1)==1,n
for n in random.sample(sorted(go),min(k,len(go))):
    g=gmpy2.gcd(gmpy2.mpz(2)**n-1,gmpy2.mpz(3)**n-1); assert g!=1 and g.bit_length()==go[n],n
print('sample of',k,'good n and gcd-only n recomputed: ok')
