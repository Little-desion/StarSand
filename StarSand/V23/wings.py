from pathlib import Path
source=Path('studies/shell02.glsl')
if not source.exists():source.write_text(Path('shot/remnant.glsl').read_text())
s=source.read_text()
s=s.replace("float az=.115+.009*dt;","float az=.264+.012*dt;")
s=s.replace("float tilt=-.179-.009*min(8.,dt);","float tilt=-.297-.008*min(8.,dt);")
s=s.replace("vec3 ray=a+b*mid;","""vec3 ray=a+b*mid;
    vec3 e=(ray*width+sc);
    vec4 volume=turb(e*.49+.013*age);
    vec4 curve=turb(e*.881+.109*volume.xyz-.0031*age);
    vec3 deviation=vec3(.163,.103,.146)*(volume.xyz+.55*curve.xyz);
    ray+=deviation*(1.-.51*abs(dot(normalize(ray),b)));
    impact=length(ray);""").replace("if(impact>1.178","if(impact>1.486")
s=s.replace("vec3(.755,.913,.688)","vec3(.716,.874,.666)")
s=s.replace("vec3(.062,-.691,.091),vec3(.51,.885,.612)","vec3(.062,-.861,.057),vec3(.499,.946,.647)")
s=s.replace("vec3(-.031,.755,-.073),vec3(.619,.963,.713)","vec3(-.07,.733,-.01),vec3(.601,1.142,.523)")
s=s.replace(".0,age,.961",".0,age,.741").replace("-1.,age,1.86","-1.,age,1.54").replace("1.,age,1.13","1.,age,1.25")
s=s.replace("S(-.673,-.061,n.y*side+.31*j.x+.16*u.z)","S(-.772,.024,n.y*side+.47*j.x+.38*u.z)")
s=s.replace("float edge=exp(-abs(pin)*11.6);","float edge=exp(-abs(pin)*10.1)*(.43+.69*S(-.28,.46,u.z+.56*d.w+.46*j.z));")
s=s.replace("float size){","float size){",1)
s=s.replace("float energy=(depth*(current*.61+mist)+rim*.541+.688*sweep)","float energy=(depth*(current*.651+mist)+rim*.51+.455*sweep)")
s=s.replace("sum+=lamp*center*(1.124+.288*flash);","sum+=lamp*center*(.987+.387*flash);")
Path('shot/remnant.glsl').write_text(s)

