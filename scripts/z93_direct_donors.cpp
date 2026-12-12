// Ordered-by-size 2/p source and pressure-test enumeration. 17 <= p <= 10000000.
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using I=__int128;
using L=long long;
void out(I n) {if(n>=10) out(n/10); putchar('0'+n%10);}
int main(int argc,char** argv){
    assert(argc==2); int p=atoi(argv[1]); assert(p>=17&&p<=10000000&&p%8==1);
    int M=3*p/2;
    std::vector<int> s(M+1);
    for(int i=2;i<=M;++i) if(!s[i]) for(int j=i;j<=M;j+=i) s[j]=i;
    assert(s[p]==p);
    std::vector<L> ds;
    for(int x=p/2+1;x<=M;++x){
        ds.clear(); ds.push_back(1);
        for(int w=x;w>1;){int l=s[w]; L r=1; int n=ds.size(); do{
            w/=l;
            for(int j=0;j<2;++j){r*=l;for(int i=0;i<n;++i) ds.push_back(ds[i]*r);}
        }while(w%l==0);}
        L k=2*x-p,N=(L)p*x;
        for(L a:ds) for(L d=a;d<=N;){
            // d divides N^2. Stop at the two extra copies of p;
            // deduplicate the x=p case in Python.
            if((d+N)%k==0){
                L y=(d+N)/k;
                if(y>=x){I b=I(N)*N/d+N;assert(b%k==0);
                    printf("%d %lld ", x,y);out(b/k);putchar('\n');}
            }
            if(d>N/p||d/a==L(p)*p) break;
            d*=p;
        }
    }
}
