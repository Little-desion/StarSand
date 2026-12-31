// Cache the homologous density and emissivity distribution on a 3-D grid.
uniform float side;
void main(){
 vec2 index=gl_FragCoord.xy/side;
 float z=(floor(index.x)+floor(index.y)*16.+.5)/side;
 vec3 u=(vec3(fract(index),z)-.5)*3.04;
 float r=length(u);
 if(r>1.49||r<.04){ frag=vec4(0.);return; }
 vec3 d=u/r;
 vec3 w=vec3(d.x*1.13,d.y*.94,d.z);
 vec3 jets=normalize(vec3(.89,.41,-.57));
 float axis=abs(dot(d,jets));
 float inhom=fb(w*2.84+2.14);
 float b=fb(w*6.2);
 float shell=.918+.82*(inhom-.483)+.27*pow(axis,7.)+.19*(b-.51);
 vec3 base=2.8*u+2.03*w;
 vec3 flow=base+.88*V(base*.72)+.28*V(base*2.21)+.138*V(base*5.74);
 float fold=fb(flow*1.4);
 float fine=fb(3.36*flow+1.21*fold);
 float pin=fb(7.12*flow+fine*.94);
 float depth=r-shell+.27*(fold-.44)+.08*(fine-.5);
 float shock=exp(-abs(depth)*24.);
 float stria=fb(11.*d+2.11*u+fold*.54);
 float fingers=exp(-abs(depth+.23)*5.9)*pow(sat(stria*1.91-.32),4.2);
 float spline=exp(-abs(fine-.49)*24.)*.84+.19;
 float tangle=(.21+.91*pin)*(.29+.93*fold)*(.17+1.55*spline);
 float filaments=shock*tangle*(.08+1.84*S(.34,.71,fold));
 filaments+=fingers*tangle*.59*(.49+fine);
 float haze=exp(-abs(depth-.041)*7.5)*(.21+.93*fold*fold)*(.32+.63*pin);
 float heart=exp(-abs(depth+.251)*5.1)*(.26+.88*pin*pin)*(.42+.71*fold);
 float knots=ga((depth+.085+.083*(pin-.43))*27.)*(.04+1.97*sq(S(.34,.69,fine)))*(.1+1.7*pin*pin);
 float ash=ga((depth+.164)*9.)*sq(S(.28,.67,fold))*(.34+pin*.75);
 float cold=S(.274,.638,.51*inhom+.45*b-.227*d.x+.14*d.y+.17*(pin-.5));
 frag=vec4(filaments*.72+knots*.59,.65*haze+.51*heart,cold,ash);
}
