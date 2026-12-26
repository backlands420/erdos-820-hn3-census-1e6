# Erdős #820: n with gcd(2^n−1, 3^n−1) = 1 (that is, H(n) = 3), complete up to n = 10^6

**Partial result only (finite data).** It says nothing on whether H(n) = 3 infinitely often.

H(n) = 3 exactly when gcd(2^n−1, 3^n−1) = 1 (OEIS A263647, whose b-file stops at 24,898). The only longer list I found is David Balsa's (davidbp87-droid/erdos-820-hn3-census, 24 Dec 2026), complete up to 10^5 (39,355 values). This extends it by a factor 10. Two other censuses appeared on erdosproblemaday.com: TheAlex9817 (submission 3aebhb, 78,001 values up to 2·10^5) and N. F. Martini (submission 7e7ntv, 154,773 values up to 4·10^5). Our counts at 2·10^5 and 4·10^5 are exactly 78,001 and 154,773; this census goes 2.5 times beyond the longest of them.

## Result
Exactly **382,970** integers n ≤ 10^6 have gcd(2^n−1, 3^n−1) = 1. Counts: n ≤ 10: 6; ≤ 10^2: 47; ≤ 10^3: 430; ≤ 10^4: 4,089; ≤ 10^5: 39,355; ≤ 10^6: 382,970 (the first four and the 10^5 count equal the published ones). Density of the set falls slowly: 0.6, 0.47, 0.43, 0.409, 0.394, 0.383. Largest gap between consecutive members up to 10^6: 22 (after n = 770,463; up to 10^5 it is 18). First members: 1, 2, 3, 5, 7, 9, 13, 14, 15, 17, 19, 21. Last: 999,991, 999,993, 999,995, 999,997, 999,998. Lists in `data/`.

## Method
1. Witnesses (`src/wit.py`): for every prime 5 ≤ p ≤ 3·10^7 compute L_p = lcm(ord_p(2), ord_p(3)); p divides both 2^n−1 and 3^n−1 iff L_p | n. Every multiple of L_p up to 10^6 is bad with witness p: 616,511 integers (`data/bad_witness.txt.gz`: n, p).
2. For the other 383,489 integers (`src/gcdrun.py`) the exact big-integer gcd of 2^n−1 and 3^n−1 is computed with GMP (gmpy2). 382,970 have gcd 1; 519 have gcd > 1 (smallest prime factor above 3·10^7; the gcd has 25 to 34 bits; `data/bad_gcd_only.txt.gz`: n, bit length of the gcd).

## Checks
* `src/verify820.py`: every one of the 616,511 witnesses satisfies p prime, p ≥ 5, 2^n ≡ 1 and 3^n ≡ 1 (mod p); the three files partition 1..10^6 with no overlap; random samples of the good and gcd-only lists are recomputed by exact gcd.
* Blind review (`review/`): a separate Claude instance, given only the definition and 365 values of n (300 random in [10^5, 10^6], 40 random members, 20 gcd-only values and 5 edge cases; `review/blind_list.txt`), computed the exact gcd of each with its own code: 148 with gcd 1, 217 not; all 365 classifications equal mine, and the bit lengths of the 20 gcd-only values agree.
* The counts up to 10^5 reproduce Balsa's published counts (47, 430, 4,089, 39,355).

## Reproduce
```
python3 src/wit.py 1000000 30000000     # witnesses -> wit.npy (15 s)
python3 src/gcdrun.py                   # big gcds, 4 processes, about 1 h
python3 src/analyze820.py
python3 src/verify820.py data/good_n.txt data/bad_witness.txt data/bad_gcd_only.txt
```
(`.gz` data files must be unzipped first.)

## Disclosure
Computed with AI assistance: Claude (Anthropic) wrote and ran the code; a second Claude instance did the blind review. No Lean, no human referee; the submitter did not check the mathematics personally.

Second session (before publishing): checked that the three data files partition 1..10^6 with no overlap and recounted every threshold; re-verified 2,000 random witnesses; recomputed gcd(2^n−1, 3^n−1) exactly for every n ≤ 3000 (all classifications equal) and for random members of the good and gcd-only lists.
