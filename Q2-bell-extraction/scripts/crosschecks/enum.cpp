// all labelled graph states on n qubits, contiguous slot assignment (sizes s0..s4 slots, s5>=1 purifier)
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64; typedef unsigned char u8;
static inline int rkm(u8*r,int m){int k=0;for(int i=0;i<m;i++){if(!r[i])continue;k++;int b=r[i]&-r[i];for(int j=i+1;j<m;j++)if(r[j]&b)r[j]^=r[i];}return k;}
int n;
static inline int cut(const u8*adj,int S){u8 r[8];int m=0,c=((1<<n)-1)^S;for(int i=0;i<n;i++)if(S>>i&1)r[m++]=adj[i]&c;return rkm(r,m);}
// #GHZ g for X,Y,Z : I(X:Y)=2m+g ; 2m = rank of commutation form on Y of stabilizers supported on XY
int twom(const u8*adj,int X,int Y){int Z=((1<<n)-1)^X^Y;// a in span(XY) with Gamma a|_Z=0 and a_Z=0
 vector<int>v;for(int i=0;i<n;i++)if((X|Y)>>i&1)v.push_back(1<<i);
 // kernel of a -> (Gamma a)|_Z
 vector<pair<int,int>>rows;for(int a:v){int g=0;for(int i=0;i<n;i++)if(a>>i&1)g^=adj[i];rows.push_back({g&Z,a});}
 vector<int>ker;for(size_t i=0;i<rows.size();i++){if(!rows[i].first){ker.push_back(rows[i].second);continue;}int b=rows[i].first&-rows[i].first;for(size_t j=i+1;j<rows.size();j++)if(rows[j].first&b){rows[j].first^=rows[i].first;rows[j].second^=rows[i].second;}}
 int K=ker.size();vector<u64>M(K,0);auto G=[&](int a){int g=0;for(int i=0;i<n;i++)if(a>>i&1)g^=adj[i];return g;};
 for(int i=0;i<K;i++)for(int j=0;j<K;j++)if(__builtin_parity((ker[i]&Y)&G(ker[j]))^__builtin_parity((G(ker[i])&Y)&ker[j]))M[i]|=1ull<<j;
 int r=0;for(int i=0;i<K;i++){if(!M[i])continue;r++;u64 b=M[i]&-M[i];for(int j=i+1;j<K;j++)if(M[j]&b)M[j]^=M[i];}return r;}
struct Q{int W[5],V[5],Pf[5],A[5],O;};
int main(int c,char**v){n=atoi(v[1]);int mode=atoi(v[2]);// 0 all slots incl empty; 1 only sizes 1,1,1,2,2,1 exhaustive
 vector<Q>qs;vector<bool>ne;vector<int>s(6);function<void(int,int)>rec=[&](int i,int left){if(i==5){if(left<1)return;s[5]=left;if(mode==1&&s!=vector<int>({1,1,1,2,2,1}))return;Q q;int p=0;bool all=true;for(int j=0;j<5;j++){q.A[j]=((1<<s[j])-1)<<p;p+=s[j];all&=s[j]>0;}q.O=((1<<s[5])-1)<<p;for(int j=0;j<5;j++){q.W[j]=q.A[j]|q.A[(j+1)%5];q.V[j]=q.W[j]|q.A[(j+2)%5];}int a=0;for(int j=0;j<5;j++){a|=q.A[j];q.Pf[j]=a;}qs.push_back(q);ne.push_back(all);return;}for(int k=0;k<=left;k++){s[i]=k;rec(i+1,left-k);}};rec(0,n);
 int ne2=n*(n-1)/2;vector<pair<int,int>>e;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)e.push_back({i,j});
 u64 cases=0,neg=0,scr=0,vio=0,scrNE=0,vioNE=0,gr=1ull<<ne2;map<int,u64>hist;
 #pragma omp parallel for schedule(dynamic,4096) reduction(+:cases,neg,scr,vio,scrNE,vioNE)
 for(u64 g=0;g<gr;g++){u8 adj[8]={0};for(int k=0;k<ne2;k++)if(g>>k&1){adj[e[k].first]|=1<<e[k].second;adj[e[k].second]|=1<<e[k].first;}
  u8 S[256];if(mode==0){int F=(1<<n)-1;for(int U=0;U<=F/2;U++)S[U]=S[F^U]=cut(adj,U);}
  for(size_t t=0;t<qs.size();t++){const Q&q=qs[t];cases++;auto f=[&](int U){return mode==0?(int)S[U]:cut(adj,U);};int C=-f(q.O);for(int j=0;j<5;j++)C+=f(q.V[j])-f(q.W[j]);if(C>=0)continue;neg++;int par=0,I[5];for(int j=1;j<5;j++){I[j]=f(q.Pf[j-1])+f(q.A[j])-f(q.Pf[j]);par+=I[j]&1;}if(C+par<0){scr++;if(ne[t])scrNE++;}
   if(mode==1&&C+par>=0)continue; int G=0;for(int j=1;j<5;j++)G+=I[j]-twom(adj,q.Pf[j-1],q.A[j]);if(C+G<0){vio++;if(ne[t])vioNE++;}}}
 printf("n=%d assignments=%zu cases=%llu C5<0=%llu screen=%llu violations=%llu | nonempty slots: screen=%llu viol=%llu\n",n,qs.size(),cases,neg,scr,vio,scrNE,vioNE);}
