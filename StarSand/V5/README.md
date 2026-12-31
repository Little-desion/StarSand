# 一粒沙的宇宙史 · 第五版

[开篇 18 秒](../../output/一粒沙的宇宙史-开篇18秒-v5.mp4)　·　[第四版](../../output/一粒沙的宇宙史-开篇18秒-v4.mp4)　·　[审片记录](reviews/findings.md)　·　[交付核对](VERIFY.md)

第四版的星光先落到海面，涟漪盖过了喷发物。这版让观众跟着喷发物一直飞到沙脊。第 3 秒星面破开。最先到来的一层细粒带着光迹掠过。约第 5 秒，逆光里的碎屑显出矿物轮廓。约第 6 至 8 秒，颗粒先后落到沙面，弹跳并溅起更细的沙。此时镜头抬起，远处有海浪和贝壳。12.1 秒起复用第四版的壳缘滴水镜头。

这段用连续动作把相隔漫长年代的两处景象接在一起。星体演化、颗粒的尺度与落地速度均为艺术处理。

## 重新制作

在本文件所在目录运行 `zsh rebuild.sh`。本机已有的 Python 环境、OpenGL 4.1、FFmpeg 和 macOS 播放器用于渲染与检查。复用的素材和分轨请保留在原处。

- `shot/death.frag` 渲染星面与爆发气体。`shot/embers.py` 与 `embers.vert` 处理喷发纤维和独立光迹。
- 从 `assets/strand.npy` 的顶层抽取 2,689 颗沙砾。它们离开静态沙床，由 `shot/flight.glsl` 和 `bed.vert` 单独计算位置与旋转，落定后回到原来的沙床坐标。接近镜头的颗粒单独虚化。主光源在背景中对齐。远处星云和海景在尘雾后完成过渡。
- `shot/lens.py` 控制由星尘至沙脊的镜头，11.6 秒后回到上一版的路径。`shot/fourth.py` 保存原始路径。三段底片界线分别为第 154 和第 363 帧。最后一段来自 `../V4/render/Undertow.mp4`，按关键帧提取。
- `mix.py` 沿用 `../V3/render` 中的原创配乐《远岸》和效果分轨。为转场制作了左右穿行的风声，并按照投影和落点分配干沙的接触声。原版的涟漪音已去掉。靠近贝壳时仍有浪声，16 秒附近保留一滴水的声音。
- `render/Flight18.mp4` 是无字画面，`render/Score.wav` 和 `render/Foley.wav` 为独立分轨。字幕与轨道设置备份在 `edit`，其中素材路径由原工程管理。

## 素材署名

- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。
- 喷发物细节使用[韦布太空望远镜仙后座 A 遗迹照片](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 环境光取自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)，CC0。
- 管弦单音采样为 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕采用 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)。字体许可在 `../cache/OFL.txt`。参考短片的画面和音乐均未混入。

