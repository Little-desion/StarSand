const places=[
 [295,131,19,'M176 83 Q249 92 280 118','分叉向下折的地方'],
 [226,105,18,'M296 123 Q270 102 245 104','斜流里先翻出暗面的一粒'],
 [233,120,17,'','弹起后靠左下的一粒'],
 [275,137,20,'M407 135 Q360 113 299 133','灰白沙转过来的那一面'],
 [181,153,26,'M40 207 Q98 174 151 159','跟镜头同速的尘屑'],
 [189,150,21,'M129 96 Q178 101 182 127','尘屑碰上岩面的位置'],
 [219,206,20,'M80 229 Q130 205 194 210','近处石英脉的弯口'],
 [230,149,36,'M217 13 Q207 82 226 109','两边剥落后留下的那块'],
 [261,155,20,'','从深色邻沙前面滚过的一粒'],
 [293,191,22,'M237 138 Q253 158 269 180','水膜牵动沙粒之前的沙窝'],
 [278,168,23,'M52 111 L251 161','玻璃斜面上横着滚的一粒'],
 [285,134,24,'M215 49 Q271 53 281 105','月亮上升时下坠的那一粒'],
 [236,153,27,'M282 23 Q255 59 239 121','石英料追上之前的前景'],
 [273,134,22,'M83 115 C153 133 180 184 248 146','熔流拐弯的地方']
]
function actualCurve(start,end,r){
 const a=coords[end],v=[]
 for(let j=start;j<end;j+=2){
  const x=coords[j][0]*480,y=coords[j][1]*270
  if(Math.hypot(x-480*a[0],y-270*a[1])>r+2)v.push(x.toFixed(1)+' '+y.toFixed(1))
 }
 return 'M'+v.join(' L')
}
places[2][3]=actualCurve(28,104,17)
places[8][3]=actualCurve(123,185,20)
document.querySelectorAll('.beat figure').forEach((figure,i)=>{
 const [x,y,r,d,info]=places[i]
 let box=document.createElement('div')
 box.className='plate'
 figure.prepend(box)
 box.append(figure.children[1])
 box.insertAdjacentHTML('beforeend','<svg aria-hidden="true" viewBox="0 0 480 270" class="pin"><g stroke="#baf1ff" stroke-width="1.7" fill="none"><circle cx="'+x+'" cy="'+y+'" r="'+r+'"/><path stroke-dasharray="4 4" stroke-linecap="round" d="'+d+'"/></g></svg><span class="orient">'+info+'</span>')
})
let locate=el('locate')
locate.addEventListener('click',()=>{
 const on=el('pages').classList.toggle('hint')
 locate.setAttribute('aria-pressed',String(on))
 locate.textContent=on?'隐藏视线提示':'显示视线提示'
})

