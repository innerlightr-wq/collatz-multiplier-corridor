#ifdef NDEBUG
#error Compile with assertions enabled
#endif
// Use only nonnegative column comparisons. "advance(...,true)" applies
// the paired block transfer to a column vector by walking in reverse.
#define TRANSFER_ONLY
#include "loops.cpp"
#undef TRANSFER_ONLY
void report(const Row &z,const Row &w,string name){
    mpq_class low=0,high=0;
    assert(w.size==z.size);
    for(int i=0;i<z.size;++i){
        const auto &p=z.items[i];
        int k=p.key;
        assert(k<int(w.loc.size())&&w.loc[k]>=0);
        mpq_class a(w.items[w.loc[k]].number,p.number); a.canonicalize();
        if(!i||a<low)low=a;
        if(!i||a>high)high=a;
    }
    cout<<name<<" "<<low.get_num()<<" "<<low.get_den()<<" "
        <<high.get_num()<<" "<<high.get_den()<<"\n";
    mpz_class diff=high.get_num()*low.get_den()-low.get_num()*high.get_den();
    cerr<<name<<" relative spread bits "<<long(mpz_sizeinbase(high.get_den().get_mpz_t(),2))
      +long(mpz_sizeinbase(low.get_num().get_mpz_t(),2)) - long(mpz_sizeinbase(diff.get_mpz_t(),2))<<"\n";
}
bool contains(const Row& r,int key){
    return key<int(r.loc.size())&&r.loc[key]>=0;
}
void restrict_to(Row& x,const Row& reach){
    Row out;
    for(int i=0;i<x.size;++i){
        auto& a=x.items[i];int k=a.key;
        if(contains(reach,k))out.add(Row::H(k),k/3%3,k%3,a.maxH,a.number);
    }
    swap(x,out);
}
int main(int argc,char**argv){
    int cap=stoi(argv[1]),k=stoi(argv[2]),j=stoi(argv[3]);
    assert(cap>=31&&k>=1&&k<=23&&j>=1&&j<=23);
    Row z;z.add(4,0,0,4,1);
    Row reach=z;
    for(int i=0;i<k;++i){
        advance(reach,false,B,cap);
        for(int u=0;u<reach.size;++u)reach.items[u].number=1;
    }
    assert(contains(reach,72));
    for(const auto* m:{&A,&B}){
        Row step=reach;advance(step,false,*m,cap);
        for(int u=0;u<step.size;++u)assert(contains(reach,step.items[u].key));
    }
    for(int i=0;i<k;++i)advance(z,true,B,cap);
    restrict_to(z,reach);

    assert(z.loc[72]>=0);
    cerr<<"Cap "<<cap<<" size "<<z.size<<" "<<reach.size<<"\n";
    cout<<cap<<" "<<k<<" "<<j<<" "<<z.size<<" "<<reach.size<<"\n";
    Row w=z;advance(w,true,B,cap);
    restrict_to(w,reach);report(z,w,"B");
    w=z;advance(w,true,A,cap);
    for(int i=0;i<j;++i)advance(w,true,B,cap);
    restrict_to(w,reach);report(z,w,"C");
    // T replaces the last A and ends at the peak profile, one level
    // above the lower count 304 for the first track, and H=20.
    vector<Band> T(A.begin(),A.begin()+480);
    T.push_back({304,305});
    Row tail;tail.add(20,1,0,20,1);
    advance(tail,true,T,cap);
    for(int i=0;i<j;++i)advance(tail,true,B,cap);
    restrict_to(tail,reach);
    report(z,tail,"T");
    cout<<"s "<<z.items[z.loc[72]].number<<"\n";

}
