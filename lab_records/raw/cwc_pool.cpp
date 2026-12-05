#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <string>
#include <vector>
#include <iostream>
using namespace std;
int main(int argc,char**argv){int pos=atoi(argv[1]);FILE*in=fopen(argv[2],"r"),*p=fopen(argv[3],"rb");uint32_t w;vector<uint32_t>core;while(fscanf(in,"%x",&w)==1)if(!(w>>pos&1))core.push_back(w);int hist[646]={};int k=0;while(fread(&w,4,1,p)){int h=0;for(uint32_t c:core)if(__builtin_popcount(c^w)<12)++h;hist[h]++;if(h<=atoi(argv[4]))printf("%08x %d\n",w,h);}for(int i=0;i<25;i++)fprintf(stderr,"%d:%d ",i,hist[i]);fprintf(stderr,"\n");}
