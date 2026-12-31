function sketch(canvas,kind,sequence){
 const c=canvas.getContext('2d'),W=480,H=270
 c.scale(canvas.width/W,canvas.height/H)
 let seed=197*sequence+413
 function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const rand=(a,b)=>a+(b-a)*rnd(),pick=a=>a[Math.floor(rnd()*a.length)],tau=2*Math.PI
 const ink='#0e1621',deep='#141e2b',blue='#617c8f',cold='#bbd6df',fire='#ea934a',gold='#fbcd88',paper='#fff1ce',sand=['#d6b084','#8f9aa0','#7f6756','#e8d3ab','#9e8065','#aaaeaa','#746463','#c98a59']
 function dot(x,y,r,k,o=1){c.globalAlpha=o;c.fillStyle=k;c.beginPath();c.arc(x,y,r,0,tau);c.fill();c.globalAlpha=1}
 function line(v,k,w=1,o=1,fill=''){c.beginPath();c.moveTo(...v[0]);for(let i=1;i<v.length;i++)c.lineTo(...v[i]);c.globalAlpha=o;if(fill){c.fillStyle=fill;c.closePath();c.fill()}if(w){c.strokeStyle=k;c.lineWidth=w;c.stroke()}c.globalAlpha=1}
 function path(d,k,w=1,o=1,fill=''){let p=new Path2D(d);c.globalAlpha=o;if(fill){c.fillStyle=fill;c.fill(p)}if(w){c.strokeStyle=k;c.lineWidth=w;c.stroke(p)}c.globalAlpha=1}
 function ring(x,y,r,ry,t,k,w=1,o=1,begin=0,end=tau){c.globalAlpha=o;c.strokeStyle=k;c.lineWidth=w;c.beginPath();c.ellipse(x,y,r,ry,t,begin,end);c.stroke();c.globalAlpha=1}
 function glow(x,y,r,a,b){let g=c.createRadialGradient(x,y,.2,x,y,r);g.addColorStop(0,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
 function grade(...cols){let g=c.createLinearGradient(0,0,0,H);cols.forEach((s,i)=>g.addColorStop(i/(cols.length-1),s));c.fillStyle=g;c.fillRect(0,0,W,H)}
 function stars(n){for(let i=0;i<n;i++)dot(rand(0,W),rand(0,H),.23+Math.pow(rnd(),6)*.88,pick([cold,paper,gold]),rand(.22,.96))}
 function rock(x,y,r,k,tilt=.1,lit=true){
  c.save();c.translate(x,y);c.rotate(tilt)
  let v=[[-.98,-.18],[-.56,-.78],[.26,-.9],[.83,-.52],[.94,-.08],[.58,.58],[-.02,.86],[-.7,.57]].map(([a,b])=>[r*a*rand(.89,1.08),r*b*rand(.91,1.09)])
  line(v,ink,r*.022,1,k)
  line([v[2],v[3],v[4],[.27*r,.09*r],[0,-.16*r]],ink,0,.12,paper)
  line([v[0],[-.19*r,.21*r],v[4],v[5],v[6],v[7]],ink,0,.39,ink)
  line([v[0],v[1],v[2],v[3]],lit?paper:blue,.046*r,.76)
  for(let i=0;i<r*.7;i++)dot(rand(-.62,.63)*r,rand(-.46,.44)*r,.023*r,pick([cold,gold,ink]),rand(.07,.41))
  c.restore()
 }
 function spark(x,y,ang,len,r,col,al){line([[x,y],[x+Math.cos(ang)*len,y+Math.sin(ang)*len]],col,r,al)}
 function fall(x0,x1,yt,yb,dx,n){for(let i=0;i<n;i++){let x=rand(x0,x1),y=rand(yt,yb);dot(x,y,rand(.4,1.7),pick([gold,sand[1],paper]),rnd());if(i%3==1)spark(x,y,1.571+dx,rand(3,17),.63,gold,.62)}}
 function mountain(x,y,x2,y2,r){
   if(r===0)return [[x,y]]
   let a=(x+x2)/2,b=(y+y2)/2+rand(-.24,.24)*(x2-x)
   return mountain(x,y,a,b,r-1).concat(mountain(a,b,x2,y2,r-1))
 }
 function hills(points,k,cap){
   let vs=[]
   for(let i=0;i<points.length-1;i++)vs.push(...mountain(...points[i],...points[i+1],4))
   line([[0,284],...vs,[480,284]],k,0,1,k)
   line(vs,cap,1.6,.74)
   vs.forEach(([a,b],i)=>{if(i%2===0)line([[a,b],[a+rand(7,36),b+rand(12,58)]],cap,rand(.5,2),rand(.07,.4))})
 }
 grade(ink,deep)
 if(kind==='sun'){
   stars(640);glow(216,128,205,'#f59028a8','#a2220000')
   dot(216,128,106,'#5f2e29')
   for(let i=0;i<6600;i++){
     let ang=rnd()*tau,f=rnd(),r=(96+rand(-7,8)+6*Math.sin(ang*11))*Math.sqrt(f)
     let x=216+r*Math.cos(ang),y=128+r*Math.sin(ang)
     spark(x,y,ang+1.7+rand(-.62,.6),rand(1,8),rand(.17,1.2),pick([paper,fire,gold,'#f4792a']),rand(.15,.89)*(.31+.78*f))
   }
   for(let i=0;i<1250;i++){
      let a=rand(-1.53,1.71),r=99+Math.pow(rnd(),3)*rand(14,157)
      spark(216+r*Math.cos(a),128+r*Math.sin(a),a+rand(-.56,.56),rand(1,23),rand(.32,1.35),pick([fire,gold,paper,cold]),rnd()*.87)
   }
   glow(292,109,92,'#fff9d4ef','#fd722800')
   path('M220 97 Q274 105 294 131 C328 154 315 185 375 196 M296 131 Q323 112 372 118',paper,3,.95)
 }else if(kind==='spray'){
   grade('#14181d','#a35b36','#362731');glow(251,117,187,'#fff0c1e8','#e7790f00')
   for(let i=0;i<5600;i++){
      let a=rnd()*tau, r=rand(8,330),x=234+r*Math.cos(a),y=128+r*Math.sin(a)*.78
      spark(x,y,a,rand(.5,22)*r/146,rand(.22,1.21),pick([paper,cold,fire,'#3e2a28',gold]),rand(.17,.97))
   }
   for(let i=0;i<1330;i++){
      let x=rand(-15,495),y=rand(-12,282)
      if(Math.hypot(x-243,y-124)<37)continue
      let r=.5+Math.pow(rnd(),6)*Math.hypot(x-243,y-124)*.081
      if(r>4)rock(x,y,r,pick([ink,'#975035',gold,'#70413a']),rnd()*4)
      else dot(x,y,r,pick([paper,gold,fire,ink,cold]),rand(.42,1))
   }
   rock(226,105,12,'#907564',-.72);rock(257,151,10,'#ae5334',.38)
 }else if(kind==='within'){
   grade('#354355','#bb8864','#3d3132');glow(321,143,151,'#ffefaf','#fbad4d00')
   let edge='M-10 -5 L186 -5 L251 46 L262 79 L300 133 L289 151 L267 214 L186 280 L-10 280 Z'
   path(edge,paper,2.2,1,'#554e47')
   c.save();c.clip(new Path2D(edge))
   for(let i=0;i<1250;i++){
      let x=rand(0,313),y=rand(0,270)
      spark(x,y,rand(-.94,-.2),rand(2,31),rand(.2,1.4),pick([ink,fire,blue,cold,paper]),rand(.02,.46))
   }
   for(let i=0;i<110;i++){
      let j=rand(0,29)
      path('M12 '+(234+j)+' Q76 '+(141+j)+' 135 '+(161+j)+' T285 '+(99+j),pick([gold,paper,cold,'#de7034']),rand(.2,1.6),.17)
   }
   for(let k=0;k<8;k++)for(let j=0;j<12;j++)dot(19+j*25+k%2*11,12+k*36+Math.sin(.32*j+k)*11,rand(2,6),pick([blue,gold,cold]),.51)
   c.restore();rock(458,49,117,'#a66140',.22)
 }else if(kind==='disc'){
   stars(890);glow(331,104,156,'#fd9b4c9f','#ed6e1900')
   for(let i=0;i<102;i++){
      let r=rand(14,342)
      ring(294,119,r,r*.206,-.253,pick([gold,paper,fire,cold]),rand(.38,1.3),rand(.12,.61),rand(.04,2),rand(2.9,6.2))
   }
   for(let i=0;i<1570;i++){
      let r=rand(16,324),a=rnd()*tau,x=r*Math.cos(a),y=r*.214*Math.sin(a)
      dot(294+x,118+y-.241*x+rand(-9,7),rand(.27,1.38),pick([paper,gold,blue,cold]),rnd())
   }
   glow(323,91,66,'#fff1ca','#ffb36600');dot(323,91,18,paper)
   for(let i=0;i<59;i++){let x=rand(-18,510);rock(x,182-.22*(x-208)+rand(-24,55),rand(1,9),pick([ink,'#524740',blue]),rand(-2,3))}
   rock(181,153,21,'#806452',.27)
 }else if(kind==='earth'){
   stars(330);glow(353,189,256,'#cc673794','#c0561600')
   let x=354,y=361,R=295
   dot(x,y,R,'#703225')
   for(let i=0;i<155;i++){
    let a=rand(3,5.88),r=rand(37,R)
    let pts=[]
    for(let j=0;j<13;j++){a+=rand(.009,.041);r+=rand(-7,7);pts.push([x+Math.cos(a)*r,y+Math.sin(a)*r])}
    line(pts,pick([ink,fire,'#f29238',gold]),rand(.25,2.25),rand(.2,.87))
   }
   ring(x,y,R,R,0,paper,2);ring(x,y,R+4,R+4,0,fire,2,.72)
   hills([[0,44],[66,90],[181,143],[225,216],[306,276],[480,362]],'#252530',fire)
   path('M0 104 L98 126 L157 166 L197 156 L227 211 L293 242',gold,2)
   rock(189,150,14,'#88624b',.48)
 }else if(kind==='ridge'){
   grade('#1a283a','#97aab2','#d5b391');glow(104,109,125,'#ffe2a9c9','#ffc47d00')
   hills([[0,126],[95,95],[142,113],[200,62],[253,99],[338,30],[392,88],[480,109]],'#506678',paper)
   hills([[0,128],[72,74],[191,162],[220,129],[268,151],[306,127],[391,98],[480,150]],'#314456',cold)
   for(let i=0;i<350;i++){let x=rand(-14,443),y=rand(150,203);spark(x,y,.025,rand(9,114),rand(.7,3.1),cold,rand(.06,.36))}
   hills([[0,196],[88,218],[198,175],[265,200],[359,161],[480,147]],'#182633',cold)
   path('M0 236 L96 240 L165 207 L204 213 L219 206 L269 218 L333 194 L410 211 L490 176',cold,9,.45)
   path('M0 236 L96 240 L165 207 L204 213 L219 206 L269 218 L333 194 L410 211 L490 176',paper,2.3)
 }else if(kind==='rift'){
   grade('#28384c','#ffd493','#83949e')
   line([[0,0],[216,0],[191,85],[225,132],[132,203],[81,270],[0,270]],gold,1.5,1,deep)
   line([[480,0],[246,0],[263,43],[354,99],[298,144],[390,197],[445,270],[480,270]],cold,1,1,'#263543')
   for(let i=0;i<380;i++)spark(rand(0,480),rand(-14,270),1.77,rand(6,47),rand(.2,.82),cold,rand(.1,.57))
   for(let j=0;j<55;j++){let x=rand(68,427),y=rand(83,289);if(Math.hypot(x-229,y-146)>53)rock(x,y,rand(1.2,17),pick([blue,deep,ink,'#926846']),rand(-1,1))}
   rock(230,149,28,'#73655c',-.31);rock(281,114,16,'#bc6c42',1.5)
 }else if(kind==='tide'){
   grade('#21374a','#6b979f','#ba996d')
   let v=[[0,163]]
   for(let j=1;j<=60;j++)v.push([j*8,158+Math.sin(j*.13)*26+Math.cos(j*.24)*10+rand(-5,5)])
   line([...v,[480,270],[0,270]],paper,0,1,'#4d4038')
   for(let i=0;i<310;i++){let x=rand(0,480),y=rand(160,281);if(y>155+Math.sin(x*.13/8)*26+Math.cos(x*.24/8)*10)rock(x,y,rand(2.7,12),pick(sand),rand(0,tau))}
   for(let i=0;i<20;i++)line(v.map(([x,y])=>[x,y-rand(0,29)]),paper,rand(.3,1.35),rand(.17,.43))
   for(let i=0;i<200;i++){let k=Math.floor(rnd()*60);ring(v[k][0],v[k][1]-rand(0,33),rand(1,5),rand(1,3),0,paper,.61,.55)}
   c.font='20px Songti SC, serif';c.fillStyle=paper;c.fillText('一粒沙的宇宙史',56,94)
   rock(267,188,18,ink,-.9);rock(319,180,20,deep,.8);rock(293,191,16,'#ae9983',.27)
 }else if(kind==='glass'){
   grade('#0c1520','#49332c','#382d28');glow(194,130,160,'#f5c27e60','#f1d18f00')
   for(let i=0;i<2;i++){
      c.save();c.translate(163,119);c.scale(i===0?1:-1,1)
      path('M-78 -118 C-77 -28 -8 -46 -5 0 C-5 32 -86 42 -86 121',cold,1.78,.8)
      path('M-72 -110 Q-67 -58 -31 -48 M-70 105 Q-58 63 -30 48',paper,3,.41)
      for(let j=0;j<13;j++)line([[-108+j,-130],[-108+j,109]],j>7?fire:gold,1.6,.22+Math.sin(j*.27)*.51)
      c.restore()
   }
   for(let i=0;i<1500;i++){let y=rand(-102,5),dx=Math.min(60,3+Math.abs(y)**1.39*.132);dot(163+rand(-dx,dx),119+y,.75,pick(sand),.72)}
   fall(159,167,119,242,0,360);path('M0 111 L480 239',paper,3,.97);path('M0 120 L480 248',blue,7,.7)
   rock(278,168,18,'#aea08b',.98)
 }else if(kind==='moon'){
   grade('#0d1421','#263343');let x=251,y=133
   for(let r=207;r>122;r-=4)ring(x,y,r,r,0,pick([blue,fire,ink,gold,'#6f4730']),rand(.6,2.9),rand(.25,.94))
   dot(x,y,122,'#121b2c');dot(x,y,106,'#b4c0c1')
   c.save();c.beginPath();c.arc(x,y,106,0,tau);c.clip()
   for(let i=0;i<340;i++){
      let a=x+rand(-108,105),b=y+rand(-106,107),r=.55+Math.pow(rnd(),4)*12
      dot(a,b,r,blue,rand(.09,.55));ring(a,b,r,r,0,paper,.63,.42,3.41,6.7)
   }
   ring(x,y,105,105,0,paper,1.8,.93)
   dot(x-84,y+40,99,deep,.963);c.restore();rock(285,134,18,'#51473f',1.07)
 }else if(kind==='furnace'){
   grade('#100f16','#5a2b21','#ef923f')
   for(let i=0;i<42;i++){let r=rand(96,237);ring(265,125,r,r*.85,.16,pick([ink,ink,gold,fire]),rand(.4,3),rand(.14,.71))}
   glow(238,239,152,'#ffedc6','#ff790000')
   for(let i=0;i<500;i++){let x=rand(0,480),y=rand(188,280);spark(x,y,rand(-.2,.38),rand(1,44),rand(.4,2.7),pick([gold,fire,paper,'#e14d24']),rand(.39,1))}
   for(let i=0;i<175;i++){let x=rand(0,480),y=rand(0,192);spark(x,y,-1.5+rand(-.67,.4),rand(2,17),rand(.25,1.4),gold,rnd())}
   for(let i=0;i<66;i++){let x=rand(-22,560),y=rand(-15,172);if(Math.abs(x-247)>57)rock(x,y,rand(.72,15),pick(sand),rnd()*4)}
   rock(236,153,21,'#684132',.46)
 }else if(kind==='silver'){
   grade('#3a2627','#aa5537','#23384b')
   for(let i=0;i<320;i++)spark(rand(0,478),rand(0,158),-.74,rand(3,18),rand(.23,1),pick([fire,paper,ink]),rnd()*.52)
   for(let i=0;i<185;i++){
      let off=rand(-25,179),col=off<0?pick([fire,gold,paper]):pick([blue,cold,ink,deep,gold,paper])
      path('M-4 '+(125+off)+' C123 '+(16+off)+' 165 '+(221+off)+' 273 '+(143+off)+' S365 '+(217+off)+' 507 '+(86+off),col,rand(.22,2.69),rand(.28,.88))
   }
   path('M-4 116 C123 7 165 212 273 134 S365 208 507 77',paper,3)
 }
 const texture=c.getImageData(0,0,canvas.width,canvas.height)
 const p=texture.data
 for(let i=0;i<p.length;i+=4){let n=6.5*(rnd()+rnd()-1);p[i]+=n;p[i+1]+=n;p[i+2]+=n}
 c.putImageData(texture,0,0)
}

