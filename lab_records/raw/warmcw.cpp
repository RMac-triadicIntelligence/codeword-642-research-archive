#define main othermain
#include "/workspace/scratch/1acecbb674ee/frontier/frontier.cpp"
#undef main
#include <chrono>
void fill(Walk& w,Rng&rng){while(!w.buckets[0].empty()){auto& a=w.buckets[0];w.force(a[choose(rng,a.size())]);}}
void climb(Walk& w,Rng&rng) {
    for (;;) {
        fill(w,rng);
        auto selected=w.ids();std::shuffle(selected.begin(),selected.end(),rng);
        bool changed=false;
        for (auto x:selected) {
            Ids free;
            for (auto y:w.g.adjacent[x]) if(!w.in_code[y] && w.count[y]==1)free.push_back(y);
            if(free.size()<2)continue;
            std::shuffle(free.begin(),free.end(),rng);
            for (size_t i=0;!changed && i<free.size();i++)
                for (size_t j=0;!changed && j<i;j++) {
                    int a=free[i],b=free[j];
                    if(!conflict(w.g.words[a],w.g.words[b])){
                        w.force(a);w.force(b);changed=true;
                    }
                }
            if(changed) break;
        }
        if(!changed) break;
    }
}
int main(int argc,char**argv){
 if(argc!=8)return 2;
 auto core=load(argv[1]);Words candidates;std::ifstream in(argv[2]);Word wd;while(in>>std::hex>>wd)candidates.push_back(wd);
 Graph graph({},candidates,0);Walk w(graph);
 Rng rng(std::stoul(argv[4]));int restarts=std::stoi(argv[5]),moves=std::stoi(argv[6]);
 Ids best;auto supplied=load(argv[7]);for (int i=0;i<int(candidates.size());++i) if(std::find(supplied.begin(),supplied.end(),candidates[i])!=supplied.end())best.push_back(i);std::cout<<"warm="<<core.size()+best.size()<<" pool="<<candidates.size()<<std::endl;
 for (int j=0;j<restarts;j++){
   w.reset((j%5)?best:Ids{});climb(w,rng);Ids recent=w.ids();int local=recent.size();
   for(int t=0;t<moves;t++){
     int perturb=choose(rng,100);
     if (perturb<30 && !w.buckets[1].empty()){
        auto x=w.buckets[1][choose(rng,w.buckets[1].size())];w.force(x);
     }else {
        int n=1+choose(rng,4);
        while(n--) { int x=choose(rng,graph.words.size()); if(!w.in_code[x])w.force(x); }
     }
     climb(w,rng);
     if(w.size>int(best.size())){
       best=w.ids();auto result=core;for(auto x:best)result.push_back(graph.words[x]);save(result,argv[3]);std::cout<<"best="<<result.size()<<" restart="<<j<<" move="<<t<<std::endl;
     }
     if(w.size>=local || choose(rng,100)<6) {local=w.size;recent=w.ids();}else w.reset(recent);
     if(t%1000==999){recent=best;local=best.size();w.reset(best);}
   }
 }
}
