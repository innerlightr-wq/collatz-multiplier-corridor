// Independent inputs: two bands, the displacement update, and the state s.
// Re-use the C++ transition engine. No saved extrema or count files are read.
#define TRANSFER_ONLY
#include "loops.cpp"

mpz_class count_at(const Row& r, int i, int j, int h){
    int key=18*h+3*i+j;
    if(key >= int(r.loc.size()) || r.loc[key]<0) return 0;
    return r.items[r.loc[key]].number;
}
int main(){
    for(int D:{300,500}){
        Row s; s.add(4,0,0,4,1);
        vector<Row> left{s},right{s};
        // left[i] = e_s^t B^i and right[i] = B^i e_s.
        for(int k=1;k<=24;k++){
            Row f=left.back(),g=right.back();
            advance(f,false,B,D);
            advance(g,true,B,D);
            assert(dot(s,g).n==dot(f,s).n);
            left.push_back(f); right.push_back(g);
        }
        for(int i=0;i<=24;i++){
            Row f=left[i];
            advance(f,false,A,D);
            for(int j:{23,24}) if(i<=j)
                cout<<"R "<<D<<" "<<j<<" "<<i<<" "<<dot(f,right[j-i]).n<<"\n";
            if(i!=23)continue;
            for(int k:{0,1,2,3,4,6,11,23}){
                auto& g=right[k];
                int active=0;
                for(int a=0;a<f.size;a++){
                    int t=f.items[a].key;
                    if(t<int(g.loc.size()) && g.loc[t]>=0)active++;
                }
                // Numerator, denominator, then individual terms at s and (1,2,169).
                cout<<"K "<<D<<" "<<k<<" "<<active<<" "<<dot(f,g).n<<" "<<dot(s,g).n
                    <<" "<<count_at(f,0,0,4)*count_at(g,0,0,4)
                    <<" "<<count_at(f,1,2,169)*count_at(g,1,2,169)<<"\n";
            }
            cout<<"B "<<D<<" "<<dot(s,right[24]).n<<"\n";
        }
    }
}
