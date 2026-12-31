# 一粒沙的宇宙史 · 第六版

[播放开篇 18 秒](../../output/一粒沙的宇宙史-开篇18秒-v6.mp4)　·　[第五版](../../output/一粒沙的宇宙史-开篇18秒-v5.mp4)　·　[审片记录](reviews/findings.md)　·　[交付检查](VERIFY.md)

这次从星体还完整时就朝它飞。右上方的光先撕开星面，灼热的气体从眼前越过。镜头扎进光最密的地方，近处碎屑一闪而过，远处仍然能看见星光。颗粒在逆光中逐渐显露出背面的阴影。海岸从缝隙中露出来，它们已经是被风扬起的海沙。落沙后沿沙脊前进，焦点从一片普通的沙粒移向壳缘，跟随一滴水重新落回沙面。

两段空间的结合使用电影化的时间压缩。星体、喷发物、海岸和水珠均为三维合成。亮度、相对尺度和时间间隔服务于镜头的连续感。

## 制作记录

- `shot/death.frag` 用相机距球心的距离投影恒星。将视线与扩张的喷发层求交，沿视线累积透光与发光量。相机越过近侧边界后，画面只保留仍在镜头前的部分。
- `shot/embers.py` 和 `shot/embers.vert` 将喷发的光点分成许多不同深度的粒子群。它们掠过镜头的时间各不相同。方向和远近决定它们在画面中的运动速度。
- `shot/flight.glsl` 和 `shot/bed.vert` 把沙床表层 2,689 粒砂砾提前放入喷发物中。前景沿连续轨迹运动，背景在逆光尘雾后过渡。没有为某粒沙单独打光或放大。
- `shot/lens.py` 记录贴近沙床、焦点转移和靠近贝壳的运动。13.91 秒起回到旧版的壳缘水滴路径。第 423 帧起复用第五版底片，14.1 秒开始保留原慢动作。
- `mix.py` 沿用原创配乐《远岸》，调整向前穿行时的风声和颗粒接触声。从新的镜头位置估算同一批落点的左右声道分布。字幕继续沿用上一版的两句话。
- `edit` 备份工程中的主时间线与字幕。素材编号在原编辑工程内解析。无字幕底片在 `render/Flight18.mp4`，配乐和音效在 `render/Score.wav` 与 `render/Foley.wav`。

## 在本机重建

在本目录运行 `zsh rebuild.sh` 可重新渲染底片、混音和无字幕检查片。依赖的资源包括上级目录的 Python 环境、第三版配乐分轨、第五版壳缘水滴镜头、OpenGL 4.1、macOS 播放器和 FFmpeg。运行 `python checks/path.py` 检查相机前进速度，运行 `python checks/advance.py render/Flight18.mp4` 查看画面位移。编辑器中的成片还包含独立字幕轨。

## 素材署名

- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。
- 喷发物细节使用[韦布太空望远镜仙后座 A 遗迹照片](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 环境光取自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)，CC0。
- 管弦单音采样为 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕采用 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)。字体许可在 `../cache/OFL.txt`。参考短片的画面和音乐均未混入。


