// Look for a hard prime with no one-donor switch. Mark residue rays, then test survivors exhaustively.
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
using I=int64_t;
bool hard(int p){int a=p%840;return a==1||a==121||a==169||a==289||a==361||a==529;}
int marks(I k,I u,I v){return !(k%4)+!(u%4)+!(v%4)+!((k*u-1)%4)+!((k*v-1)%4);}
int main(int argc,char **argv){
    assert(argc==2);I n=std::atoll(argv[1]);assert(n>72&&n<=200000000);
    std::vector<uint8_t> live(n+1,1);
    for(I i=2;i*i<=n;i++)if(live[i])for(I j=i*i;j<=n;j+=i)live[j]=0;
    int count=0;
    for(I p=73;p<=n;p+=24)if(live[p]&&hard(p))count++;
    // For fixed k,u the word p=(ku-1)v-u is an AP; restrict v>=u.
    // We only need a quick ray sieve, then a short list of p. No primality input for v.
    for(I u=1;u<=500;u++)for(I k=1+(u==1);k<=5000;k++){
        I f=k*u-1;if(f*u-u>n)break;
        for(I v=u;v<u+24;v++){
            I p=f*v-u;
            if(p%24!=1||marks(k,u,v)!=1)continue;
            for(;p<=n;p+=24*f)live[p]=0;
        }
    }
    int checked=0;I maxp=0;
    for(I p=73;p<=n;p+=24)if(live[p]&&hard(p)){
        checked++;maxp=p;bool ok=false;
        // u<=v, k<= (p+2u)/u². k=1 allowed for u>=2.
        for(I u=1;u*u<=p+2*u&&!ok;u++){
            I m=p+u;
            for(I d=1;d*d<=m&&!ok;d++)if(m%d==0){
                for(I v:{d,m/d})if(v>=u&&(m/v+1)%u==0&&marks((m/v+1)/u,u,v)==1){ok=true;break;}
            }
        }
        if(!ok){printf("NO SINGLE %lld\n",(long long)p);return 0;}
    }
    printf("none in %d hard primes, %d survivors through %lld\n",count,checked,(long long)maxp);
}
