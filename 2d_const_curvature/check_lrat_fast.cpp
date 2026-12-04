// Verify a 4-coloring refutation in the RUP fragment of LRAT.
// Compile with c++ -O2 -std=c++17 check_lrat_fast.cpp -o check_lrat_fast.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <set>
#include <utility>
#include <vector>
using namespace std;
static void check(bool ok) {
    if (!ok) { fputs("Invalid graph or refutation.\n",stderr); exit(1); }
}
static int variable(int lit) { return (abs(lit)-1)/4+1; }
static int color(int lit) { return (abs(lit)-1)%4; }
static unsigned key(int a) { return 2*abs(a)+(a<0); }
struct Input {
    FILE* file;
    char buffer[65536];
    size_t at=0, end=0;
    explicit Input(const char* path):file(strcmp(path,"-")==0 ? stdin : fopen(path,"rb")) {check(file);}
    int get() {
        if (at==end) {end=fread(buffer,1,sizeof(buffer),file); at=0;}
        return at==end?EOF:buffer[at++];
    }
    bool number(int& n) {
        int c=get();
        while(c!=EOF && c<=32)c=get();
        if(c==EOF)return false;
        bool minus=c=='-';if(minus)c=get();
        check(c>='0'&&c<='9'); long value=0;
        do {value=value*10+c-'0';check(value<=2000000000);c=get();}while(c>='0'&&c<='9');
        check(c==EOF||c<=32);n=minus?-value:value;return true;
    }
};
int main(int argc,char**argv) {
    check(argc==4);
    Input graph(argv[1]);int n,m;check(graph.number(n)&&graph.number(m)&&n>0&&m>0&&n<10000000);
    set<pair<int,int>> edges;
    for(int i=0,u,v;i<m;i++) {
        check(graph.number(u)&&graph.number(v));if(u>v)swap(u,v);
        check(u>=1&&u<v&&v<=n&&edges.emplace(u,v).second);
    }
    FILE* cnf=fopen(argv[2],"r");check(cnf);
    int vars,count;check(fscanf(cnf,"p cnf %d %d",&vars,&count)==2 && vars==4*n && count>0);
    vector<vector<int>> clauses(1); vector<pair<int,int>> fixed;
    for(int i=0;i<count;i++){
        vector<int> cl;
        int l;do{check(fscanf(cnf,"%d",&l)==1);if(l){check(abs(l)<=vars);cl.push_back(l);}}while(l);
        set<int> distinct(cl.begin(),cl.end());check(distinct.size()==cl.size());
        if(cl.size()==1){
            check(cl[0]>0);int v=variable(cl[0]),c=color(cl[0]);
            for(auto [w,d]:fixed)check(c!=d&&v!=w&&edges.count(minmax(v,w))==1);
            fixed.emplace_back(v,c);
        }else if(cl.size()==2){
            int a=cl[0],b=cl[1];check(a<0&&b<0);
            int v=variable(a),w=variable(b);
            check(v==w||(color(a)==color(b)&&edges.count(minmax(v,w))==1));
        }else{
            check(cl.size()==4);for(int a:cl)check(a>0&&variable(a)==variable(cl[0]));
        }
        clauses.push_back(move(cl));
    }
    fclose(cnf);Input proof(argv[3]);vector<int> assigned(2*vars+2);int id;
    while(proof.number(id)){
        check(id==int(clauses.size()));
        vector<int> cl;int a;
        while(true){check(proof.number(a));if(!a)break;check(abs(a)<=vars&&assigned[key(a)]!=id);
            assigned[key(-a)]=id;cl.push_back(a);}
        bool conflict=false;int h;
        while(true){check(proof.number(h));if(!h)break;
            check(!conflict&&h>0&&h<id);int remaining=0,unit=0;
            for(int v:clauses[h]){
                check(assigned[key(v)]!=id);
                if(assigned[key(-v)]!=id){++remaining;unit=v;check(remaining<=1);}
            }
            if(remaining)assigned[key(unit)]=id;else conflict=true;
        }
        check(conflict);clauses.push_back(move(cl));
    }
    check(clauses.back().empty());
    printf("Verified graph with %d vertices, %d edges and %zu RUP inferences.\n",n,m,clauses.size()-1-count);
}
