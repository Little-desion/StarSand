# 一粒沙的宇宙史 · 火落在一粒沙上

[播放第三稿，30 秒，含声和字幕](../../output/一粒沙的宇宙史-开篇30秒-v3.mp4)　·　[对照第二稿，18 秒](../../output/一粒沙的宇宙史-开篇18秒-v2.mp4)　·　[成片查验](VERIFY.md)

## 镜头

| 时间 | 画面与声音 |
| --- | --- |
| 0–5.3 秒 | 恒星缓慢退远。星面局部增亮，约第 3 秒白光吞没轮廓，蓝白与橙红的喷发物向不同方向展开。 |
| 5.3–10.8 秒 | 保留中央亮点，让海平线从星云间浮现。低频渐退，潮声接近。 |
| 10.8–18 秒 | 贴着沙纹掠过一枚贝壳，再缓下来看沙。焦平面上同时出现许多大小相近的石英与矿物颗粒。 |
| 18–22.9 秒 | 颗粒成群扬起，管弦乐收轻，留下沙粒摩擦声。镜头随之抬起，海上太阳和年轻太阳的位置重合。 |
| 22.9–30 秒 | 掠过原行星盘，沿暗色岩块之间的空隙靠近年轻地球。熔岩纹路铺满下半幅，留下可衔接下个镜头的弧形地平线。 |

开场借海边的一瞬回望物质的来路。星体演化、盘与行星的相对尺度、压缩的时间和沙砾离地均采用艺术表达。影片全程为 CG 合成，用连续运动和光位衔接各个场景。暂时省去晶格镜头，保留沙面的停留时间。字幕用沙粒的第一人称，无配音。

## 重做和接续

在本机的 `StarSand/V3` 目录运行。环境需支持 OpenGL 4.1，使用 Python、ModernGL、GLSL 和 FFmpeg。依赖版本见 `requirements.txt`。

```sh
source ../.venv/bin/activate
python cine.py -W 1920 --aa 4 -o render/Rebuild.mp4
python music.py
```

- `cine.py` 负责 900 帧的时间线和多次曝光采样。画面在 `shot/` 与 `src/` 中生成。`shot/plasma.frag` 生成 320³ 体纹理，修改后需移走旧的 `assets/ejecta.bin` 才会重新计算。`shot/death.frag` 绘制爆发，`shot/handoff.frag` 连接海边。
- `shot/shore.py` 控制镜头，`shot/shoreline.py` 和 `shot/detail.frag` 控制沙砾。每粒都从统一的形状、大小和材料分布中取样。`shot/orbit.py` 控制后段运动，`shot/magma.frag` 绘制行星。
- 当前分段渲染的首尾帧号为 [0,360)、[360,570)、[570,720)、[720,900)。通过 `--first` 和 `--last` 指定，文件顺序见 `render/camera.txt`。`render/Stardust30.mp4` 是未加字幕和声音的画面底片。
- 原创配乐《远岸》，120 BPM，4/4 拍，15 小节。`music.py` 读取 `../cache/instruments`，渲染 48 kHz、24 位立体声 `render/Score.wav`、`Foley.wav` 和两者相加的 `Soundtrack.wav`。
- OpenMotion 工程中 Flight 为合成底片，Memory 包含三条可改字幕，Score 与 Shore 是配乐、环境音分轨。`edit/` 备份工程代码，其资源路径由原工程解析。调整 CG 画面需要重新渲染相应帧段。

## 素材与署名

- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。仅作为恒星材质。
- 喷发物的局部发光细节取样于 [韦布太空望远镜拍摄的仙后座 A 遗迹](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。三维喷发结构与运动另行生成。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 天光与沙面材质来自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)、[Coast Sand 01](https://polyhaven.com/a/coast_sand_01)、[Sand 02](https://polyhaven.com/a/sand_02)，CC0。
- 微距造型与颜色参考 California Coastal Commission 的 [Santa Cruz 沙粒显微照片](https://coastal.ca.gov/publiced/sand/santacruz4x.jpg)。照片未用于成片贴图。
- 管弦乐单音采样来自 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕字体为 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)，字体许可在 `../cache/OFL.txt`。参考短片的音视频均未混入成片。
