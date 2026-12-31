#version 410 core
uniform vec3 eye;
uniform mat3 view;
uniform float fl;
uniform int variant,passId;
in vec3 loc,axis,hub,extent;
in vec4 parameters;
out vec3 point,normal,local;
out float depth0;
flat out vec4 id;
flat out vec3 size;
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
   vec3 p=loc.xzy*extent.xzy;
   vec3 n=axis.xzy;
   if(variant==0){
      float r=.31*min(min(extent.x,extent.y),extent.z);
      vec3 q=sign(loc.xzy)*(extent.xzy-r*(1.-step(.951,abs(loc.xzy))));
      p=q;
   }
   if(parameters.x==12.){
        p.xz=R(parameters.w)*p.xz;
        n.xz=R(parameters.w)*n.xz;
   }
   p.xy=R(parameters.y)*p.xy;
   n.xy=R(parameters.y)*n.xy;
   point=hub+p;
   normal=n;local=loc.xzy;id=parameters;size=extent.xzy;
   if(passId==1){
      gl_Position=vec4(point.xy/vec2(55.,36.),-.433*point.z,1.);
   }else{
      vec3 q=view*(point-eye);
      depth0=q.z;
      gl_Position=vec4(q.xy*fl*vec2(1.125,2.),q.z*1.001-.3,q.z);
   }
}
