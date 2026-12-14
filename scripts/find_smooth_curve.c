#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long ull;
static int isprime(ull n){ if(n<2) return 0; for(ull i=2;i*i<=n;i++) if(n%i==0) return 0; return 1; }
int main(){ ull p=16777216+1; while(!isprime(p)) p++; unsigned char *sq=calloc(p,1); for(ull x=0;x<p;x++) sq[x*x%p]=1; srand(5);
 for(int it=0;it<200000;it++){ ull a=((ull)rand()*32768+rand())%p, b=((ull)rand()*32768+rand())%p; ull c=0;
  for(ull x=0;x<p;x++){ ull r=((x*x%p+a)*x+b)%p; c += r==0 ? 1 : (sq[r]?2:0); }
  ull N=c+1; ull m=N; for(int q=2;q<=29;q++) while(m%q==0) m/=q;
  if(m==1 && N>(1ULL<<22)){ printf("%llu %llu %llu %llu\n",p,a,b,N); fflush(stdout); return 0; } } return 1; }
