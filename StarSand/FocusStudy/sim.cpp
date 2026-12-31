#include <cmath>
#include <algorithm>
#include <vector>
#include <fstream>
#include <cstdio>
using namespace std;
struct V {
 double x=0,y=0,z=0;
 V operator+(V b) const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b) const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double t) const{return {x*t,y*t,z*t};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 double sq()const{return dot(*this);}
};
struct Q {
 V v; double a=1;
 void step(V w,double dt){
  V dv=(w*a+w.cross(v))*(dt*.5);
  a-=w.dot(v)*dt*.5;v=v+dv;
  double s=1/sqrt(a*a+v.sq());v=v*s;a*=s;
 }
};
struct Ball{
 V p,v,w; Q q; double r,invm;int next;
};
int cell(V p){
 int x=floor((p.x+32)*1.46),z=floor((p.z+32)*1.46);
 return min(94,max(1,z))*96+min(94,max(1,x));
}
int main(){
 ifstream f("physics.txt");int n,N;f>>n>>N;
 vector<Ball> B(N);
 vector<int> grid(96*96,-1);
 for (int i=0;i<N;i++){
   auto &b=B[i];
   f>>b.p.x>>b.p.y>>b.p.z>>b.r>>b.v.x>>b.v.y>>b.v.z>>b.w.x>>b.w.y>>b.w.z;
   b.invm=(i<n)?1/(b.r*b.r*b.r):0.;
   if(i>=n){int k=cell(b.p);b.next=grid[k];grid[k]=i;}
 }
 double dt=1/180.;
 FILE* out=fopen("cache.bin","wb");
 for(int s=0;s<=10*180;++s){
   double tm=s*dt;
   if(s%3==0){
     for(int i=0;i<n;i++){
       auto &a=B[i];float row[8]={(float)a.p.x,(float)a.p.y,(float)a.p.z,(float)a.r,(float)a.q.v.x,(float)a.q.v.y,(float)a.q.v.z,(float)a.q.a};
       fwrite(row,sizeof(float),8,out);
     }
   }
   vector<int> list=grid;
   for(int i=0;i<n;++i){
     auto &a=B[i];
     double wind=1.14*max(0.,1.-tm/1.84);
     a.v=a.v*(1-.154*dt)+V{wind,-6.34,0.}*dt;
     a.w=a.w*(1-.085*dt);
     a.p=a.p+a.v*dt;
     int k=cell(a.p);
     a.next=list[k];list[k]=i;
   }
   for(int iter=0;iter<4;iter++){
     for(int i=0;i<n;i++){
       auto &a=B[i];
       if(a.p.y<-15)continue;
       int k=cell(a.p);
       for(int z=-96;z<97;z+=96)
       for(int g=k+z-1;g<=k+z+1;g++)
       for(int j=list[g];j>=0;j=B[j].next) {
         if(j<=i)continue;
         auto &b=B[j];
         V d=a.p-b.p; double ds=d.sq();double r=a.r+b.r;
         if(ds>r*r||ds<1.e-9)continue;
         double l=sqrt(ds);V axis=d*(1/l);
         double fa=a.invm/(a.invm+b.invm),fb=1-fa;
         double adjust=.66*max(.0,r-l-.00007);
         a.p=a.p+axis*(fa*adjust);b.p=b.p-axis*(fb*adjust);
         V dv=a.v-b.v-(a.w*a.r+b.w*b.r).cross(axis);
         double vn=axis.dot(dv);
         if(vn>0)continue;
         double impulse=-vn*((vn<-.46)?1.373:1.);
         V tang=dv-axis*vn;double vlen=sqrt(tang.sq());
         V shear=tang*(-min(.39*impulse/(vlen+1.e-9),.279));
         V J=axis*impulse+shear;
         a.v=a.v+J*fa;b.v=b.v-J*fb;
         V torque=axis.cross(shear)*(-2.5);
         a.w=a.w+torque*(fa/a.r);b.w=b.w+torque*(fb/b.r);
         double drag=.095*impulse;
         a.w=a.w*max(0.,1.-drag*fa/(a.r*sqrt(a.w.sq())+.0001));
         if(j<n)b.w=b.w*max(0.,1.-drag*fb/(b.r*sqrt(b.w.sq())+.0001));
       }
     }
   }
   for(int i=0;i<n;i++) B[i].q.step(B[i].w,dt);
 }
 fclose(out);
}

