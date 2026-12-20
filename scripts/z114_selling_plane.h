// Included after exact Gram, neighbour and canonicalization utilities.
// A marked plane is a,b,k,f,g,c for [[a,-k,f],[-k,b,g],[f,g,c]].
using Mark = array<I,6>;
struct Result {Key key; Mark mark;};
I reciprocal(I t,I q){
    I a=q,b=t%q,x=0,y=1;
    while(b){
        I h=a/b;
        a-=h*b; swap(a,b); x-=h*y; swap(x,y);
    }
    assert(a==1); return mod(x,q);
}
Result best_plane(I q,I p){
    // All Gauss-reduced binary planes and all gluing classes, one target
    // selected solely by q,p. In particular no ES solution list is read.
    Result best{Key{1LL<<60},{}};
    vector<int> first(q,-1), next(q);
    for(I i=0;i<q;i++){
        I r=i*i%q;
        next[i]=first[r]; first[r]=i;
    }
    for(I a=1;3*a*a<=4*q;a++) for(I k=0;2*k<=a;k++){
        if((q+k*k)%a) continue;
        I b=(q+k*k)/a;
        if(b<a || gcd(gcd(a,k),b)!=1) continue;
        I j=0;
        while(gcd(b+2*k*j+a*j*j,q)!=1){j++; assert(j<q);}
        I u=mod(-p*reciprocal(b+2*k*j+a*j*j,q),q);
        for(I t=first[u];t>=0;t=next[t]){
            // Pairing column f = t*(1,j) modulo U Z^2, centered before reduction.
            I x=t,y=j*t%q, r=(b*x+k*y+q/2)/q,s=(k*x+a*y+q/2)/q;
            x-=a*r-k*s; y-=b*s-k*r;
            I w=p+b*x*x+2*k*x*y+a*y*y;
            assert(w%q==0);
            I c=w/q;
            Gram g={{{a,-k,x},{-k,b,y},{x,y,c}}};
            assert(det(g)==p);
            auto h=reduce(g,p);
            if(h<best.key) best={h,{a,b,k,x,y,c}};
        }
    }
    assert(best.key[0]<(1LL<<60));
    return best;
}
I floor_root(I x){
    I r=sqrt((long double)x);
    assert(r*r<=x && (r+1)*(r+1)>x);
    return r;
}
void run_planes(I p,const set<Key>& keys,bool all){
    map<I,Result> table;
    I scans=0,total=0,drops=0,peak=0;
    for(auto src:keys) if(src[0]>2 && (src[0]==3 || all)){
        auto g=gram(src),h=adj(g);
        map<I,Vec> dirs;
        // If h[v]<=p then v_i²<=G_ii. Restrict signs up to global reversal.
        I x=floor_root(g[0][0]),y=floor_root(g[1][1]),z=floor_root(g[2][2]);
        for(I i=0;i<=x;i++) for(I j=-y;j<=y;j++) for(I k=-z;k<=z;k++){
            Vec v{i,j,k}; if(v<=Vec{}) continue;
            I q=dot(v,mv(h,v));
            if(q>=p || gcd(i,gcd(j,k))!=1) continue;
            assert(q>1);
            dirs.emplace(q,v);
        }
        total++;
        bool ok=false;
        for(auto& [q,v]:dirs){
            scans++;
            if(!table.count(q)) table[q]=best_plane(q,p);
            auto [key,w]=table.at(q);
            if(p!=712321) assert(keys.count(key));
            assert(key<=src);
            if(key[0]>=src[0]) continue;
            ok=true; drops++; peak=max(peak,q);
            if(src[0]==3){
                cout<<"move "<<p<<" "<<src<<" "<<q;
                for(I r:v) cout<<" "<<r;
                for(I r:w) cout<<" "<<r;
                cout<<" "<<key<<"\n";
            }
            break;
        }
        if(!ok) cout<<"stuck "<<p<<" "<<src<<" "<<dirs.size()<<"\n";
    }
    cout<<"summary "<<p<<" drops="<<drops<<"/"<<total<<" max_q="<<peak
        <<" scans="<<scans<<" distinct="<<table.size()<<endl;
}
