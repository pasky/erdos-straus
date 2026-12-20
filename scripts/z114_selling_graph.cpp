// Determinant-p Selling census. See notes/z114/SELLING.md for conventions.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using I = long long;
using W = array<I,8>; // conorms indexed by nonzero masks; slot 7 empty in standard frame
using Vec = array<I,3>;
using Gram = array<Vec,3>;
using Key = array<I,7>; // price, a,b,c, u=-G23,v=-G13,w=-G12

ostream& operator<<(ostream& o, Key k){
    return o<<k[0]<<":"<<k[1]<<","<<k[2]<<","<<k[3]<<";"<<k[4]<<","<<k[5]<<","<<k[6];
}
I det(const Gram& g){
    auto [a,w,v]=g[0]; I b=g[1][1], u=g[1][2], c=g[2][2];
    return a*b*c+2*u*v*w-a*u*u-b*v*v-c*w*w;
}
Gram gram(Key k){
    auto [h,a,b,c,u,v,w]=k; (void)h;
    return {{{a,-w,-v},{-w,b,-u},{-v,-u,c}}};
}
Gram gram(const W& w){
    return gram(Key{0,w[1]+w[3]+w[5],w[2]+w[3]+w[6],w[4]+w[5]+w[6],w[6],w[5],w[3]});
}
I mulmod(I a,I b,I m){return (a*b)%m;}
I power(I a,I n,I m){
    I r=1;
    for(;n;n/=2,a=mulmod(a,a,m)) if(n&1) r=mulmod(a,r,m);
    return r;
}
bool negative(const Gram& g,I p){
    for(int i=0;i<3;i++){
        int j=(i+1)%3;
        I t=(g[i][i]*g[j][j]-g[i][j]*g[i][j])%p;
        if(t) return power(t,(p-1)/2,p)==p-1;
    }
    abort();
}
W conorms(const Gram& g){
    W w{};
    for(int i=0;i<3;i++){
        for(int j=0;j<3;j++) w[1<<i]+=g[i][j];
        int j=(i+1)%3;
        w[(1<<i)|(1<<j)]=-g[i][j];
    }
    assert(*min_element(w.begin(),w.end())>=0);
    return w;
}
// All changes of F_2 basis on the *dual* masks. Only a zero may become slot 7.
auto permutations(){
    vector<array<int,8>> out;
    for(int x=1;x<8;x++) for(int y=1;y<8;y++) if(x!=y)
        for(int z=1;z<8;z++) if(z!=x && z!=y && z!=(x^y))
            out.push_back({0,x,y,x^y,z,x^z,y^z,x^y^z});
    assert(out.size()==168);
    return out;
}
Key canonical(const W& w){
    static auto perm=permutations();
    Key k{1LL<<60};
    for(auto& d:perm) if(!w[d[7]]){
        I u=w[d[6]],v=w[d[5]],z=w[d[3]];
        if(u+v+z<=k[0]) k=min(k,Key{u+v+z,w[d[1]]+v+z,w[d[2]]+u+z,w[d[4]]+u+v,u,v,z});
    }
    return k;
}
// Enumerate by a *maximum* spanning tree: star, or path with one of
// three ranks on the central edge. Chord bound = smallest edge on path.
set<Key> census(I p){
    set<Key> keys;
    for(auto ord:vector<array<int,3>>{{1,2,4},{3,1,6},{1,3,6},{1,6,3}}){
        auto [x,y,z]=ord;
        for(I c=1;c*c*c<=p;c++) for(I b=c;b*b*c<=p;b++){
            W w{}; w[x]=b; w[y]=b; w[z]=c;
            vector<pair<int,I>> chords;
            for(int r=1;r<7;r++) if(!w[r]){
                I bound=(r==(x^y))?b:c;
                chords.emplace_back(r,bound);
            }
            auto go=[&](auto&& self,int i,I n)->void{
                if(i==3){
                    w[x]++; I coeff=det(gram(w))-n; w[x]--;
                    if((p-n)%coeff) return;
                    w[x]+=(p-n)/coeff;
                    if(negative(gram(w),p)) keys.insert(canonical(w));
                    w[x]=b; return;
                }
                auto [r,bound]=chords[i];
                for(I v=0;v<=bound;v++){
                    w[r]=v;
                    I m=det(gram(w)); if(m>p) break;
                    self(self,i+1,m);
                }
                w[r]=0;
            };
            go(go,0,b*b*c);
        }
    }
    return keys;
}

