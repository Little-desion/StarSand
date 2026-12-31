// Position is in the local frame of the prism table in both passes.
float kilnPhase(vec2 p,float time,sampler3D noisevol){
    vec2 d=p-vec2(13.97,-.076);
    vec3 q=vec3(p.x*.95,p.y*1.37,.71);
    vec3 m=textureLod(noisevol,q/128.,.0).rgb-.5;
    float fork=textureLod(noisevol,(q*2.912+m*1.61)/128.,.0).r;
    float det=textureLod(noisevol,(q*10.92+m*5.114)/128.,.0).r;
    float high=textureLod(noisevol,(q*27.52+.49*fork)/128.,.0).r-.5;
    float stone=textureLod(noisevol,(q*41.4)/128.,.0).r-.5;
    float room=length(vec2(d.x*.212,d.y*.64-.17*sin(d.x*1.89)-.31*m.y));
    float path=.194*m.z+.239*(fork-.5)+.228*(det-.5)+.104*high+.11*stone;
    float gain=(time-64.31-room+path)*1.213;
    return max(gain, (time-66.13)*.812+path*.687);
}
