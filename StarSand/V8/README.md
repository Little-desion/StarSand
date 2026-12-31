# 一粒沙的宇宙史 · 星尘与潮汐

[48 秒成片](../../output/一粒沙的宇宙史-星尘与潮汐48秒-v8.mp4)　[截帧表](checks/delivered.jpg)　[字卡与片名](checks/dialogue.jpg)　[第七版开场](../V7/README.md)

完整播放 48 秒交付文件到片尾。多次定位和回播，查看 96 个一倍速播放采样点，并分 8 窗口连听 48 秒带画面的音轨。前段星面膨胀，喷发物遮住画面中央，气流推成海沙。18–25 秒细沙先跳再飞，夕阳穿过密沙与尘盘中心对齐。随后掠过赤热地球，顺裂隙至雪山，38 秒翻越峰顶。40–42 秒白雾是全片最软的过渡。片名跟着水线显露，45.7 秒读全。乐句分别在星爆、尘盘、越峰和片名处抬起，水滴处变轻，四句字幕内容清晰。导出 1440 帧，环境声和音乐完整，8 个区段音轨峰值偏移均为 0 样本。-14.0 LUFS，真峰值 -1.8 dB。

## 看片后的修改

- 开篇保留第七版的喷发层、落沙和贝壳水滴。风从左侧推起沙砾。最初贴近镜头的几粒几乎挡住了太阳，后来收窄了起沙区域，缩小极近景的遮挡。[第一次](checks/LRoll.jpg)和[调整后](checks/MRoll.jpg)。
- 穿过原行星盘后，保留熔融地球的弧线直到山脊冲出大气层。原来画面出现第二条地平线，雪峰近处像台阶。重新计算地表高度、火光衰减和积雪，修改日光及天空的拉丝。[前](checks/PRoll.jpg)和[后](checks/RRoll.jpg)。
- 翻山后顺着山脊方向进入风雪，白色雪线交给白色浪花。为了让飞行方向连续，这里用风雪代替了原稿里几次急促的落石撞击。片名放在沙面坐标里，让海水盖住笔画，退潮时才露出来。曾经有几帧能透过海水读到字，已经修正。
- 《远岸》沿用前段的演奏音色及速度，扩写越峰和退潮乐句，保留四句第一人称字幕，无人声。

## 工程

原生工程第 19 个版本。时间线上画面、配乐、声音和字幕分轨。四句字幕留在同一条字幕轨。片名随水线与沙面运动，修改片名需重绘沙面。重建基础画面和音轨可运行同目录的 rebuild.sh，复用 ../V7/render/Surge18.mp4 和 ../cache。工程中可编辑的时间线文件快照在 edit。检查记录在 checks 中。

## 署名


- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。
- 喷发物细节使用[韦布太空望远镜仙后座 A 遗迹照片](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 环境光取自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)，CC0。
- 管弦单音采样为 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕采用 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)。字体许可在 `../cache/OFL.txt`。参考短片的画面和音乐均未混入。



- 海岸材质还使用 Poly Haven 的 [Coast Sand 01](https://polyhaven.com/a/coast_sand_01)、[Sand 02](https://polyhaven.com/a/sand_02)，CC0。
- 高程数据取自 [Mapzen Terrain Tiles](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。全球高程数据由美国地质调查局提供。Global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. Global ETOPO1 terrain data U.S. National Oceanic and Atmospheric Administration. 使用[公开的 Terrarium 格式](https://github.com/tilezen/joerd/blob/master/docs/formats.md)。艺术加工包括重采样、表面细节、光照、积雪和热流，画面不作地理测绘使用。
