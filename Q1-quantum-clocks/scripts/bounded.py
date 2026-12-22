"""Python replay of the finite arithmetic claims listed in Clocks.lean.
Separate from the Lean kernel. This is a bounded test, not a proof of (1.1).
"""
from checks import Q, bare, block, p, rest, rise, spectrum, weights

for a in range(2,26):
    for j in range(11):
        assert sum(bare(a,j,n) for n in range(j+1))==1
        assert sum(p(a,n)*(n+1)*(a+n)*block(a,j,n) for n in range(j+1))==a*(j+1)**2
for a in range(2,41):
    assert spectrum(a,0,0)==Q(-8*a*a,a+1)
    assert spectrum(a,1,1)==Q(-16*(a+1)*(a+2),a+3)
    assert spectrum(a,3,0)==-8*a and spectrum(a,5,1)==-16*(a+1)
assert weights(20,0)==[Q(x,385) for x in [-1,36,-300,650]]
count=0
for D in range(2,21):
    for j in range(5):
        w=weights(D,j)
        assert sum(x*(rest(D+1,k,j)-rest(D,k,j)) for k,x in enumerate(w))==-8*(j+1)
        for n in range(j+2):
            for m in range(j+1):
                for a in (D,D+1):
                    assert sum(x*bare(a,k,n)*bare(a,j,m) for k,x in enumerate(w))==0
                    count+=1
    for k in range(13):
        assert rest(D+1,k,0)-rest(D,k,0)+8==Q(8*rise(2,k)*(1-D*k),(D+1)*rise(D+2,k)*(D+2+k))
print('Seven bounded Lean statements replayed in Python, including',count,'individual block cancellations.')
