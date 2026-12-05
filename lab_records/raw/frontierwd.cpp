#include<cstdio>
#include<cstdint>
#include<vector>
#include<iostream>
#include<fstream>
#include<bit>
#include<iomanip>
#include<array>
using namespace std;
int main(int argc,char**argv){ifstream input(argv[1]);vector<unsigned> c;unsigned x;while(input>>hex>>x)c.push_back(x);unsigned b[32]{};for(unsigned a:c){a^=c[0];while(a){unsigned p=31-__builtin_clz(a);if(!b[p]){b[p]=a;break;}a^=b[p];}}vector<unsigned> v{c[0]};for(unsigned a:b)if(a){int n=v.size();for(int i=0;i<n;i++)v.push_back(v[i]^a);}int wd[33]{};for(auto a:v)wd[__builtin_popcount(a^c[0])]++;for(int w=0;w<=12;w++)cerr<<"wd "<<w<<" "<<wd[w]<<"\n";int hist[200]{};vector<unsigned> low; for(unsigned a:v)if(__builtin_popcount(a)==15){int ct=0;for(auto j:c)ct+=__builtin_popcount(a^j)<12;hist[ct]++; if(ct<=7)low.push_back(a);}cerr<<c.size()<<" span "<<v.size()<<"\n";for(int i=0;i<64;i++)if(hist[i])cerr<<i<<" "<<hist[i]<<"\n";if(argc>2){ofstream out(argv[2]);for(auto a:low)out<<hex<<setfill('0')<<setw(8)<<a<<"\n";}}
