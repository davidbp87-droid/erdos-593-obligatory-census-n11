// Census B: independent second implementation. Triples in reverse lex
// order; a hyperedge-node has an incident bridge iff deleting one of
// its incidences disconnects it from that point (BFS per incidence);
// Berge parity by direct enumeration of simple cycles of the Levi
// graph (each must have length divisible by 4). Bitmask adjacency, no
// allocation in the inner loop. Same shard convention as censusA.
#include <bits/stdc++.h>
using namespace std;
static int n,T,tri[220][3];
static unsigned long long pm[220];
static long long cnt[32],sup[32],nodes;
static int edges[32],m,vmask;
static unsigned int adjm[64];
static bool valid(){
 int N=n+m;
 for(int i=0;i<N;i++)adjm[i]=0;
 for(int e=0;e<m;e++){int en=n+e;
  for(int k=0;k<3;k++){int v=tri[edges[e]][k];
   adjm[en]|=1u<<v; adjm[v]|=1u<<en;}}
 for(int e=0;e<m;e++){int en=n+e;bool ok=false;
  unsigned int nb=adjm[en];
  while(nb&&!ok){int v=__builtin_ctz(nb);nb&=nb-1;
   unsigned int seen=1u<<en,front=seen;
   while(front){unsigned int nxt=0,f=front;
    while(f){int u=__builtin_ctz(f);f&=f-1;
     unsigned int w=adjm[u];
     if(u==en)w&=~(1u<<v);
     if(u==v)w&=~(1u<<en);
     nxt|=w;}
    front=nxt&~seen;seen|=front;}
   if(!(seen&(1u<<v)))ok=true;}
  if(!ok)return false;}
 // simple cycles, start = smallest vertex on the cycle
 int path[64];
 function<bool(int,int,int,unsigned int)> dfs=
  [&](int s,int u,int len,unsigned int inpath)->bool{
   unsigned int nb=adjm[u];
   while(nb){int w=__builtin_ctz(nb);nb&=nb-1;
    if(w==s){ if(len>=4&&(len%4))return false; }
    else if(w>s&&!(inpath&(1u<<w))){
     path[len]=w;
     if(!dfs(s,w,len+1,inpath|(1u<<w)))return false;}}
   return true;};
 for(int s=0;s<N;s++){path[0]=s;
  if(!dfs(s,s,1,1u<<s))return false;}
 return true;
}
static void rec(int start,unsigned long long used){
 cnt[m]++;sup[__builtin_popcount((unsigned)vmask)]++;nodes++;
 for(int t=start;t<T;t++){
  if(pm[t]&used)continue;
  edges[m++]=t;int old=vmask;
  vmask|=(1<<tri[t][0])|(1<<tri[t][1])|(1<<tri[t][2]);
  if(valid())rec(t+1,used|pm[t]);
  vmask=old;m--;
 }
}
int main(int argc,char**argv){
 n=atoi(argv[1]);
 int lo=argc>3?atoi(argv[2]):0,hi=argc>3?atoi(argv[3]):1000000;
 int pid[16][16],pc=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)pid[i][j]=pc++;
 if(pc>63){fprintf(stderr,"too many pairs\n");return 1;}
 for(int i=n-1;i>=0;i--)for(int j=i-1;j>=0;j--)for(int k=j-1;k>=0;k--){
  tri[T][0]=k;tri[T][1]=j;tri[T][2]=i;
  pm[T]=(1ULL<<pid[k][j])|(1ULL<<pid[k][i])|(1ULL<<pid[j][i]);T++;}
 if(hi>T)hi=T;
 if(lo==0){cnt[0]++;sup[0]++;nodes++;}
 for(int t=lo;t<hi;t++){
  edges[m++]=t;vmask=(1<<tri[t][0])|(1<<tri[t][1])|(1<<tri[t][2]);
  rec(t+1,pm[t]);m--;vmask=0;}
 long long tot=0;for(int i=0;i<32;i++)tot+=cnt[i];
 printf("B n=%d shard=%d-%d total=%lld nodes=%lld by_m:",n,lo,hi,tot,nodes);
 for(int i=0;i<32;i++)if(cnt[i])printf(" %d:%lld",i,cnt[i]);
 printf(" by_support:");
 for(int i=0;i<32;i++)if(sup[i])printf(" %d:%lld",i,sup[i]);
 printf("\n");return 0;
}
