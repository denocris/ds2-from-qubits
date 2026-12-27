// random graph states, blocks random: test cyclic (k=2), orbit-8, and five-terminal delta<=max of three tests; exact Delta = GHZ count
#include <bits/stdc++.h>
using namespace std;typedef unsigned int u;int n;u adj[16];mt19937 rng(99);
int rk(vector<u> r){int k=0;for(size_t i=0;i<r.size();i++){if(!r[i])continue;k++;u b=r[i]&-r[i];for(size_t j=i+1;j<r.size();j++)if(r[j]&b)r[j]^=r[i];}return k;}
int S(u K){u F=(1u<<n)-1;vector<u>r;for(int i=0;i<n;i++)if(K>>i&1)r.push_back(adj[i]&(F^K));return rk(r);}
int twom(u X,u Y){u Z=((1u<<n)-1)^X^Y;auto G=[&](u a){u g=0;for(int i=0;i<n;i++)if(a>>i&1)g^=adj[i];return g;};vector<pair<u,u>>R;for(int i=0;i<n;i++)if((X|Y)>>i&1)R.push_back({adj[i]&Z,1u<<i});vector<u>K;for(size_t i=0;i<R.size();i++){if(!R[i].first){K.push_back(R[i].second);continue;}u b=R[i].first&-R[i].first;for(size_t j=i+1;j<R.size();j++)if(R[j].first&b){R[j].first^=R[i].first;R[j].second^=R[i].second;}}vector<u>M(K.size(),0);for(size_t i=0;i<K.size();i++)for(size_t j=0;j<K.size();j++)if((__builtin_popcount(K[i]&Y&G(K[j]))^__builtin_popcount(G(K[i])&Y&K[j]))&1)M[i]|=1u<<j;return rk(M);}
int I(u a,u b){return S(a)+S(b)-S(a|b);}int D(u a,u b){return I(a,b)-twom(a,b);}
int cI(u a,u b,u c){return S(a|c)+S(b|c)-S(c)-S(a|b|c);}
int main(){long N=0,v1=0,v2=0,v3=0,neg1=0,neg2=0,neg3=0,t1=0,t2=0,t3=0,br=0,brbad=0;for(long it=0;it<1500000;it++){n=6+rng()%6;double p=.12+.4*(rng()%100)/100;for(int i=0;i<n;i++)adj[i]=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)if((rng()%1000)<1000*p){adj[i]|=1u<<j;adj[j]|=1u<<i;}
 u B[6]={0};for(int i=0;i<n;i++)B[i<6?i:rng()%6]|=1u<<i;N++;
 auto w=[&](int i,int l){u r=0;for(int j=0;j<l;j++)r|=B[(i+j)%5];return r;};int C=-S(B[5]),md=99;for(int i=0;i<5;i++)C+=S(w(i,3))-S(w(i,2));if(C<0){neg1++;for(int i=0;i<5;i++)md=min(md,D(B[5],w(i,2)));v1+=C<-md;t1+=C==-md;}
 u a=B[0],b=B[1],c=B[2],d=B[3],e=B[4];int F=cI(b,a,d|e)+cI(b,e,c)+cI(a,d,c|e)-I(b,a|e)-I(a,d);if(F<0){neg2++;int q=D(b,a|e)+D(a,d);v2+=F<-q;t2+=F==-q;}
 // five terminals: merge B4,B5
 u P[5]={a,b,c,d,(u)(e|B[5])};int dl=0;for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){vector<int>k;for(int q=0;q<5;q++)if(q!=i&&q!=j)k.push_back(q);int M=S(P[k[0]]|P[k[1]])+S(P[k[0]]|P[k[2]])+S(P[k[1]]|P[k[2]])-S(P[k[0]])-S(P[k[1]])-S(P[k[2]])-S(P[i]|P[j]);dl=max(dl,-M);}
 if(dl>0){neg3++;int mx=max({D(a,b|c),D(b,a|c),D(c,a|b)});v3+=dl>mx;t3+=dl==mx;}
 }
 printf("samples %ld | C5<0 %ld: bound violated %ld, saturated %ld | F8<0 %ld: violated %ld, saturated %ld | delta>0 %ld: violated %ld, saturated %ld\n",N,neg1,v1,t1,neg2,v2,t2,neg3,v3,t3);}
