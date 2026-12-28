// Grid router for the two Gambit boards. Signal layers F/B and two reference planes.
// Input in mm. Pads use bounding rectangles. Route endpoints sit within a grid step of pad centres.
#include <algorithm>
#include <cmath>
#include <vector>
#include <map>
#include <cstdio>
#include <string>
#include <iostream>
#include <queue>
using namespace std;
const double pitch=.125,via=.30,sep=.211;
int W,H,N;
struct Pad{double x,y,w,h;int layer,net;};
vector<Pad> pads;
struct Obstacle{double x,y,rx,ry,r;int side,id;};
vector<Obstacle> geo;
int X(int u){return u%W;}
int Y(int u){return u%N/W;}
int point(double x,double y){return int(round(x/pitch))+W*int(round(y/pitch));}
vector<unsigned char> block;
vector<int> dista,prevs;
void occupy(Obstacle o,int net,double radius){
 double s=o.r+radius+sep,v=o.r+via+sep;
 if(o.id==net && o.r>0 && o.side!=2)return;
 double d=max(s,v);
 for(int y=max(0,int((o.y-o.ry-d)/pitch));y<=min(H-1,int((o.y+o.ry+d)/pitch));y++){
 double dy=max(0.,fabs(o.y-y*pitch)-o.ry);
 for(int x=max(0,int((o.x-o.rx-d)/pitch));x<=min(W-1,int((o.x+o.rx+d)/pitch));x++){
 double dx=max(0.,fabs(o.x-x*pitch)-o.rx),q=dx*dx+dy*dy;
 int p=y*W+x;
 if(q<v*v)block[p]|=4;
 if(o.id!=net && q<s*s)block[p]|=(o.side==2?3:(1<<o.side));
 }}
}
using Node=pair<int,int>;
int main(){
 double w,h;int n;cin>>w>>h>>n;
 W=round(w/pitch)+1;H=round(h/pitch)+1;N=W*H;
 block.resize(N);dista.resize(2*N);prevs.resize(2*N);
 for(int i=0;i<n;i++){
 Pad p;cin>>p.x>>p.y>>p.w>>p.h>>p.layer>>p.net;
 pads.push_back(p);geo.push_back({p.x,p.y,p.w/2,p.h/2,0,p.layer,p.net});
 }
 int a,b;double width;
 while(cin>>a>>b>>width){
 auto start=pads[a];int net=start.net;
 int src=point(start.x,start.y),dst=b<0?src:point(pads[b].x,pads[b].y);
 fill(block.begin(),block.end(),0);
 double rad=width/2;
 for(auto &g:geo)occupy(g,net,rad);
 fill(dista.begin(),dista.end(),1000000000);
 priority_queue<Node,vector<Node>,greater<Node>> heap;
 auto push=[&](int p,int parent,int cost){
  if(dista[p]<=cost)return;
  dista[p]=cost;prevs[p]=parent;
  int dx=abs(X(p)-X(dst)),dy=abs(Y(p)-Y(dst));
  int heur=b<0?0:(10*max(dx,dy)+4*min(dx,dy));
  heap.emplace(cost+heur,p);
 };
 push(src,-1,0);if(start.layer==2)push(src+N,-1,0);
 int end=-1;
 int margin=ceil((.52+max(rad,via))/pitch);
 while(!heap.empty()){
  int u=heap.top().second;heap.pop();
  int z=u/N,pos=u%N;
  if(b<0?(!(block[pos]&4)):(pos==dst&&(pads[b].layer==2||!z))){end=u;break;}
  if(b>=0&&width<.60&&!(block[pos]&4))push(pos+(1-z)*N,u,dista[u]+390);
  for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){
   if(!i&&!j)continue;
   int v=u+i+j*W;
   if(X(v)<margin||Y(v)<margin||X(v)>=W-margin||Y(v)>=H-margin)continue;
   if(block[v%N]&(1<<z))continue;
   int turn=prevs[u]>=0 && v-u!=u-prevs[u]?18:0;
   push(v,u,dista[u]+(i*j?14:10)+turn);
  }
 }
 if(end<0){cerr<<"FAIL "<<a<<" "<<b<<" net "<<net<<endl;continue;}
 vector<int> path;
 for(int p=end;p>=0;p=prevs[p])path.push_back(p);
 auto putvia=[&](int p){
  cout<<"v "<<net<<" "<<X(p)*pitch<<" "<<Y(p)*pitch<<"\n";
  geo.push_back({X(p)*pitch,Y(p)*pitch,0,0,via,2,net});
 };
 if(b<0)putvia(end);
 for(int i=0;i+1<path.size();){
  int u=path[i],j=i+1;
  if(path[j]/N!=u/N){putvia(u);i++;continue;}
  int delta=path[j]-u;
  while(j+1<path.size() && path[j+1]-path[j]==delta)j++;
  int v=path[j];
  cout<<"t "<<net<<" "<<u/N<<" "<<width<<" "<<X(u)*pitch<<" "<<Y(u)*pitch<<" "<<X(v)*pitch<<" "<<Y(v)*pitch<<"\n";
  // Rasterize straight runs into short sections for subsequent clearance checks.
  if(X(u)==X(v)||Y(u)==Y(v))
   geo.push_back({(X(u)+X(v))*pitch/2,(Y(u)+Y(v))*pitch/2,abs(X(u)-X(v))*pitch/2,abs(Y(u)-Y(v))*pitch/2,rad,u/N,net});
  else for(int t=i;t<=j;t++)geo.push_back({X(path[t])*pitch,Y(path[t])*pitch,0,0,rad,u/N,net});
  i=j;
 }
 }
}
