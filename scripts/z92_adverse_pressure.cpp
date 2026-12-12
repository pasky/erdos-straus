// Stop on first pressure failure of the small-volume target at a Mordell prime.
#include <cassert>
#include <iostream>
#include <vector>
using I=long long;
bool hard(int p){int r=p%840;return r==1||r==121||r==169||r==289||r==361||r==529;}
int main(){
    const int N=10000000;
    std::vector<int> sp(N+1);for(int i=2;i<=N;i++)if(!sp[i])for(int j=i;j<=N;j+=i)if(!sp[j])sp[j]=i;
    std::vector<I> ds;
    for(int p=1009;p<=N;p+=24){
        if(!hard(p)||sp[p]!=p)continue;
        I best=0,bx=0,by=0,bz=0,n=0;
        for(int x=p/4+1;x<=3*p/4;x++){
            int k=4*x-p;
            ds.assign(1,1);
            for(int u=x;u>1;){int q=sp[u],s=ds.size(),e=0;do{u/=q;e+=2;}while(u%q==0);
                I v=1;for(int j=0;j<e;j++){v*=q;for(int i=0;i<s;i++)if(v*ds[i]<=x)ds.push_back(v*ds[i]);}}
            for(I h:ds)if((x+h)%k==0){
                I y=(x+h)/k,z=(x+(I)x*x/h)/k;
                assert((x+(I)x*x/h)%k==0);
                // Compare y+z, breaking ties by k as 0<k<4p.
                if(!n++||y+z<best){best=y+z;bx=x;by=y;bz=z;}
            }
            if(n&&best<=p/4)break;
        }
        if(!n||best>p/4){std::cout<<p<<' '<<n<<' '<<bx<<' '<<by<<' '<<bz<<'\n';return 0;}
    }
    std::cout<<"No failure located\n";
}
