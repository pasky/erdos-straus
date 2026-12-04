/* Least even one-odd-anchor k (including zero odd anchors), truncated at cap.
 * Segments p=24a+1, the even windows x=2(3a+1+j), k=7+8j.
 * Half-open input interval [lo,hi), no sieving beyond 1e12. */
#include <assert.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define B 32768
#define NF 12
typedef uint64_t U;
typedef struct {int n; U q[NF]; unsigned char v[NF];} Factors;
static int good(uint32_t d,uint32_t b,uint32_t pk,uint32_t k){
    /* l^i 2^j p^e=-1; overall inversion lets us take i>=0. */
    uint32_t db=d*b%k;
    return db+1==k || (db*pk+1)%k==0 || (db+pk)%k==0 ||
        (d+b)%k==0 || (pk*d+b)%k==0 || (d+pk*b)%k==0;
}
static int hit(U p,int k,U y,const Factors *f){
    int a=1;while(!(y&1)){a++;y/=2;}
    uint32_t pk=(uint32_t)(p%(U)k);
    for(int z=-1;z<f->n;z++){
        uint32_t r=1,s=z<0?1:(uint32_t)(f->q[z]%(U)k);
        int v=z<0?1:f->v[z];
        for(int i=1;i<=v;i++){
            r=(r*s)%(uint32_t)k;uint32_t b=1;
            for(int j=0;j<=a;j++){if(good(r,b,pk,(uint32_t)k))return 1;b*=2;if(b>=(uint32_t)k)b-=(uint32_t)k;if(b==1)break;}
        }
    }return 0;
}
static void insert(Factors *f,U q,int v){assert(f->n<NF && v<256);f->q[f->n]=q;f->v[f->n++]=(unsigned char)v;}
static uint32_t gcd32(uint32_t a,uint32_t b){while(b){uint32_t t=a%b;a=b;b=t;}return a;}
static int jac(uint32_t a,uint32_t n){int j=1;while(a){while(!(a&1)){a/=2;if(n%8==3||n%8==5)j=-j;}if(a%4==3&&n%4==3)j=-j;uint32_t t=a;a=n%t;n=t;}return n==1?j:0;}
/* Explanation histogram only on the short baseline. */
static int mechanism(U p,int k,U y){
    Factors none={0};if(hit(p,k,y,&none))return 0;
    int a=1;while(!(y&1)){a++;y/=2;}
    unsigned char S[16008]={0};uint32_t K=(uint32_t)k,pk=(uint32_t)(p%K),b=1;
    for(int j=0;j<=2*a;j++){if(j==0){for(int i=0;i<a;i++)b=b*((K+1)/2)%K;}
        S[b]=S[b*pk%K]=1;/* inverse-p half added by testing b*x below */
        b=b*2%K;
    }
    for(uint32_t z=1;z<K;z++)if(gcd32(z,K)==1&&jac(z,K)==1&&!S[z]){
        uint32_t d=z*pk%K,t=1;int ok=0;
        for(int i=0;i<a;i++)t=t*((K+1)/2)%K;
        for(int i=0;i<=2*a;i++){if(d==t)ok=1;t=t*2%K;}
        if(!ok)return 3;
    }return jac(pk,K)<0?1:2;
}
static int fullq(int k,const short *logq,U p,U x,const Factors *f){
    /* Discrete logs, single occurrence updates (one digit in {-1,0,1}). */
    int ord=k-1,t=ord/2,a=0,len=1,list[16007];unsigned char seen[16007];
    while(!(x&1)){a++;x/=2;}
    memset(seen,0,(size_t)ord);seen[0]=1;list[0]=0;
    for(int z=-2;z<f->n;z++){
        int v=z==-2?1:z==-1?a:(int)f->v[z];U u=z==-2?p:z==-1?2:f->q[z];int d=logq[u%(U)k];assert(d>=0);
        for(int i=0;i<v;i++){int old=len;for(int j=0;j<old;j++)for(int s=-1;s<=1;s+=2){
            int h=list[j]+s*d;if(h<0)h+=ord;if(h>=ord)h-=ord;if(h==t)return 1;
            if(!seen[h]){seen[h]=1;list[len++]=h;}
        }if(len==old)break;}
    }return 0;
}
int main(int argc,char **argv){
    int forced=argc==5&&!strcmp(argv[4],"forced");if(argc!=4&&!forced)return 2;
    U lo=strtoull(argv[1],0,10),hi=strtoull(argv[2],0,10);int cap=atoi(argv[3]);
    if(lo<5||lo>=hi||hi>1000000000000ULL||cap<7||cap>16007)return 2;
    int lim=1;while((U)lim*lim<hi+(U)cap)lim++;
    if(lim<cap)lim=cap;
    int *ps=malloc((size_t)(lim+1)*sizeof *ps);unsigned char *c=calloc((size_t)lim+1,1);assert(ps&&c);int np=0;
    for(int q=2;q<=lim;q++)if(!c[q]){ps[np++]=q;if(q<=lim/q)for(int j=q*q;j<=lim;j+=q)c[j]=1;}
    free(c);
    int *inv=malloc((size_t)np*sizeof *inv);assert(inv);
    for(int i=2;i<np;i++){int q=ps[i];int h=1;while((h*q-1)%24)h++;inv[i]=(h*q-1)/24;/* 24a=-1 mod q */}
    short **logs=calloc((size_t)cap+1,sizeof *logs);assert(logs);
    if(forced)for(int j=1;j<np&&ps[j]<=cap;j++){int k=ps[j];if(k%4!=3)continue;
        short *l=malloc((size_t)k*sizeof *l);assert(l);logs[k]=l;for(int g=2;g<k;g++){
            int r=1,h=0;do{l[r]=(short)h++;r=(r*g)%k;}while(r!=1);if(h==k-1)break;assert(g<k-1);
        }
    }
    int stride=forced?6:3;size_t maxn=(size_t)stride*B+cap/4+3;U *rem=malloc(maxn*sizeof *rem);Factors *f=malloc(maxn*sizeof *f);unsigned char *sieve=malloc(B);assert(rem&&f&&sieve);
    int rec=0;U rp=0,tot=0,miss=0,over=0,hist[4]={0},early[4]={0};U stop=(hi+22)/24;
    for(U A=(lo+22)/24;A<stop;A+=B){
        int n=(int)(stop-A>B?B:stop-A);U ymin=stride*A+1;int ny=stride*(n-1)+1+(forced?(cap-3)/4:(cap-7)/8);
        memset(sieve,0,(size_t)n);
        for(int i=0;i<ny;i++){U u=ymin+(U)i;rem[i]=u/(u&(-u));f[i].n=0;}
        for(int i=1;i<np;i++){
            int q=ps[i];U q2=(U)q*q;
            if(i>=2&&q2<=24*(A+(U)n-1)+1){
                int start=(inv[i]+q-(int)(A%(U)q))%q;
                for(int j=start;j<n;j+=q)if(24*(A+(U)j)+1!=(U)q)sieve[j]=1;
            }
            if(q2>ymin+(U)ny-1)continue;
            for(int j=(q-(int)(ymin%(U)q))%q;j<ny;j+=q){int v=0;do{rem[j]/=(U)q;v++;}while(rem[j]%(U)q==0);insert(f+j,(U)q,v);}
        }
        for(int i=0;i<ny;i++)if(rem[i]>1)insert(f+i,rem[i],1);
        for(int i=0;i<n;i++)if(!sieve[i]){
            U p=24*(A+(U)i)+1;int cl=(int)(p%840);
            if(cl!=1&&cl!=121&&cl!=169&&cl!=289&&cl!=361&&cl!=529)continue;
            if(forced){int j,index=0;tot++;for(j=1;j<np&&ps[j]<=cap&&(U)ps[j]<=2*p;j++){
                    int q=ps[j];if(!logs[q]||p%(U)q==0||!(logs[q][p%(U)q]&1))continue;
                    index++;int idx=6*i+(q-3)/4;if(fullq(q,logs[q],p,ymin+(U)idx,f+idx))break;
                }
                if(j>=np||ps[j]>cap||(U)ps[j]>2*p){miss++;continue;}
                if(index>rec){rec=index;rp=p;printf("record index=%d q=%d p=%"PRIu64"\n",rec,ps[j],rp);fflush(stdout);}continue;
            }
            int k=7;for(;k<=cap&&(U)k<=2*p;k+=8){int idx=3*i+(k-7)/8;if(hit(p,k,ymin+(U)idx,f+idx))break;}
            tot++;if(k>703)over++;if(k>cap||(U)k>2*p){miss++;continue;}
            if(hi<=100000001){hist[mechanism(p,k,(p+(U)k)/8)]++;early[k==7?0:k==15?1:k==23?2:3]++;}
            if(k>rec){rec=k;rp=p;printf("record k=%d p=%"PRIu64"\n",rec,rp);fflush(stdout);}
        }
    }
    if(forced)printf("[%"PRIu64",%"PRIu64") primes=%"PRIu64" qcap=%d misses=%"PRIu64" max_forced_prime_index=%d at=%"PRIu64"\n",lo,hi,tot,cap,miss,rec,rp);
    else printf("[%"PRIu64",%"PRIu64") primes=%"PRIu64" cap=%d over703=%"PRIu64" misses=%"PRIu64" max_finite=%d at=%"PRIu64"\n",lo,hi,tot,cap,over,miss,rec,rp);
    if(!forced&&hi<=100000001){printf("direct,forced-universal1,measured-universal1,specific: %"PRIu64" %"PRIu64" %"PRIu64" %"PRIu64"\n",hist[0],hist[1],hist[2],hist[3]);printf("least k 7,15,23,later: %"PRIu64" %"PRIu64" %"PRIu64" %"PRIu64"\n",early[0],early[1],early[2],early[3]);}
    for(int j=0;j<=cap;j++)free(logs[j]);
    free(logs);free(ps);free(inv);free(rem);free(f);free(sieve);return 0;
}
