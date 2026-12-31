# 一粒沙的宇宙史 · 开篇 18 秒 · 第二版

[播放成片](../../output/一粒沙的宇宙史-开篇18秒-v2.mp4)　[对照第一版](../../output/一粒沙的宇宙史-开篇18秒-v1.mp4)

## 运镜和声音

| 时间 | 画面 | 声音 |
|---|---|---|
| 0–3 秒 | 星体完整留在画内。约 2.3 秒时外层收紧，星核逐渐发白。 | 弦乐主题先行，收缩时短暂收低。 |
| 3–6.8 秒 | 从原来的中心向外抛出气体，冲击波先扩散，发亮的外壳随后追上。星核与海平面的太阳在画面上重合，云气散开，露出海岸。 | 低鼓、铜管和气浪在第 3 秒进入，尾声与海浪交叠。 |
| 6.8–13.1 秒 | 沿着海边低空推进。右手边浪花消失，沙脊变宽，一枚扇贝壳从视野右侧经过。 | 海浪稍偏右，第一句字幕在海岸出现后进入。 |
| 13.1–18 秒 | 焦点落在沙面的一小条斜线上。所有近景颗粒都从同一尺寸分布中抽样，中央没有指定主角、局部照明和独立放大。 | 第二句字幕淡出后留一秒多看沙砾。弦乐长音和尾音收住。 |

第一版的水珠、晶格和尘盘不在本段内。独白用字幕呈现，全片无人声。超新星和海上日光的衔接是视觉联想，时间和尺度经过压缩。恒星表面用了太阳观测纹理，星体演化为艺术模拟。

## 渲染与剪辑

入口为 `cine.py`，以 Python、ModernGL 和 GLSL 4.10 驱动，在 Apple M2 上渲染，每帧取 4 个时间样本。使用现有的 `StarSand/.venv`，从本目录运行以下命令。也可用 Python 3.13 加载 `requirements.txt`。编码需要 FFmpeg。

```sh
source ../.venv/bin/activate
mkdir -p render checks
python cine.py -W 1920 --aa 4 -o render/Rebuild.mp4
python music.py
python review.py render/Rebuild.mp4 test
```

- `shot/death.frag`、`shot/burst.py` 生成发光球体、体积外壳、冲击波和粒子。`shot/handoff.frag` 使用两个投影的共同亮点和云层明暗安排转场。
- `shot/shore.py` 按米设置相机距离，使用对数距离插值控制推进。`shot/shore.frag` 和 `shot/bank.glsl` 处理沙面、海水和天空。`shot/grit.py` 建立细沙高度和颜色贴图。
- `shot/shoreline.py` 生成近处的沙粒群和贝壳。`shot/detail.vert`、`shot/detail.frag` 处理颗粒朝向、侵蚀和光照，`shot/macro.frag` 按深度计算景深。网格、粒子辅助代码在 `src/tide.py`、`src/network.py`、`src/motes.*`。
- `render/OneOfMany.mp4` 是采用的无字画面。修改微距时保留了前 334 帧，余下 206 帧由同一相机路径重新渲染，按原帧率衔接。`film.py` 及 `render/StillFire-v2.mp4` 属于试作。
- `music.py` 生成配乐《远岸》、动作声和合成母带。OpenMotion 分别使用 `render/Score.wav` 和 `render/Foley.wav`，两轨均为 48 kHz 立体声。`render/Soundtrack.wav` 用于对照混音。
- 画面为预渲染三维镜头。OpenMotion 中可以单独编辑字幕和声音轨，调整三维造型或镜头路径需要先改上面的程序。

## 素材

- 恒星表面纹理来自 [NASA/SDO 与 AIA 科学团队](https://sdo.gsfc.nasa.gov/data/) 的 [171 Å](https://sdo.gsfc.nasa.gov/assets/img/latest/latest_2048_0171.jpg) 和 [304 Å](https://sdo.gsfc.nasa.gov/assets/img/latest/latest_2048_0304.jpg) 通道。链接会更新，本次使用的文件保存在 `assets/sun171.jpg` 和 `assets/sun304.jpg`。
- 天光和远景沙地使用 Poly Haven 上的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)、[Coast Sand 01](https://polyhaven.com/a/coast_sand_01) 和 [Sand 02](https://polyhaven.com/a/sand_02)，均按 [CC0](https://polyhaven.com/license) 使用。
- 乐器单音来自 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)，采样位于 `../cache/instruments`。字幕为 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)，授权记录在 `../cache/OFL.txt`。
- [哔哩哔哩参考片](https://b23.tv/mFKGiuz) 用来比较运镜、尺度提示和转场。其画面和音轨没有混入本片。
