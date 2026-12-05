#define main othermain
#include "/workspace/scratch/1acecbb674ee/frontier/frontier.cpp"
#undef main
int main(int argc,char**argv){
 if(argc!=8)return 2;auto core=load(argv[1]);Words pool;std::ifstream in(argv[2]);Word wd;while(in>>std::hex>>wd)pool.push_back(wd);
 auto supplied=load(argv[7]);
 int N=pool.size();std::vector<std::vector<unsigned char>> edge(N,std::vector<unsigned char>(N));std::vector<Ids> adj(N);
 for(int i=0;i<N;i++)for(int j=0;j<i;j++)if(conflict(pool[i],pool[j])){adj[i].push_back(j);adj[j].push_back(i);edge[i][j]=edge[j][i]=1;}
 Ids best;for(int i=0;i<N;i++)if(std::find(supplied.begin(),supplied.end(),pool[i])!=supplied.end())best.push_back(i);
 Rng rng(std::stoul(argv[4]));int reps=std::stoi(argv[5]),moves=std::stoi(argv[6]);
 std::cout<<"start="<<best.size()+core.size()<<" pool="<<N<<std::endl;
 for(int r=0;r<reps;r++){
   Ids set=best,count(N),tabu(N);std::vector<bool> inside(N);
   for(auto i:set){inside[i]=true;for(auto x:adj[i])count[x]++;}
   int x;do{x=choose(rng,N);}while(inside[x]);set.push_back(x);inside[x]=true;for(auto y:adj[x])count[y]++;
   int cost=count[x],lbest=cost,age=0;
   for(int step=0;step<moves;step++){
     if(cost==0){best=set;Words out=core;for(int j:set)out.push_back(pool[j]);save(out,argv[3]);std::cout<<"best="<<out.size()<<" restart="<<r<<" step="<<step<<std::endl;break;}
     int delta=10000,rp=-1,insert=-1;bool shake=age>60 && choose(rng,100)<10;
     Ids index;for(int j=0;j<(int)set.size();j++)if(count[set[j]])index.push_back(j);
     if(shake){rp=choose(rng,set.size());do{insert=choose(rng,N);}while(inside[insert]);delta=count[insert]-count[set[rp]]-edge[set[rp]][insert];}
     else{
      int choices=0;
      for(int j:index){
       int v=set[j];if(tabu[v]>step && index.size()>1)continue;
       for(int i=0;i<N;i++){if(inside[i])continue;int d=count[i]-count[v]-edge[v][i];if(d>delta||(tabu[i]>step&&cost+d>=lbest))continue;
        if(d<delta){delta=d;choices=0;}choices++;if(choose(rng,choices)==0){rp=j;insert=i;}
       }
      }
      if(rp<0){std::fill(tabu.begin(),tabu.end(),0);continue;}
     }
     int v=set[rp];set[rp]=insert;inside[v]=false;inside[insert]=true;for(int n:adj[v])count[n]--;for(int n:adj[insert])count[n]++;
     tabu[v]=step+3+choose(rng,10);tabu[insert]=step+1+choose(rng,3);cost+=delta;
     if(cost<lbest){lbest=cost;age=0;}else ++age;
   }
 }
}
