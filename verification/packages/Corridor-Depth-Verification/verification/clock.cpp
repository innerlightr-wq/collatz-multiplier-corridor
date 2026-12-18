// Compile with g++ -std=c++17 -O3 clock.cpp -lgmpxx -lgmp -o clock
// Output rows are M D N_D(M), with the last field an exact decimal integer.
#include <algorithm>
#include <gmpxx.h>
#include <array>
#include <iostream>
#include <vector>
#include <stdexcept>

using Integer = mpz_class;
using Edges = std::vector<std::array<int,2>>;
using namespace std;

int F(int x) {return x%2 ? (3*x+1)/2 : x/2;}

// Offsets i,j from the minimum permitted odd count at the current step.
// K < 27 permits offsets no larger than two. Negative displacements are
// allowed in memory. There is no sign or mod-three pruning.
int key(int i, int j, int H, int D) {
    return 9*(H+D) + 3*i+j;
}

Edges moves(int D, int rise, int high) {
    Edges next(9*(2*D+1), {-1,-1});
    int p[]={1,3,9};
    for (int i=0;i<3;i++) for(int j=0;j<3;j++) for (int H=-D;H<=D;H++) {
        // Solve l*R - r*X = H using one integer representative.
        // All solutions differ by an integer multiple of (r,l).
        // Adding this vector flips both parities. Adding twice this
        // vector leaves the next displacement unchanged.
        int l=p[max(0,j-i)],r=p[max(0,i-j)];
        int R=(l==1? H:0), X=(l==1?0:-H);
        for (int bit=0;bit<2;bit++,R+=r,X+=l) {
            int u=i+(R%2!=0)-rise, v=j+(X%2!=0)-rise;
            if (u<0 || v<0 || u>high || v>high) continue;
            int h=p[max(0,v-u)]*F(R) - p[max(0,u-v)]*F(X);
            if(abs(h)>D) continue;
            next[key(i,j,H,D)][bit] = (u==v && h==0) ? -2 : key(u,v,h,D);
        }
    }
    return next;
}

#ifndef REUSE_EDGES
Integer count(int M,int m,int D) {
    // Set K to the record peak. Work with the same inequality 1 <=
    // 3^J / 2^t <= K at every time, including the final 39 steps.
    Integer num, den=Integer(1)<<(M-39);
    mpz_ui_pow_ui(num.get_mpz_t(),3,m-1);
    if (num>=27*den || num<=9*den) throw logic_error("unexpected K");
    Edges step[2][3];
    for(int u=0;u<=1;u++) for(int v=1;v<=2;v++)step[u][v]=moves(D,u,v);
    vector<Integer> f(9*(2*D+1)),g(f.size());
    vector<int> active{key(0,0,4,D)},fresh;
    f[active.front()]=1;
    Integer two=1,three=1,result=0;
    for(int t=1;t<=M;t++){
        two*=2;
        int rise=three<two;
        if(rise)three*=3;
        // three=3^mu where mu is the least J with 3^J>=2^t.
        // mu+1 is always allowed. Test mu+2 by cross multiplication.
        int high=1+(9*three*den<=num*two);
        const auto& edges=step[rise][high];
        for(int s:active){
            for(int k:edges[s]){
                if(k==-1)continue;
                if(k==-2){
                    if (t!=M) throw logic_error("earlier meeting");
                    result+=f[s];
                    continue;
                }
                if(g[k]==0)fresh.push_back(k);
                g[k]+=f[s];
            }
            f[s]=0;
        }
        f.swap(g);
        active.swap(fresh);
        fresh.clear();
    }
    if(result==0) throw logic_error("no meeting");
    return result;
}
int main(){
    for(int D:{300,500})for(auto [M,m]:{pair{25815,16266},pair{50542,31867}}) {
        auto N=count(M,m,D);
        cout<<M<<' '<<D<<' '<<N<<endl;
    }
}

#endif
