// Rebuild the comparison columns using the integer representatives from
// clock.cpp. No reference tables are read. Input rows index starting states.
#define REUSE_MASK
#include "phase.cpp"
#include <map>
#include <set>
struct Column { vector<Integer> v; vector<int> active;
    Column(int size,int i):v(size),active{i}{v[i]=1;}
};
struct Engine {
    int cap,size,origin;
    Edges fw[2][3];
    vector<vector<int>> bw[2][3][3];
    Mask A=mask(485,1/r,v/r), B=mask(1054,1,1/r), T;
    set<int> reach;
    Engine(int D):cap(D),size(9*(2*D+1)),origin(key(0,0,4,D)){
        T.assign(A.begin(),A.begin()+479);
        int lo=0;
        for(auto e:T)lo+=e.rise;
        if(304-lo<0 || 304-lo>1)throw logic_error("wrong final increment");
        T.push_back({304-lo,1});
        for(int inc:{0,1})for(int h:{1,2}){
            auto &tr=fw[inc][h];tr=moves(D,inc,h);
            for(int prev:{1,2}){
                auto& rev=bw[inc][h][prev];
                rev.resize(size);
                for(int a=0;a<size;a++)if(a%9/3<=prev && a%3<=prev){
                    for(int b:tr[a])if(b>=0)rev[b].push_back(a);
                }
            }
        }
        reach.insert(origin);
        for(;;){
            size_t old=reach.size();
            for(const auto* word:{&A,&B}){
                vector<int> x(reach.begin(),reach.end()),y;
                vector<int> mark(size);
                for(auto step:*word){
                    auto &tr=fw[step.rise][step.top];
                    for(int a:x)for(int b:tr[a])if(b>=0 && !mark[b]){
                        y.push_back(b);mark[b]=1;
                    }
                    x.swap(y);y.clear();
                    for(int b:x)mark[b]=0;
                }
                reach.insert(x.begin(),x.end());
            }
            if(old==reach.size())break;
        }
    }
    void apply(const Mask& word,Column& col){
        vector<Integer> other(size);
        vector<int> active;
        for(int l=int(word.size())-1;l>=0;l--){
            auto e=word[l]; int prev=l?word[l-1].top:2;
            auto& rev=bw[e.rise][e.top][prev];
            for(int j:col.active){
                for(int i:rev[j]){
                    if(other[i]==0)active.push_back(i);
                    other[i]+=col.v[j];
                }
                col.v[j]=0;
            }
            other.swap(col.v);active.swap(col.active);active.clear();
        }
    }
    void report(int k,string label,const Column& z,const Column& w){
        int l=origin,h=origin,n=0;
        if(z.v[origin]<=0)throw logic_error("missing return");
        for(int i:reach){
            if((z.v[i]==0)!=(w.v[i]==0))throw logic_error("support mismatch");
            if(z.v[i]==0)continue;
            n++;
            if(w.v[i]*z.v[l]<w.v[l]*z.v[i])l=i;
            if(w.v[i]*z.v[h]>w.v[h]*z.v[i])h=i;
        }
        cout<<cap<<" "<<k<<" "<<label<<" "<<reach.size()<<" "<<n;
        for(int i:{l,h,origin})cout<<" "<<i%9/3<<" "<<i%3<<" "<<i/9-cap<<" "<<w.v[i]<<" "<<z.v[i];
        cout<<endl;
    }
    void run(){
        Column z(size,origin),u(size,key(1,0,20,cap));
        apply(T,u);
        for(int i=0;i<23;i++)apply(B,u);
        for(int k=1;k<=23;k++){
            apply(B,z);
            if(k!=6 && k!=10 && k!=11 && k!=12 && k!=13 && k!=23)continue;
            auto w=z;apply(B,w);report(k,"B",z,w);
            w=z;apply(A,w);for(int j=0;j<23;j++)apply(B,w);
            report(k,"C",z,w);
            report(k,"T",z,u);
        }
    }
};
int main(int argc,char** argv){if(argc!=2)throw logic_error("give a cutoff");int d=stoi(argv[1]);if(d!=300 && d!=500)throw logic_error("invalid cutoff");Engine(d).run();}
