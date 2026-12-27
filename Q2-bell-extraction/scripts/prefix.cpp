// Graph stabilizers with X label u and Z label Gamma*u.
// Each co-local space is computed by enumerating the labels that vanish
// on a whole part. Its joint span codimension equals the GHZ count
// by the tripartite normal form. All ranks are over F_2.
#include <cstdint>
#include <array>
#include <cassert>
#include <vector>
#include <iostream>
using namespace std;
using U=unsigned;
using Blocks=array<U,6>;
using Count=uint64_t;
struct Span{
    U piv[8]={}; int rank=0;
    void add(U u){
        while(u){int j=__builtin_ctz(u);
            if(!piv[j]){piv[j]=u;++rank;break;} u^=piv[j];}
    }
};
struct Graph{
    U n,F,g[8],support[256];
    int s[256];bool ready;
    Graph(U k):n(k),F((1u<<k)-1){}
    void build(U index,const vector<U>*selected=nullptr){
        ready=false;
        for(auto &x:g)x=0;
        for(U i=0;i<n;++i)for(U j=i+1;j<n;++j,index>>=1)
            if(index&1){g[i]|=1u<<j;g[j]|=1u<<i;}
        auto cut=[&](U m){
            Span a;
            for(U r=m;r;r&=r-1)a.add(g[__builtin_ctz(r)]&~m);
            s[m]=s[F^m]=a.rank;
        };
        if(selected){for(U m:*selected)cut(m);}
        else for(U m=0;m<=(F>>1);m++)cut(m);
    }
    int ghz(U x,U y){
        if(!ready){
            U z[256]={};
            for(U m=1;m<=F;m++){
                z[m]=z[m&(m-1)]^g[__builtin_ctz(m)];
                support[m]=m|z[m];
            }
            ready=true;
        }
        Span h;U r=F^(x|y);
        for(U m=1;m<=F&&h.rank<int(n);m++)
            if(!(x&support[m])||!(y&support[m])||!(r&support[m]))h.add(m);
        return int(n)-h.rank;
    }
    int cyc(const Blocks& a){
        int sum=-s[a[5]];
        for(int i=0;i<5;i++){
            U p=a[i]|a[(i+1)%5];sum+=s[p|a[(i+2)%5]]-s[p];}
        return sum;
    }
    int corr(const Blocks& a,bool exact){
        int total=0;U p=a[0];
        for(int j=1;j<=4;j++){
            U q=a[j];int i=s[p]+s[q]-s[p|q],h=exact?ghz(p,q):(i&1);
            assert(h>=0&&h<=i&&((i-h)%2==0));total+=h;p|=q;
        }return total;
    }
};
void generate(vector<Blocks>& out,Blocks a,int j,U used,U n){
    if(j==5){a[5]=(1u<<n)-(1u<<used);out.push_back(a);return;}
    for(U end=used;end<n;end++){
        a[j]=(1u<<end)-(1u<<used);generate(out,a,j+1,end,n);}
}
struct Results{
    Count all=0,neg=0,pass=0,viol=0;int maximum=0;
    void test(Graph& G,const Blocks& a){
        ++all;int c=G.cyc(a);if(c>=0)return;
        ++neg;if(c+G.corr(a,false)>=0)return;
        ++pass;
        int d=-c-G.corr(a,true);if(d>0){++viol;maximum=max(maximum,d);}
    }
    void report(int n){cout<<n<<" qubits, cases "<<all<<", negative "<<neg<<", parity survivors "<<pass<<", violations "<<viol<<", largest positive 2(H-L) "<<maximum<<endl;}
};
int main(int argc,char**argv){
    bool full=argc==2&&string(argv[1])=="eight";
    if(!full)for(U n=1;n<=7;n++){
        vector<Blocks> out;generate(out,{},0,0,n);Graph g(n);Results r;
        for(U h=0;h<(1u<<(n*(n-1)/2));++h){
            g.build(h);for(auto& a:out)r.test(g,a);}
        r.report(n);
    }
    Graph g(8);Blocks a{1,2,4,24,96,128};
    // The graph and the graph with Ae removed.
    for(int remove=0;remove<=1;remove++){
        U adj[8]={0x28,0x80,0x98,0x15,0x4c,0xc1,0x30,0x26};
        if(remove){adj[0]^=32;adj[5]^=1;}
        U bit=0,index=0;
        for(U i=0;i<8;i++)for(U j=i+1;j<8;j++,bit++)index|=((adj[i]>>j)&1)<<bit;
        g.build(index);cout<<"edge removed "<<remove<<", 2(H-L) "<<-g.cyc(a)-g.corr(a,true)<<endl;
    }
    if(full){
        // Only evaluate cuts used by the cyclic identity and the prefixes.
        vector<U> use; bool marked[256]={};
        auto request=[&](U m){m=min(m,255u^m);if(!marked[m]){marked[m]=true;use.push_back(m);}};
        request(a[5]);U p=0;
        for(int i=0;i<5;i++){
            U w=a[i]|a[(i+1)%5];request(w);request(w|a[(i+2)%5]);
            request(a[i]);p|=a[i];request(p);
        }
        Results r;
        #pragma omp parallel
        {
            Graph local(8); Results sub;
            #pragma omp for schedule(static)
            for(unsigned index=0;index<(1u<<28);++index){
                local.build(index,&use);sub.test(local,a);
            }
            #pragma omp critical
            {
                r.all+=sub.all;r.neg+=sub.neg;r.pass+=sub.pass;r.viol+=sub.viol;
                r.maximum=max(r.maximum,sub.maximum);
            }
        }
        r.report(8);
    }
}
