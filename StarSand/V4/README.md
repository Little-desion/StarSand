# 一粒沙的宇宙史 · 第四版

[看开篇 18 秒](../../output/一粒沙的宇宙史-开篇18秒-v4.mp4)　·　[上一版回看](../V3/reviews/second-look.md)　·　[本次审片记录](reviews/findings.md)　·　[导出核对](VERIFY.md)

以光和水两次改变尺度。爆发的中心被海面上的涟漪拉开。海水退远，贝壳上还留有一滴。这滴水落到沙里时，连倒映的那一小片天空也一起消失。

开篇采用艺术化的时间压缩和慢动作。恒星表面的亮度、爆发形状和尺度是视觉设计。沙、贝壳和水的几何尺寸沿用同一坐标系。近景选择一片不分主次的粗粒海沙。水滴的折射、表面张力与渗入通过简化模型表现。无真人、无旁白，第一人称的两句话以字幕出现。此前的 30 秒版单独保留。

## 重新制作

在本目录使用本机 Python 环境、OpenGL 4.1 与 FFmpeg。先渲染，后合成。脚本保留逐段检查的入口。

```sh
source ../.venv/bin/activate
python cine.py -W 1920 --aa 5 --first 0 --last 154 -o render/Fire.mp4
python cine.py -W 1920 --aa 5 --first 154 --last 241 -o render/Foam.mp4
python cine.py -W 1920 --aa 5 --first 241 --last 244 -o render/Swash.mp4
python cine.py -W 1920 --aa 5 --first 244 --last 540 -o render/Undertow.mp4
python mix.py
swiftc checks/playback.swift -o checks/playback
zsh join.sh
```

- `shot/death.frag` 控制星面与抛射物，`shot/plasma.frag` 生成的体数据缓存在 `assets/ejecta.bin`。
- `shot/lens.py` 记录沿水面靠近、斜向绕过壳缘、跟随水滴降焦的路径。`shot/sea.frag` 中的涟漪先折转星爆倒影，随后退潮。泡沫分布在 `shot/spume.py`。
- `shot/grains.py` 生成整片沙和扇贝壳的几何形状，颗粒位置缓存在 `assets/strand.npy`。形状、透光和遮挡由 `shot/bed.vert` 与 `shot/bed.frag` 处理。`shot/dew.frag` 计算滴落、向外溅起、渗入，以及透过水珠看到的景物。
- `mix.py` 从原版的原创器乐《远岸》和环境音分轨剪出这一段，保留第 3 秒的重音，单独制作涟漪和泡沫声。需保留 `../V3/render/Score.wav`、`../V3/render/Foley.wav` 或用 `../V3/music.py` 重新生成。
- `render/Shore18.mp4` 为无字底片。`render/Score.wav` 和 `render/Foley.wav` 是两条独立声轨。`edit` 备份原工程的字幕与轨道设置，工程中的路径由 OpenMotion 解析。

## 素材署名

- 星面纹理来自 [NASA Solar Dynamics Observatory / AIA](https://sdo.gsfc.nasa.gov/data/)，171 Å 与 304 Å。
- 喷发物细节使用[韦布太空望远镜仙后座 A 遗迹照片](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/)。图像署名 NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University)。图像处理 Alyssa Pagan (STScI)。
- 环境光取自 Poly Haven 的 [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky)，CC0。
- 管弦单音采样为 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE)。字幕采用 [Noto Serif CJK SC Medium](https://github.com/notofonts/noto-cjk)。字体许可在 `../cache/OFL.txt`。参考短片的画面和音乐均未混入。
