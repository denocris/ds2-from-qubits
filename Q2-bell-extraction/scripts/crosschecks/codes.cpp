// independent implementation: random check matrix codes on graphs, ranks + triple intersections
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef vector<vector<ll>> Mx;
ll P; ll pw(ll a,ll e){ll r=1;a%=P;while(e){if(e&1)r=r*a%P;a=a*a%P;e>>=1;}return r;}
int rk(Mx m){int r=0;if(m.empty())return 0;int C=m[0].size();for(int c=0;c<C&&r<(int)m.size();c++){int p=-1;for(int i=r;i<(int)m.size();i++)if(m[i][c]%P){p=i;break;}if(p<0)continue;swap(m[p],m[r]);ll iv=pw(m[r][c],P-2);for(int i=r+1;i<(int)m.size();i++)if(m[i][c]){ll f=m[i][c]*iv%P;for(int k=c;k<C;k++)m[i][k]=((m[i][k]-f*m[r][k])%P+P)%P;}r++;}return r;}
struct G{int n,vi;vector<pair<int,int>>E;}; // vertices 0..n-1 terminals, n.. internal
vector<int> cuts(const G&g){vector<int>x(1<<g.n,1e9);for(int S=0;S<1<<g.n;S++)for(int m=0;m<1<<g.vi;m++){int U=S|(m<<g.n),c=0;for(auto&e:g.E)c+=((U>>e.first)^(U>>e.second))&1;x[S]=min(x[S],c);}return x;}
mt19937_64 rng(12345);
// returns (#rank mismatches, #tripartitions with nonzero triple intersection)
pair<int,int> trial(const G&g,const vector<int>&x,int maxt=-1){int m=g.E.size();Mx H;for(int v=0;v<g.vi;v++){vector<int>inc;for(int i=0;i<m;i++)if(g.E[i].first==g.n+v||g.E[i].second==g.n+v)inc.push_back(i);for(int r=0;r<(int)inc.size()/2;r++){vector<ll>row(m,0);for(int i:inc)row[i]=rng()%P;H.push_back(row);}}
 vector<Mx>F(1<<g.n);auto un=[&](int i){vector<ll>r(m,0);r[i]=1;return r;};
 vector<int>dS(1<<g.n,0);for(int S=0;S<1<<g.n;S++)for(int i=0;i<m;i++)for(int w:{g.E[i].first,g.E[i].second})if(w<g.n&&(S>>w&1)){F[S].push_back(un(i));dS[S]++;}
 int h=H.size(),bad=0;vector<int>r(1<<g.n);for(int S=0;S<1<<g.n;S++){Mx K=H;K.insert(K.end(),F[S].begin(),F[S].end());int k=rk(K);r[S]=k-h;if(2*(k-h)!=dS[S]+x[S])bad++;if(S==0&&k!=h)bad++;}
 int full=(1<<g.n)-1,tr=0;for(int A=1;A<full;A++)for(int B=A+1;B<full;B++)if(!(A&B)){int R=full^A^B;if(R<=B)continue;Mx J;auto add=[&](const Mx&X,int l,int q){for(auto&v:X){vector<ll>w(2*m,0);for(int i=0;i<m;i++){if(l)w[i]=v[i];if(q)w[m+i]=v[i];}J.push_back(w);}};
  add(H,1,0);add(H,0,1);add(F[A],1,1);add(F[B],1,0);add(F[R],0,1);int t=2*h+r[A]+r[B]+r[R]-rk(J);tr+=t>0;}
 return {bad,tr};}
int main(int c,char**v){
 // random small inner-Eulerian graphs, n=3..5
 int ok=0,tot=0;P=65537;for(int it=0;it<300;it++){G g;g.n=3+rng()%3;g.vi=1+rng()%4;int N=g.n+g.vi;int e=4+rng()%10;for(int i=0;i<e;i++){int a=rng()%N,b=rng()%N;if(a!=b)g.E.push_back({a,b});}
  // fix parity at internal vertices by joining odd ones to a random terminal
  for(int w=g.n;w<N;w++){int d=0;for(auto&q:g.E)d+=(q.first==w)+(q.second==w);if(d&1)g.E.push_back({w,(int)(rng()%g.n)});}
  auto x=cuts(g);auto p=trial(g,x);tot++;ok+=p.first==0&&p.second==0;}
 printf("random inner-Eulerian graphs p=65537: %d/%d reproduce x with zero triple intersections in one trial\n",ok,tot);
 // eight-terminal graph
 G g;g.n=8;g.vi=11;string T="ABCDEFGO",cy="aecfbgdha";auto id=[&](char c){return isupper(c)?(int)T.find(c):8+(c-'a');};
 for(int i=0;i<8;i++)g.E.push_back({id(cy[i]),id(cy[i+1])});for(string s:{"ai","ib","aj","bk"})g.E.push_back({id(s[0]),id(s[1])});
 vector<string>tn={"AA","AA","AC","AC","BD","BF","BG","BE","BO","DEO","FGO"};for(int i=0;i<11;i++)for(char q:tn[i])g.E.push_back({8+i,id(q)});
 auto x=cuts(g);
 for(ll p:{65537LL,1949LL,101LL,17LL,5LL,3LL}){P=p;int N=p>1000?6:40,a=0,b=0;for(int i=0;i<N;i++){auto q=trial(g,x);a+=q.first==0;b+=q.first==0&&q.second==0;}printf("G p=%lld: %d/%d all 256 ranks, %d/%d also all 966 triple intersections zero\n",p,a,N,b,N);fflush(stdout);}
}
