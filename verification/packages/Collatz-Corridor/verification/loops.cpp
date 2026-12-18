#ifdef NDEBUG
#error Compile with assertions enabled
#endif
// Exact s-to-s loop and first-return counts for one and two full runs.
// C++17 with GMP and GMPXX. Compile with assertions enabled.
// The masks use local count coordinates, reset after each A or B.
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

mpz_class power(unsigned long b,int i){
    mpz_class z;mpz_ui_pow_ui(z.get_mpz_t(),b,i);return z;
}
vector<Band> bands(bool A){
    // A at l=1/r, B at l=1. For each candidate interval enforce
    // admissibility also at u=v/r or 1/r, as appropriate.
    mpz_class l=A ? power(2,485) : mpz_class(1);
    mpz_class m=A ? power(3,306) : mpz_class(1);
    mpz_class u=A ? power(3,359) : power(2,485);
    mpz_class v=A ? power(2,569) : power(3,306);
    vector<Band> out;
    int k=0;
    for(int t=0;t<=(A?485:1054);++t){
        while(l*power(3,k)<m)++k;
        if(k&&u*power(3,k-1)>v)throw logic_error("floor");
        int j=k;
        while(u*power(3,j+1)<=32*v)++j;
        if(l*power(3,j+1)<32*m||j-k<2||j-k>3)throw logic_error("ceiling");
        out.push_back({k,j-1});
        m*=2;v*=2;
    }
    assert(out.back().lo==(A?306:665));
    return out;
}
struct Count{
    mpz_class n=0;int maxH=0;
};
Count dot(const Row& f,const Row& g){
    Count c;
    for(int i=0;i<f.size;i++){
        auto &x=f.items[i]; int k=x.key;
        if(k>=int(g.loc.size())||g.loc[k]<0)continue;
        auto &y=g.items[g.loc[k]];
        c.n+=x.number*y.number;
        c.maxH=max(c.maxH,max(x.maxH,y.maxH));
    }
    return c;
}
const vector<Band> A=bands(true), B=bands(false);
void advance(Row& f,bool rev,const vector<Band>& M,int cap){
    Row next;
    const int last=M.size()-1;
    for(int z=0;z<last;++z){
        int t=rev ? last-z:z, u=rev?t-1:t+1;
        int dx=M[t].lo-M[u].lo,w=M[u].hi-M[u].lo;
        next.clear();
        for(int j=0;j<f.size;++j){
            auto& v=f.items[j];int k=v.key,h=Row::H(k);
            int x=k/3%3+dx,y=k%3+dx,d=y-x;
            if(!rev){
                for(int a=0;a<2;++a){
                    int b=(a+h)&1, I=x+a,J=y+b;
                    if(I<0||I>w||J<0||J>w)continue;
                    int e=J-I;
                    int g=(pw[a+pos(e)-pos(d)]*h+a*pw[pos(e)]-b*pw[pos(-e)])/2;
                    if(g<=0||(e&&g%3==0)||(cap&&g>cap))continue;
                    next.add(g,I,J,v.maxH,v.number);
                }
            }else{
                for(int a=0;a<2;++a)for(int b=0;b<2;++b){
                    int I=x-a,J=y-b;
                    if(I<0||I>w||J<0||J>w)continue;
                    int e=J-I;
                    int g=2*h-a*pw[pos(d)]+b*pw[pos(-d)];
                    int m=pw[a+pos(d)-pos(e)];
                    if(g<=0||g%m)continue;
                    g/=m;
                    if((e&&g%3==0)||(cap&&g>cap))continue;
                    next.add(g,I,J,v.maxH,v.number);
                }
            }
        }
        swap(f,next);
    }
}
void show(int cap,int j,int k, Count c){
    cout<<cap<<" "<<j<<" "<<k<<" "<<c.maxH<<" "<<c.n<<"\n"<<flush;
}
#ifndef TRANSFER_ONLY
int main(int argc,char**argv){
    int cap=argc>1?stoi(argv[1]):300;
    Row s;s.add(4,0,0,4,1);
    Row f=s,g=s;
    advance(g,true,A,cap);
    for(int i=0;i<23;i++){
        advance(f,false,B,cap);advance(g,true,B,cap);
        if(i%4==2)cerr<<"cap "<<cap<<" completed "<<i+1<<" B blocks per side\n";
    }
    Row f23=f;
    advance(f23,false,A,cap);
    advance(f,false,B,cap);advance(f,false,A,cap);
    Row g24=g;advance(g24,true,B,cap);
    for(int j:{23,24}){
        auto c=dot(j==23?f23:f,s);
        auto u=dot(s,j==23?g:g24);
        assert(c.n==u.n&&c.maxH==u.maxH);
        show(cap,j,0,c);
    }
    for(int j:{23,24})for(int k:{23,24})if(j+k<48)
        show(cap,j,k,dot(j==23?f23:f,k==23?g:g24));
    return 0;
}
#endif
