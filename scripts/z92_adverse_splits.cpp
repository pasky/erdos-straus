// Scan simultaneous additive splits, including inverse certificates at the same L.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using ll=long long;
ll power(ll x,int t,int m){ll r=1;for(;t;t>>=1,x=x*x%m) if(t&1) r=r*x%m;return r;}
bool suitable(int p){
    if(p%24!=1)return false;
    for(int j=2;j<=p/j;++j)if(p%j==0)return false;
    return true;
}
int main(int argc,char**argv){
    if(argc!=2&&argc!=3) return 2;
    int n=atoi(argv[1]);
    if(n<1||n>50000000)return 2;
    vector<int> sp(n+1);for(int i=2;i<=n;++i)if(!sp[i])for(int j=i;j<=n;j+=i)if(!sp[j])sp[j]=i;
    vector<int> D,G,F,R;
    vector<int> mark(n+1),pairmark(n+2);
    int neg=0,all=0;
    for(int L=2;L<=n;L+=2){
        int m=4*L,g=gcd(24,m);
        D.assign(1,1);F.clear();
        for(int u=L;u>1;){int q=sp[u],s=D.size();F.push_back(q);for(int h=1;u%q==0;u/=q){h*=q;for(int j=0;j<s;j++)D.push_back(D[j]*h);}}
        sort(D.begin(),D.end());
        G.clear();G.push_back(1);mark[1]=L;
        for(int t:D){
            for(int x:G){
                if(2*x>t)break;
                if(mark[t-x]==L){mark[t]=L;break;}
            }
            if(t>1&&mark[t]==L)G.push_back(t);
        }
        if((ll)(G.back()+1)*(G.back()+1)<=m)continue;
        R.clear();for(int y:G)for(int x:G){if(x>=y)break;int z=x+y;if(z%g==1&&gcd(x,y)==1&&gcd(L,z)==1&&pairmark[z]!=L){pairmark[z]=L;R.push_back(z);}}
        for(int a:R)for(int b:R){if(a>b||(ll)a*b%m!=1)continue;
            ++all;int q=0;for(int r:F)if(r>3&&power(a,(r-1)/2,r)!=1){q=r;break;}if(!q)continue;
            ++neg; bool hit=false;
            for(int t:D)for(int h:{a,b}){int u=m-(ll)t*h%m;if(u>2*L)continue;
                for(int v:D){if(2*v>u)break;if(L%(u-v)==0){hit=true;break;}}
            }
            if(argc==3&&((ll)a*b!=m+1||!(suitable(a)||suitable(b))))continue;
            if(!hit){cout<<"R fail L,a,b,q = "<<L<<' '<<a<<' '<<b<<' '<<q<<'\n';return 0;}
        }
    }
    cout<<n<<" pairs = "<<all<<" negative = "<<neg<<'\n';
}
