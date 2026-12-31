# 一粒沙的宇宙史 · 从星爆到炉火

[74 秒版](../../output/一粒沙的宇宙史-前74秒-v9.mp4)　[48 秒到片名](../../output/一粒沙的宇宙史-星尘与潮汐48秒-v8.mp4)　[单看开场](../../output/一粒沙的宇宙史-开篇18秒-v7.mp4)

本轮做到分镜第二稿的前三章。横屏 1920 × 1080，30 帧每秒，片长 74 秒。原创配乐《远岸》，使用第一人称中文字幕，无人声和人物。旧版本各自保留，前两版短片在结束处有独立的音乐收束。

## 这次怎样拍

| 时间 | 视觉承接 |
| --- | --- |
| 00:00–00:08 | 迎着喷发推进。亮点远近错开，中央由细碎的亮尘、暗色碎片依次盖住。离开最密的一层时，从后面透进来的太阳才照亮沙粒。 |
| 00:08–00:18 | 贴近一般大小的沙粒，用贝壳边沿和水滴给出比例。水滴坠下，沙子被浸湿，暗处仍留着小片反光。 |
| 00:18–00:30 | 先有细沙跳动，后有较大的沙粒腾空。夕阳穿过风中沙砾，光源的位置接到环绕年轻太阳的尘盘。视线跟随一颗炽热的行星。 |
| 00:30–00:48 | 摄影机沿白热裂隙往上爬，再沿山脊翻过去。用山坡的明暗和白雾接浪花，潮线让出片名。 |
| 00:48–01:04 | 飞过沙面才发现眼前是沙漏里的沙堆。黄铜支架从侧边出现。沙漏和望远镜同框，向右靠近目镜时，月面逐渐变清楚。 |
| 01:04–01:14 | 月球边缘与镜筒同心。镜筒内壁被炉火照亮，最后一圈让出炉窗，石英料落入熔池。最后的银色反光将接入下一章。 |

## 看片记录

[前后两版同一时刻，左边为第六版，右边为本版](checks/density-before-after.jpg)。八行从上至下为 3.86、4.31、4.77、5.15、5.47、5.79、6.14、6.72 秒。原始时间换算为最接近的帧。

开篇的喷发层分成十组，共 744600 个颗粒，以不同的距离和时刻穿过镜头。把这一层单独放在透明背景上测量，第 5 秒中央 640 × 360 像素区域的平均不透明度约为 96.8%。这是画面遮挡程度，不能当作天文测量。[测量记录](../V7/checks/density.tsv)

[修改记录](reviews/findings.md)　[开场画面](checks/P1.jpg)　[地球与海岸](checks/P2.jpg)　[沙漏到炉火](checks/P3.jpg)　[接缝前后帧](checks/P4.jpg)　[七句字幕](checks/P5.jpg)

已在 AVPlayer 静音一倍速从头播到 74 秒，完成跳转、回放和开头复播。对照了播放取样、转场两侧及成片首尾，另将导出的音轨分段听完。3–7 秒密集的喷发物迎面遮住视野，夕阳从飞沙后面出来。起风后太阳与尘盘对位，熔岩接山脊，雪雾接海，退潮后片名保持可读。沙漏黄铜支架不再挡住落沙，镜筒与月面同心，结尾火星有不同方向。第一次导出的后五句字幕未显示。第 22 个工程版本重做字幕层后，已逐句核对七句字幕。视频共 2220 帧，未发现接缝处异常跳帧。水滴落点、起风、铜管与炉火的声音衔接正常。13 段音轨与原始混音比对，相关峰偏移均为 0 样本。整体响度 -14.0 LUFS，真峰值 -2.0 dB。

[文件检查](checks/technical.json)　[字幕出现时刻](checks/compare.txt)　[音画同步检查](checks/sync.txt)　[播放与跳转](checks/player.log)

## 创作取舍与范围

开场以恒星物质的来源作联想，压缩了从恒星演化到砂砾形成的时间。真实观测记录了远处爆发的亮度变化和遗迹随时间的膨胀。近距离穿越、沙砾落地、峰顶通向大海、月球通往熔炉都是为连续感设计的转场。沙漏、镜片和硅材料代表沙与石英的不同去向。熔池的银色是下一段的视觉提示，工业步骤在片中被简化。后续提纯、拉晶、晶圆、芯片及星体模拟的段落保留在[三分钟分镜](../../output/一粒沙的宇宙史-连续运镜第二稿.md)。

## 制作文件

本地剪辑工程第 22 个版本，视频、音乐、环境声和三组字幕分轨。编辑页使用的时间线副本在 edit 目录。片名与退潮的遮挡由沙面一起渲染，改片名需要重绘。素材来自本目录、../V8、../V7 和 ../cache。rebuild.sh 可重建第三段、整段无字幕画面及音轨。render 目录保存无字幕画面、配乐、环境声和混音。checks 目录保存校验和放映记录。

## 素材与参考


- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。
- 喷发物细节使用[韦布太空望远镜仙后座 A 遗迹照片](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 环境光取自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)，CC0。
- 管弦单音采样为 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕采用 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)。字体许可在 `../cache/OFL.txt`。参考短片的画面和音乐均未混入。



- 海岸材质还使用 Poly Haven 的 [Coast Sand 01](https://polyhaven.com/a/coast_sand_01)、[Sand 02](https://polyhaven.com/a/sand_02)，CC0。
- 高程数据取自 [Mapzen Terrain Tiles](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。全球高程数据由美国地质调查局提供。Global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. Global ETOPO1 terrain data U.S. National Oceanic and Atmospheric Administration. 使用[公开的 Terrarium 格式](https://github.com/tilezen/joerd/blob/master/docs/formats.md)。艺术加工包括重采样、表面细节、光照、积雪和热流，画面不作地理测绘使用。
- 月球的地形与颜色来自 [NASA Scientific Visualization Studio 的 CGI Moon Kit](https://svs.gsfc.nasa.gov/4720/)。NASA’s Scientific Visualization Studio, Ernie Wright, LRO, LROC and LOLA. 根据月面坐标、地形坡度和光线方向重新渲染相位及明暗。
- 喷发参考包括 [SN 2016gkg 的实拍图组](https://www.fcaglp.unlp.edu.ar/uploads/docs/imagensupernovabuso.pdf)、[哈勃观测到的超新星逐渐变暗](https://science.nasa.gov/asset/hubble/time-lapse-of-fading-supernova-in-ngc-2525/)、[钱德拉的仙后座 A 遗迹延时](https://chandra.harvard.edu/photo/2024/timelapse/animations.html)及[马克斯·普朗克天体物理研究所的三维模拟](https://wwwmpa.mpa-garching.mpg.de/ccsnarchive/movies/)。从星面到沙滩的镜头是原创演绎，这些参考影像和声音没有剪进影片。

