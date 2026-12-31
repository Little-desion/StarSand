from pathlib import Path
from html import escape
import cv2,base64,json
out=Path('../../output')
beats=json.loads(Path('beats.json').read_text())
name='一粒沙的宇宙史-前74秒运镜手稿'
def embed(f,fmt='image/jpeg'):
 return 'data:'+fmt+';base64,'+base64.b64encode(Path(f).read_bytes()).decode('ascii')
def snap(i):
 return embed('checks/snap%d.jpg'%i)
mask=cv2.imread('checks/mask.png',0)
assert mask.shape==(720,1280)
v=max(cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],key=cv2.contourArea)
poly=cv2.approxPolyDP(v,.65,True).reshape(-1,2).tolist()
def timecode(s):
 s=float(s)
 return f'{int(s)//60:02}:{int(s)%60:02}'+(f'{s:.1f}'[-2:] if s-int(s) else '')
body=[]
doc=['# 一粒沙的宇宙史','前 74 秒连续运镜手稿　｜　16∶9　·　30 帧／秒　·　无人出镜','**一次弹跳里，装下它做过山的那段日子。**','[先看无标记试镜](一粒沙的宇宙史-跟拍试镜.mp4)　·　[定格点选与构图稿]('+name+'.html)','## 观众怎么认出它','第一眼可以只看见密密麻麻的一片。在那一片里先跟住一股斜流，再看见两粒沙一起弹起。侧光落在一整排沙上，只有摄影机跟其中一粒同速。别的沙粒越过它，落到它身后，它自己也在画里左右挪动。','它没有金点、描边或单独补光。灰白、略扁，大小在邻沙的正常范围内。停住时，靠旁边的深色沙和刚刚滚过的那一小段路认它。单看最后一帧，最好没人能猜中主角。','## 一次弹跳，两个时刻','试镜共 8.5 秒。前 3.5 秒安排在全片第 7.5 至 11 秒，后 5 秒安排在第 43 至 48 秒。第 104 和第 105 帧之间容纳 32 秒往事，帧号从零起算。继续转动的两粒沙，是观众确认回到同一瞬间的依据。','## 连续动作']
for i,(a,b,title,desc,keep,camera,art) in enumerate(beats,1):
 if i>1:assert float(a)==float(beats[i-2][1])
 tc=timecode(a)+' — '+timecode(b)
 pic=art in ('pair','landing')
 illustration='<img alt="'+escape(title)+'" src="'+snap(2 if art=='pair' else 4)+'">' if pic else '<canvas width="960" height="540" data-scene="'+art+'" role="img" aria-label="'+escape(title)+'的构图示意"></canvas>'
 body.append(f'<article class="beat" id="b{i}"><figure>{illustration}<figcaption><span>{camera}</span><span>{"试镜画面" if pic else "构图稿"}</span></figcaption></figure><div><div class="shot"><i>{i:02}</i>{tc}</div><h3>{title}</h3><p>{desc}</p><p class="keep">{keep}</p></div></article>')
 doc.extend([f'### {i:02}　{tc}　{title}',f'*{camera}*',desc,keep])
doc+=['## 拍摄与复核','星爆里跟的是未来构成它的物质，沙中往事跟的是硅。星尘到海岸、岩体到沙粒以及入炉后的变化都是时间和尺度的压缩。沙漏、望远镜在另一层空间经过，主角从始至终没有装进沙漏或熔成镜片。','两次变换材料状态，都让观众先看到接触，再看外壳消失。大景从它身后展开，避免切出独立全景。需要藏接缝时，就等它的侧面占满画幅，或保留它的前景单独更换背景。','去掉轨迹和声音后，先看能不能跟到落点。再查第 11 秒和第 43 秒的两粒沙是否连成一次跳跃。最后查月面进入到炉口的这段，即使只看前景还能否看出它一直在下落。','试镜只测试沙滩这一次弹跳。现有 74 秒成片和配乐保持原样。']
(out/(name+'.md')).write_text('\n\n'.join(doc)+'\n')
js=(Path('player.js').read_text()+'\n'+Path('cue.js').read_text()).replace('__TRACK__',Path('render/track.json').read_text()).replace('__MASK__',json.dumps(poly))
s=Path('book.html').read_text()
for k,r in {'PLAYER':js,'DRAW':Path('draw.js').read_text(),'PAGES':'\n'.join(body),'OUT':snap(2),'IN':snap(3),'START':snap(1),'END':embed('checks/end.jpg'),'MOVIE':embed('render/guide.mp4','video/mp4')}.items():
 s=s.replace('__'+k+'__',r)
(out/(name+'.html')).write_text(s)
print(len(s),len(body),'panels')