// Pair reductions first to avoid slow sequences of unit shears; then Selling.
Key reduce(Gram g,I p){
    for(int step=0;;step++){
        assert(step<10000);
        int i=-1,j=-1;
        for(int r=0;r<3;r++) for(int s=0;s<3;s++) if(r!=s && 2*abs(g[r][s])>g[r][r]) {i=r;j=s;}
        if(i<0) break;
        I m=(g[i][j]+(g[i][j]>0?1:-1)*(g[i][i]/2))/g[i][i];
        g[j][j]+=m*(m*g[i][i]-2*g[i][j]);
        for(int h=0;h<3;h++) if(h!=j) g[h][j]=g[j][h]=g[h][j]-m*g[h][i];
    }
    I a[4][4]={};
    for(int i=0;i<3;i++) for(int j=0;j<3;j++){
        a[i][j]=g[i][j]; a[i][3]-=g[i][j]; a[3][j]-=g[i][j]; a[3][3]+=g[i][j];
    }
    for(int step=0;;step++){
        assert(step<100000);
        int i=-1,j=-1; I m=0;
        for(int r=0;r<4;r++) for(int s=0;s<r;s++) if(a[r][s]>m){m=a[r][s]; i=r;j=s;}
        if(!m) break;
        for(int h=0;h<4;h++){
            for(int r=0;r<4;r++) if(r!=i && r!=j) a[r][h]+=a[i][h];
            a[i][h]*=-1;
        }
        for(int h=0;h<4;h++){
            for(int r=0;r<4;r++) if(r!=i && r!=j) a[h][r]+=a[h][i];
            a[h][i]*=-1;
        }
    }
    for(int i=0;i<3;i++) for(int j=0;j<3;j++) g[i][j]=a[i][j];
    assert(det(g)==p && negative(g,p));
    return canonical(conorms(g));
}
I mod(I v,I l){v%=l; return v<0?v+l:v;}
Vec mv(const Gram& g,Vec v){
    Vec w{};
    for(int i=0;i<3;i++) for(int j=0;j<3;j++) w[i]+=g[i][j]*v[j];
    return w;
}
I dot(Vec v,Vec w){return v[0]*w[0]+v[1]*w[1]+v[2]*w[2];}
// Projective zeros of Q mod l via the last nonconstant coordinate.
vector<Vec> lines(const Gram& g,I l){
    vector<Vec> out;
    if(l==2){
        for(int m=1;m<8;m++){
            Vec v{m&1,(m>>1)&1,(m>>2)&1};
            if(dot(v,mv(g,v))%4==0) out.push_back(v);
        }
        return out;
    }
    vector<I> root(l,-1);
    for(I i=0;i<=l/2;i++) root[i*i%l]=i;
    I a=g[2][2]%l;
    auto solve=[&](I x,I y){
        I b=mod(x*g[0][2]+y*g[1][2],l), c=mod(x*x*g[0][0]+2*x*y*g[0][1]+y*y*g[1][1],l);
        if(!a){
            assert(b || c);
            if(b) out.push_back({x,y,mod(-c*power(2*b,l-2,l),l)});
        }else{
            I s=root[mod(b*b-a*c,l)]; if(s==-1) return;
            I inv=power(a,l-2,l);
            out.push_back({x,y,mod((s-b)*inv,l)});
            if(s) out.push_back({x,y,mod((-s-b)*inv,l)});
        }
    };
    for(I y=0;y<l;y++) solve(1,y);
    solve(0,1); if(!a) out.push_back({0,0,1});
    assert((I)out.size()==l+1);
    return out;
}
Key neighbor(const Gram& g,I p,I l, Vec v, int bit=0){
    auto w=mv(g,v); I q=dot(v,w); assert(!(q%l));
    int j=0; while(!v[j]) j++; assert(v[j]==1);
    int i=(j+1)%3; if(!(w[i]%l)) i=(j+2)%3;
    assert(w[i]%l);
    int k=3-i-j;
    I h=l==2?bit:mod(-(q/l%l)*power(mod(2*w[i],l),l-2,l),l);
    I r=mod(-(w[k]%l)*power(mod(w[i],l),l-2,l),l);
    // Basis V=v/l+h*e_i, l*e_i, e_k+r*e_i. Expand before dividing.
    I d=q/l+2*h*w[i]; assert(!(d%l));
    I a=d/l+h*h*g[i][i], b=l*l*g[i][i], c=g[k][k]+2*r*g[k][i]+r*r*g[i][i];
    I u=l*(g[k][i]+r*g[i][i]), z=w[i]+h*l*g[i][i];
    I t=(w[k]+r*w[i])/l+h*(g[k][i]+r*g[i][i]);
    return reduce({{{a,z,t},{z,b,u},{t,u,c}}},p);
}
set<I> factors(I n){
    set<I> f;
    for(I d=2;d*d<=n;d++) if(!(n%d)){
        f.insert(d); do n/=d; while(!(n%d));
    }
    if(n>1) f.insert(n);
    return f;
}
set<I> board(const Gram& g){
    W w=conorms(g);
    set<I> out{3,5,7,11,13};
    auto add=[&](I n){for(I x:{n-1,n+1}) for(I d:factors(x)) if(d>2) out.insert(d);};
    for(int i=1;i<=6;i++) for(int j=0;j<i;j++) add(w[i]+w[j]);
    for(int m=1;m<8;m++){
        Vec v{m&1,(m>>1)&1,(m>>2)&1}; add(dot(v,mv(g,v)));
    }
    return out;
}
void board_check(Key k,I p){
    auto g=gram(k);
    assert(det(g)==p && negative(g,p) && canonical(conorms(g))==k);
    I total=0,self=0,other=0,down=0,small_down=0,small_other=0;
    cout<<"board "<<k<<" l=";
    for(auto l:board(g)) if(l!=p){
        cout<<l<<",";
        for(auto v:lines(g,l)){
            auto y=neighbor(g,p,l,v); total++;
            if(y==k) self++;
            else if(y[0]==3){ other++; if(l<=13) small_other++; }
            else if(y[0]<3){ down++; if(l<=13) small_down++; }
        }
    }
    cout<<" total="<<total<<" self="<<self<<" plateau="<<other<<" down="<<down
        <<" small_plateau="<<small_other<<" small_down="<<small_down<<"\n";
}
// Re-glue along signed small directions in the canonical basis, on L or its scaled dual.
Gram adj(const Gram& g, I den=1){
    Gram h;
    for(int i=0;i<3;i++) for(int j=0;j<3;j++){
        int a=(i+1)%3,b=(i+2)%3,c=(j+1)%3,d=(j+2)%3;
        I x=g[a][c]*g[b][d]-g[a][d]*g[b][c];
        assert(!(x%den)); h[i][j]=x/den;
    }
    return h;
}
vector<I> roots1(I n){
    vector<I> roots{0};
    I m=1;
    for(I l:factors(n)){
        I t=l; while(n%(t*l)==0) t*=l;
        vector<I> extra{1}; if(t>2) extra.push_back(t-1);
        if(l==2 && t>=8){ extra.push_back(t/2-1); extra.push_back(t/2+1); }
        I inv=power(m%t,t-t/l-1,t);
        // Euler inverse mod t (not generally prime).
        for(auto& x:extra) assert(x*x%t==1);
        vector<I> next;
        for(I r:roots) for(I x:extra) next.push_back(r+m*mod((x-r)*inv,t));
        swap(roots,next); m*=t;
    }
    return roots;
}
using Trace = array<I,6>; // dual flag, direction, norm, multiplier
map<Key,Trace> cuts(Key k,I p){
    map<Key,Trace> out;
    for(int dual=0;dual<2;dual++){
        auto g=gram(k); if(dual) g=adj(g);
        for(int m=1;m<27;m++){
            Vec v{m%3-1,m/3%3-1,m/9-1};
            // Include (-1,-1,-1) via its positive representative.
            if(v<=Vec{}) continue;
            int i=0; while(!v[i]) i++;
            int j=(i+1)%3,h=(i+2)%3;
            Vec w=mv(g,v); I d=dot(v,w); if(d%p==0) continue;
            for(I r:roots1(d)) if(r>1 && r<=d/2){
                I b=mod(r*w[j]+d/2,d)-d/2,c=mod(r*w[h]+d/2,d)-d/2;
                I a=g[j][j]+(b*b-w[j]*w[j])/d;
                I e=g[h][h]+(c*c-w[h]*w[h])/d;
                I f=g[j][h]+(b*c-w[j]*w[h])/d;
                Gram y={{{d,b,c},{b,a,f},{c,f,e}}};
                if(dual) y=adj(y,p);
                auto z=reduce(y,p);
                if(z!=k) out.emplace(z,Trace{dual,v[0],v[1],v[2],d,r});
            }
        }
    }
    return out;
}
void show_cut(Key k,I p,const set<Key>& keys){
    auto ns=cuts(k,p);
    for(auto& [y,t]:ns) assert(keys.empty() || keys.count(y));
    cout<<k<<" glue="<<ns.size();
    if(!ns.empty()){
        auto [y,tr]=*ns.begin(); auto [dual,u,v,w,d,r]=tr;
        cout<<" best="<<y<<" via "<<(dual?"adj":"G")<<"("<<u<<","<<v<<","<<w<<")"<<" D="<<d<<" r="<<r;
    }
    cout<<"\n";
}
#include "z114_selling_plane.h"
int main(int argc,char** argv){
    bool planes=argc==2,all=planes && string(argv[1])=="all";
    assert(argc==1 || all || (planes && string(argv[1])=="three"));
    for(int p:{2521,3361,66529,102001}){
        auto keys=census(p); map<I,int> sizes;
        if(planes){run_planes(p,keys,all); continue;}
        for(auto k:keys) sizes[k[0]]++;
        cout<<"p="<<p<<" classes="<<keys.size()<<" price:";
        for(auto [h,n]:sizes) cout<<" "<<h<<":"<<n;
        cout<<endl;
        for(auto k:keys) if(k[0]==2) cout<<k<<"\n"; else if(k[0]==3) show_cut(k,p,keys);
    }
    if(planes){run_planes(712321,{Key{3,38,56,335,0,2,1}},false); return 0;}
    board_check(Key{3,6,15,29,0,2,1},2521);
    board_check(Key{3,2,27,64,1,1,1},3361);
    board_check(Key{3,2,37,1379,2,1,0},102001);
    board_check(Key{3,38,56,335,0,2,1},712321);
    show_cut(Key{3,38,56,335,0,2,1},712321,{});
}
