// Independent: for each x, enumerate all divisors a<=N of N^2 (N=p*x) and test k | N+a.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned __int128 u128;
static u128 parse(const char*s){u128 v=0;while(*s>='0'&&*s<='9'){v=v*10+(*s-'0');s++;}return v;}
static void pr(u128 v){char b[64];int i=63;b[i]=0;if(!v){putchar('0');return;}while(v){b[--i]='0'+(int)(v%10);v/=10;}fputs(b+i,stdout);}
static u128 primes[8]; static int ex[8]; static int np;
static u128 N,K,Nmodk,X; static long long cnt;
static void rec(int i,u128 a){
  if(i==np){cnt++; if((Nmodk + a%K)%K==0){pr(X);putchar(' ');pr(a);putchar('\n');} return;}
  for(int e=0;e<=ex[i];e++){
    rec(i+1,a);
    if(e==ex[i]) break;
    if(a > N/primes[i]) break;
    a*=primes[i];
  }
}
int main(int argc,char**argv){
  u128 p=parse(argv[1]);
  // alphabet
  const char* al[7]={"2","3","5","7","724634171","2648045843","207444810506743291"};
  char line[4096];
  long long nx=0;
  while(fgets(line,sizeof line,stdin)){
    char*tok=strtok(line," \n"); X=parse(tok);
    int e[7]; for(int i=0;i<7;i++){e[i]=atoi(strtok(NULL," \n"));}
    np=0; primes[np]=p; ex[np]=2; np++;
    for(int i=0;i<7;i++) if(e[i]){primes[np]=parse(al[i]); ex[np]=2*e[i]; np++;}
    K=4*X-p; N=p*X; Nmodk=N%K; nx++;
    rec(0,1);
  }
  fprintf(stderr,"x=%lld divisors_tested=%lld\n",nx,cnt);
}
