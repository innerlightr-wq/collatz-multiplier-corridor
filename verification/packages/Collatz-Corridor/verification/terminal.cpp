#ifdef NDEBUG
#error Compile with assertions enabled
#endif
// Paired shortcut counts. C++17 and GMP. The exact calculation retains all H
// unless an optional experimental cutoff is specified. The first-contact
// condition is on the pair (value, number of odd inputs).
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
struct Band {int lo,hi;};
struct Item {int key; int maxH; mpz_class number;};
struct Row {
    vector<Item> items;
    vector<int> loc;
    int size=0;
    void clear(){
        for(int i=0;i<size;i++) loc[items[i].key]=-1;
        size=0;
    }
    void add(int h,int x,int y,int peak,const mpz_class& count){
        // Zigzag index deliberately permits negative h.
        int key=9*(2*abs(h)-(h<0))+3*x+y;
        if(key>=int(loc.size())) loc.resize(2*key+18,-1);
        int idx=loc[key];
        if(idx==-1){
            if(size==int(items.size())) items.emplace_back();
            idx=size++;loc[key]=idx;
            auto& v=items[idx];
            v.key=key;v.maxH=max(peak,abs(h));v.number=count;
        } else {
            auto& v=items[idx];
            v.maxH=max(v.maxH,peak);
            v.number+=count;
        }
    }
    static int H(int key){int code=key/9;return code%2 ? -(code+1)/2 : code/2;}
};
int pw[]={1,3,9,27};
int pos(int i){return max(i,0);}
vector<Band> bands(int n,int m){
    vector<Band> q{{0,0}};
    mpz_class D=1,L=1,U=9;int lo=0,hi=2;
    for(int t=1;t<n-5;t++){
        D<<=1;
        if(L<D){L*=3;lo++;}
        if(9*U<32*D){U*=3;hi++;}
        if(!(L>D&&L<3*D&&3*U<32*D&&9*U>32*D&&lo<=hi&&hi-lo<=2))
            throw logic_error("count mask");
        q.push_back({lo,hi});
    }
    q.push_back({m-2,m-1});
    return q;
}
void solve(int n,int m,int cap,int split){
    auto bounds=bands(n,m);
    const int T=n-5;
    if(split<0)split=T/2;
    if(split>T)throw logic_error("split beyond peak");
    // Each half starts at an exact endpoint. Neither uses any H cutoff by default.
    Row f,g,next;
    f.add(4,0,0,4,1);
    g.add(20,1,0,20,1);
    long long total=0;int maxSize=0;
    for(int t=0;t<split;t++){
        int l=bounds[t].lo,p=bounds[t+1].lo,w=bounds[t+1].hi-p;
        next.clear();
        total+=f.size;maxSize=max(maxSize,f.size);
        for(int j=0;j<f.size;j++){
            auto& v=f.items[j];int k=v.key,h=Row::H(k);
            int x=k/3%3+l-p,y=k%3+l-p,d=y-x;
            for(int a=0;a<2;a++){
                int b=(a+h%2+2)%2;
                if(x+a<0||x+a>w||y+b<0||y+b>w)continue;
                int e=d+b-a;
                int z=(pw[a+pos(e)-pos(d)]*h+a*pw[pos(e)]-b*pw[pos(-e)])/2;
                if(!z||(e&&z%3==0)||(cap&&abs(z)>cap))continue;
                next.add(z,x+a,y+b,v.maxH,v.number);
            }
        }
        swap(next,f);
    }
    for(int t=T;t>split;t--){
        int l=bounds[t].lo,p=bounds[t-1].lo,w=bounds[t-1].hi-p;
        next.clear();
        total+=g.size;maxSize=max(maxSize,g.size);
        for(int j=0;j<g.size;j++){
            auto& v=g.items[j];int k=v.key,h=Row::H(k);
            int x=k/3%3+l-p,y=k%3+l-p,d=y-x;
            for(int a=0;a<2;a++)for(int b=0;b<2;b++){
                if(x-a<0||x-a>w||y-b<0||y-b>w)continue;
                int e=d+a-b;
                int z=2*h-a*pw[pos(d)]+b*pw[pos(-d)];
                int mlt=pw[a+pos(d)-pos(e)];
                if(z%mlt) continue;
                z/=mlt;
                if(!z||(e&&z%3==0)||(cap&&abs(z)>cap))continue;
                next.add(z,x-a,y-b,v.maxH,v.number);
            }
        }
        swap(next,g);
    }
    mpz_class count=0;
    int maximum=0,overlap=0;
    for(int i=0;i<f.size;i++){
        auto& v=f.items[i];int k=v.key;
        if(k>=int(g.loc.size())||g.loc[k]<0)continue;
        auto& u=g.items[g.loc[k]];
        count+=v.number*u.number;
        maximum=max(maximum,max(v.maxH,u.maxH));
        overlap++;
    }
    cout<<"M "<<n+34<<" n "<<n<<" m "<<m<<" cap "<<cap<<" split "<<split<<" rows "<<total<<" max_layer "<<maxSize
        <<" overlap "<<overlap<<" maximum_H "<<maximum<<" bits "<<mpz_sizeinbase(count.get_mpz_t(),2)<<"\n"
        <<"count "<<count<<"\n"<<flush;
}
int main(int argc,char** argv){
    if(argc<3){cerr<<"use n m [H cutoff, 0 for none] [split layer]\n";return 1;}
    solve(stoi(argv[1]),stoi(argv[2]),argc>3?stoi(argv[3]):0,argc>4?stoi(argv[4]):-1);
}
