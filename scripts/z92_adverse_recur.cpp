// Entire finite recurrence, not a local window closure. No sampled triples.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
using I=long long;
using Tri=array<I,3>;
struct Edge{int target,a,b;};
vector<I> divisors(I x, int power){
    vector<I>D{1};
    for(I i=2;i<=x;i++){
        if(i*i>x)i=x;
        if(x%i)continue;
        int e=0;do{x/=i;e++;}while(x%i==0);
        int s=D.size(); I m=1;
        for(int j=0;j<e*power;j++){
            m*=i;for(int a=0;a<s;a++)D.push_back(D[a]*m);
        }
    }
    return D;
}
void run(I p,int verbose){
    assert(p>4&&p%4==1&&p<=30000);
    for(I i=2;i*i<=p;i++)assert(p%i);
    vector<Tri> wraps,pos;
    int one=0,two=0,raw=0;
    for(I x=1;4*x<=3*p;x++){
        I k=4*x-p,M=p*x;
        for(I b:divisors(x,2))for(I j:{1LL,p,p*p})for(int sign:{1,-1}){
            I h=b*j*sign;
            if((h+M)%k||(M*M/h+M)%k)continue;
            I y=(h+M)/k,z=(M*M/h+M)/k;
            if(!y||!z)continue;
            if(y<0&&z>0)continue;
            if(y>0&&x>y)continue;
            if(y>0&&z>0&&y>z)continue;
            if(y<0&&z<0&&y<z)continue;
            if(z>0)raw++;else if(y>0)one++;else two++;
            for(I m:divisors(gcd(x,gcd(y,z)),1)){
                if(z>0)pos.push_back({x/m,y/m,z/m});
                else if(y>0)wraps.push_back({-z/m,x/m,y/m});
                else wraps.push_back({x/m,-y/m,-z/m});
            }
        }
    }
    unordered_map<I,int> id;
    vector<I> den;
    vector<Edge> edges;
    auto add=[&](I d){
        auto [it,ok]=id.emplace(d,den.size());if(ok)den.push_back(d);return it->second;
    };
    for(auto w:wraps)add(w[0]);
    const int initial=den.size();
    for(int i=0;i<(int)den.size();i++){
        if(den.size()>60000||edges.size()>3000000){cout<<p<<" ABORT "<<den.size()<<' '<<edges.size()<<endl;return;}
        I a=den[i];
        for(int j=0;j<=i;j++){
            I b=den[j],s=a+b;
            __int128 v=(__int128)a*b;
            if(v%s==0){int t=add(v/s);edges.push_back({t,i,j});}
        }
    }
    for(auto [t,a,b]:wraps)if(id.count(a)&&id.count(b))edges.push_back({id.at(t),id.at(a),id.at(b)});
    int N=den.size();
    vector<int> live(N,1),support(N),queue;
    vector<vector<int>> back(N);
    for(int i=0;i<(int)edges.size();i++){
        auto [t,a,b]=edges[i];support[t]++;back[a].push_back(i);if(a!=b)back[b].push_back(i);
    }
    for(int i=0;i<N;i++)if(!support[i])queue.push_back(i);
    for(int j=0;j<(int)queue.size();j++){
        int i=queue[j];
        for(int h:back[i]){auto [t,a,b]=edges[h];if(live[a]&&live[b]&&!--support[t])queue.push_back(t);}
        live[i]=0;
    }
    int hits=0;Tri example{};int total=0;
    for(auto [x,y,z]:pos){
        bool gen=id.count(x)&&id.count(y)&&id.count(z);
        bool ok=gen&&live[id.at(x)]&&live[id.at(y)]&&live[id.at(z)];
        total+=gen;
        if(ok&&!hits++)example={x,y,z};
        if(verbose>1)cout<<"P "<<x<<' '<<y<<' '<<z<<" : "<<gen<<' '<<ok<<'\n';
    }
    if(verbose||!hits){
        cout<<p<<" neg "<<one<<' '<<two<<" start "<<initial<<" gen "<<N<<" edges "<<edges.size()<<" core "<<N-queue.size()<<" pos "<<raw<<' '<<pos.size()<<" gen_pos "<<total<<" hit "<<hits;
        for(auto t:example)cout<<' '<<t;
        cout<<endl;
    }
    if(verbose>2){
        for(int i=0;i<N;i++)if(live[i])cout<<"V "<<den[i]<<'\n';
        for(auto [t,a,b]:edges)if(live[t]&&live[a]&&live[b])cout<<"E "<<den[t]<<' '<<den[a]<<' '<<den[b]<<'\n';
    }
}
int main(int argc,char**argv){
    if(argc!=3)return 2;
    int p=atoi(argv[1]);int mode=atoi(argv[2]);
    if(mode)run(p,mode);
    else for(int t=5;t<=p;t+=4){bool prime=true;for(int j=2;j*j<=t;j++)if(t%j==0)prime=false;if(prime)run(t,0);}
}
