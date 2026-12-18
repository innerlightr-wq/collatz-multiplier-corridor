// Compare two explicitly defined count bands starting from s = (0,0,4).
// g++ -O3 -std=c++17 phase.cpp -lgmpxx -lgmp -o phase
#define REUSE_EDGES
#include "clock.cpp"
#include <string>

struct Layer { int rise, top; };
using Mask = vector<Layer>;
Integer power(unsigned a, int n){
    Integer p;
    mpz_ui_pow_ui(p.get_mpz_t(),a,n);
    return p;
}
const mpq_class r(power(3,306),power(2,485));
const mpq_class v(power(3,665),power(2,1054));

Mask mask(int length,mpq_class low,mpq_class high) {
    // mu = smallest permitted count. l and u are the extreme
    // coefficient values at count mu. No floating point is used.
    Integer l=low.get_num(),a=low.get_den(),u=high.get_num(),b=high.get_den();
    Mask out;
    for(int t=1;t<=length;++t){
        a*=2; b*=2;
        int inc=l<a;
        if(inc){l*=3;u*=3;}
        if (l<a || l>=3*a || 9*u>32*b || 81*u<=32*b)throw logic_error("unexpected band");
        out.push_back({inc,1+(27*u<=32*b)});
    }
    return out;
}
void append(Mask& m,const Mask& block,int n){
    for(int i=0;i<n;i++)m.insert(m.end(),block.begin(),block.end());
}
#ifndef REUSE_MASK
void calculate(int D,string name,const Mask& steps) {
    Edges table[2][3];
    for(int u=0;u<2;u++)for(int v=1;v<=2;v++)table[u][v]=moves(D,u,v);
    int origin=key(0,0,4,D);
    vector<Integer> row(9*(2*D+1)),next(row.size());
    vector<int> active{origin},fresh;
    row[origin]=1;
    int mu=0,t=0;
    auto save=[&](char type,int k){
        cout<<name<<' '<<D<<' '<<type<<' '<<k<<' '<<t<<' '<<mu<<' '<<row[origin]<<endl;
    };
    save('d',0);
    for(auto step:steps) {
        const auto& tr=table[step.rise][step.top];
        for(int h:active){
            for(int k:tr[h])if(k>=0){
                if(next[k]==0)fresh.push_back(k);
                next[k]+=row[h];
            }
            row[h]=0;
        }
        row.swap(next);active.swap(fresh);fresh.clear();
        mu+=step.rise;++t;
        for(int k:{0,1,6,23}) {
            if(t==1054*k){
                if(mu!=665*k)throw logic_error("wrong denominator index");
                save('d',k);
            }
            if(t==24727+1054*k){
                if(mu!=15601+665*k)throw logic_error("wrong numerator index");
                save('n',k);
            }
        }
    }
}
int main(){
    const Mask A=mask(485,1/r,v/r),B=mask(1054,1,1/r);
    Mask local;append(local,B,23);append(local,A,1);append(local,B,23);
    const Mask single=mask(24727+1054*23,1/r,v/r);
    int i=0,j=0;
    for(size_t t=0;t<single.size();t++){
        i+=local[t].rise;j+=single[t].rise;
        if(i!=j || local[t].top!=single[t].top) {
            cout<<"first_difference "<<t+1<<" "<<i<<" "<<i+local[t].top<<" "<<j<<" "<<j+single[t].top<<endl;
            break;
        }
    }
    for(int D:{300,500}){
        calculate(D,"local",local);
        calculate(D,"single",single);
    }
}

#endif
