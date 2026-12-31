# 一粒沙的宇宙史 · 火落在一粒沙上

这里保存开篇 18 秒的三维动画、乐谱、音效程序和测试记录。成片在 [output](../output/一粒沙的宇宙史-开篇18秒-v1.mp4)。

## 画面

用 Python、ModernGL 和 GLSL 4.10 在 Apple M2 上渲染 540 帧。每帧取四个子帧，固定随机种子。

| 秒 | 文件 | 内容 |
| --- | --- | --- |
| 0–3 | src/nova.frag、src/particles.py | 体积发光、喷流和飞散粒子 |
| 2–7 | src/beach.frag | 晶面求交、反射折射、跟随下坠与触礁 |
| 3.5–8.7 | src/glass.frag | 水花、折射和穿过水珠的连续过渡 |
| 6–14 | src/network.py、src/atoms.*、src/bonds.* | 空间格点与跟随相机 |
| 11–18 | src/realm.frag、src/rocks.py、src/particles.py | 尘盘、碎石与金点尾迹 |

星爆和晶格采用艺术化表现。硅原子的标记来自三维位置投影。星云、粒子和岩石均由程序生成。参考视频的画面和音轨没有混入本片。

## 重算素材

进入 StarSand 目录，在本机使用现有 .venv 即可。新环境需要 Python 3.13、OpenGL 4.1 以及能编码 H.264 的 FFmpeg。以下命令输出新的无声画面文件，音乐程序会重算同名 WAV 文件。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p cache render checks
python film.py -W 1920 --aa 4 -o render/Flight-new.mp4
python samples.py
python music.py
```

## 声音与字幕

《远岸》为本段编写，共九小节，每分钟 120 拍。弦乐、铜管和部分打击乐来自 [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE) 的单音采样，保存于 cache/instruments。合成器、节奏、旋律、浪花和掠过声由 music.py 生成与混音。

- render/Score.wav 为器乐分轨，含共享混响。
- render/Foley.wav 为动作声分轨。
- render/Soundtrack.wav 是上述两轨的立体声合成，48 kHz，24 bit。
- 字幕使用 [Noto Serif CJK SC](https://github.com/notofonts/noto-cjk) Medium，授权文件在 cache/OFL.txt。两句独白通过字幕呈现，没有录制人声。

OpenMotion 剪辑工程（本地 OpenMotion 剪辑工程） 中可调整字幕、Si 跟踪标注和两条声音轨。三维场景使用本目录的着色器和 Python 源码修改。原工程存放在本机 `<local-openmotion-project>`。

