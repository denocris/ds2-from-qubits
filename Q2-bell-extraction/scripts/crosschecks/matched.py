import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from enc import rank4,sel4,x,b,T,M
y=x-b('A','B'); S=lambda n:sum(1<<T.index(c) for c in n)
a,c,d=sel4(S("E")),sel4(S("BCFG")),sel4(S("ADO"));z=[0]*11
W=rank4(a)+rank4(c)-rank4(a+c);t=rank4(a)+rank4(c)+rank4(d)-rank4([r+r for r in a]+[r+z for r in c]+[z+r for r in d])
print("F4 code E|BCFG|ADO: dim W",W,"t",t,"m",W-t)
v=6*2*y+12*b('A','B'); print("6(2y)+12 b_AB == 12x:",(v==12*x).all(),"S(E),I(E:BCFG) bits",v[S("E")],v[S("E")]+v[S("BCFG")]-v[S("EBCFG")])
r4=[2*len(sel4(1<<i)) for i in range(8)]; print("registers small:",[6*r+12*(i<2) for i,r in enumerate(r4)],sum(6*r for r in r4)+24)
