/* Small exact pressure test for parity cuts. M=4,8. All arithmetic ≤ O(10^5)^3. */
#include <assert.h>
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#define N 100000
static int sp[N+1], B[2][4],count[2][4];
static int64_t p,x,k,M;
static int64_t gcd(int64_t a,int64_t b){ while(b){int64_t c=a%b;a=b;b=c;} return a; }
static void trydiv(int n,int64_t r){
    if(n>1){ int q=sp[n], v=0; do{n/=q;v+=2;}while(n%q==0);
        for(int i=0;i<=v;i++){trydiv(n,r);if(i<v) r*=q;} return; }
    if((M*r+1)%k) return;
    int64_t Q=x*x/r, y=(p*x+Q)/k;
    assert(y*k==p*x+Q);
    if(y<x) return;
    int64_t t=gcd(x,y);
    assert(t*t%Q==0 && Q%t==0);
    int e=t*t/Q, odd=0, prime=0, power=0;
    while(e%2==0)e/=2;
    while(e>1){ int q=sp[e], v=0;do{e/=q;v++;}while(e%q==0);
        if(v%2){odd++; prime=q;power=v;} }
    int i=M/4-1;
    B[i][0]++;
    if(odd==1 && (prime%8==3 || prime%8==5)){
        B[i][1]+=power%4==1;
        B[i][2]+=Q%2 && power%4==1;
        B[i][3]+=Q%2;
    }
}
int main(int argc,char **argv){
    int bound=argc>1?atoi(argv[1]):10000;assert(bound>2 && bound<=N);
    for(int i=2;i<=bound;i++)if(!sp[i])for(int j=i;j<=bound;j+=i)if(!sp[j])sp[j]=i;
    int n=0;
    for(p=73;p<=bound;p+=24){
        if(sp[p]!=p)continue;
        n++;
        for(M=4;M<=8;M+=4){
            int i=M/4-1;
            for(int j=0;j<4;j++)B[i][j]=0;
            for(x=p/M+1;x<=3*p/M;x++){
                k=M*x-p;
                trydiv(x,1);
            }
            for(int j=0;j<4;j++)count[i][j]+=!B[i][j];
            if(!B[i][2] || (M==4 && !B[i][1]) || p==97 || p==241 || p==409 || p==577)
                printf("%ld %ld %d %d %d %d\n",(long)p,(long)M,B[i][0],B[i][1],B[i][2],B[i][3]);
        }
    }
    for(int i=0;i<2;i++)printf("Zeros among %d, M=%d: %d %d %d %d\n",n,4*i+4,count[i][0],count[i][1],count[i][2],count[i][3]);
}
