'use strict';
const el=id=>document.getElementById(id);
const film=el('video'), overlay=el('marks'), ctx=overlay.getContext('2d'), stage=el('screen'), scrub=el('scrub'), playBtn=el('play'), guide=el('guide'), note=el('note'), cover=el('cover'), speed=el('rate');
const coords=__TRACK__, silhouette=__MASK__;
let show=false, slow=false, frame=0, done=false, guess=null, isSeeking=false;
function say(m){note.innerHTML=m}
function label(){playBtn.textContent=done?'重播':film.paused?'播放':'暂停';guide.textContent=show?'隐藏轨迹':'核对轨迹';guide.setAttribute('aria-pressed',String(show));speed.setAttribute('aria-pressed',String(slow))}
function render(i){
  if(!Number.isFinite(i))i=0;
  frame=Math.max(0,Math.min(254,i));
  if(!isSeeking)scrub.value=frame;
  el('time').textContent=(done?'8.50':(frame/30).toFixed(2))+' / 8.50';
  ctx.clearRect(0,0,1280,720);
  if(show){
    const [u,v,r]=coords[frame],x=u*1280,y=v*720,rad=r*720*1.33+3;
    if(!done)for(let j=Math.max(0,frame-20);j<frame;j++){
      const a=coords[j],b=coords[j+1];
      const px=a[0]*1280,py=a[1]*720;
      if(Math.hypot(px-x,py-y)<rad*.98)continue;
      ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(b[0]*1280,b[1]*720);ctx.strokeStyle='rgba(191,249,255,'+(.94-(frame-j)*.045)+')';ctx.lineWidth=2.8;ctx.stroke()
    }
    ctx.beginPath();ctx.arc(x,y,rad,0,Math.PI*2);
    ctx.lineWidth=5;ctx.strokeStyle='rgba(12,31,34,.66)';ctx.stroke();
    ctx.lineWidth=2.8;ctx.strokeStyle='#bcf4ff';ctx.stroke();
    if(guess){
      let [x1,y1,hit]=guess;
      if(!hit&&Math.hypot(x1-x,y1-y)>rad+8){
        const a=Math.atan2(y1-y,x1-x);
        ctx.beginPath();ctx.moveTo(x+rad*Math.cos(a),y+rad*Math.sin(a));ctx.lineTo(x1,y1);ctx.setLineDash([4,7]);ctx.lineWidth=2;ctx.strokeStyle='#ffe1b2';ctx.stroke();ctx.setLineDash([])
      }
      ctx.beginPath();ctx.arc(x1,y1,7,0,6.284);ctx.fillStyle='#ffe0a6';ctx.fill();ctx.lineWidth=2;ctx.strokeStyle='#2d201e';ctx.stroke()
    }
  }
}
function recordClick(x,y){
  const pt=new Path2D();silhouette.forEach(([u,v],j)=>j===0?pt.moveTo(u,v):pt.lineTo(u,v));pt.closePath();
  const hit=ctx.isPointInPath(pt,x,y);
  ctx.lineWidth=11;
  const near=!hit&&ctx.isPointInStroke(pt,x,y);
  show=true;guess=[x,y,hit];label();render(254);
  say((hit?'<strong>跟到了，就是这一粒。</strong>':near?'<strong>点在轮廓边上了。</strong>':'<strong>差开了。浅色小点是你选的位置，蓝圈里是摄影机跟的那粒。</strong>')+' 点「重播」核对刚才的路线。')
}
function start(){
  cover.classList.add('off');
  film.playbackRate=slow?.5:1;
  film.play().catch(e=>{if(e.name!=='AbortError')say('这里无法直接播放。可以用浏览器打开这份手稿，或单独看同目录下的跟拍试镜。')})
}
function restart(trace){
  film.pause();show=trace;done=false;guess=null;
  stage.classList.remove('pick');film.currentTime=0;render(0);label();
  say(show?'浅蓝圈跟着同一粒沙。可以暂停或拖动进度条逐帧看。':'无标记回放。看到最后，点一下你认为它停下的位置。');
  start()
}
function toggle(){
  if(done){restart(show);return}
  if(film.paused){start()}else film.pause()
}
function stopped(){
  done=true;stage.classList.add('pick');cover.classList.add('off');render(254);label();
  say(show?'<strong>蓝圈里就是它。</strong> 它在空中偏左下，落下来后贴着深色的邻沙停住。':'<strong>你跟的那一粒停在哪儿了？</strong> 点画面里的一粒沙，或点「核对轨迹」回看。')
}
function sync(t){render(Math.min(254,Math.floor(t*30+.001)))}
function sample(_,m){if(!done&&!isSeeking&&!film.paused)sync(m.mediaTime);film.requestVideoFrameCallback(sample)}
if(film.requestVideoFrameCallback)film.requestVideoFrameCallback(sample);
else{let draw=()=>{if(!film.paused&&!done&&!isSeeking)sync(film.currentTime);requestAnimationFrame(draw)};draw()}
film.addEventListener('pause',label);
film.addEventListener('play',()=>{cover.classList.add('off');label()});
film.addEventListener('ended',stopped);
film.addEventListener('seeked',()=>{if(!isSeeking&&!done)sync(film.currentTime)});
film.addEventListener('error',()=>say('这里无法加载试镜。可以用浏览器打开手稿，或单独看跟拍试镜。'));
stage.addEventListener('click',e=>{
  if(!done){toggle();return}
  const b=stage.getBoundingClientRect();recordClick((e.clientX-b.left)*1280/b.width,(e.clientY-b.top)*720/b.height)
});
stage.addEventListener('keydown',e=>{if(e.code==='Space'||e.code==='Enter'){e.preventDefault();toggle()}});
playBtn.addEventListener('click',toggle);
guide.addEventListener('click',()=>{
  if(!show&&(done||frame===0)){restart(true);return}
  show=!show;guess=null;label();render(frame);say(show?'浅蓝圈只在核对时出现。':'已经隐藏轨迹。')
});
el('again').addEventListener('click',()=>{slow=false;restart(false)});
speed.addEventListener('click',()=>{slow=!slow;film.playbackRate=slow?.5:1;label()});
scrub.addEventListener('input',()=>{
  isSeeking=true;film.pause();done=false;guess=null;stage.classList.remove('pick');cover.classList.add('off');
  let n=Number(scrub.value);film.currentTime=(n+.1)/30;render(n);label();
  say(show?'核对回放。蓝圈按当前帧的位置显示。':'拖到结尾就能点选沙粒。');
});
scrub.addEventListener('change',()=>{isSeeking=false;if(+scrub.value===254)stopped()});
label();render(0);
document.querySelectorAll('canvas[data-scene]').forEach((n,i)=>sketch(n,n.dataset.scene,i+1));
