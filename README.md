# 一粒沙的宇宙史 · StarSand

<p align="center">
  <img src="docs/media/cover-v23.jpg" alt="一粒沙的宇宙史 · V23 封面（芯片里的星云）" width="100%">
</p>

> “离开那天，我没来得及回头。”
>
> 一粒沙记得，自己曾住在一颗星星里。在地球上，它做了很久的山；后来，一阵风把它带到了海边。直到人类把它做成一枚芯片，它终于能算一算，离开故乡的那半秒里，究竟发生了什么。

《一粒沙的宇宙史》（**StarSand**）是一部完全由代码程序化渲染的 **3 分钟 1080p 30fps 原创三维科幻短片**（完整成片历时 23 版迭代至 **V23**）。画面使用 **Python + ModernGL（OpenGL 4.1）+ GLSL 4.10** 在 Apple M2 上逐帧渲染，原创配乐《远岸》与环境声效由 Python 编曲混音生成，最终通过 FFmpeg 与 OpenMotion 完成时间线字幕合成。

- **终版成片（V23 · 180 秒 · 1080p · 30fps）**：请前往本仓库 [**Releases (`v23`)**](https://github.com/Little-desion/StarSand/releases/tag/v23) 下载原片与 SHA-256 校验文件。
- **技术栈**：Python 3.13 · NumPy · SciPy · ModernGL (OpenGL 4.1) · GLSL 4.10 · SoundFile · PyLoudNorm · FFmpeg · OpenMotion（创作协作：GPT-6.3 Astra / Codex）。

---

## 六章分镜与画面一览（V23 完整版 · 03:00）

| 片中时刻 | 章节看点 |
| --- | --- |
| `00:00–00:11` | 恒星表面绷开。摄影机迎着爆发前进，星尘在侧光中逐渐显出沙粒的形状——留意灰白与赭色相邻的两粒。 |
| `00:11–00:38` | 贴着灰沙表面的细缝进入尘盘，沿熔岩分岔贴近山脊。海边那道侧光移到雪峰背后。 |
| `00:38–01:14` | 风把冰片裹成一片，灰沙携赭色同伴在风雪中落下；视线越过沙坡露出沙漏，三棱镜色散落在砂砾上，熔池从亮处展开。 |
| `01:14–01:50` | 沿液面反光抬升，跟随籽晶上行；晶圆错开、虹彩中浮出铜线，亮线一路延伸至整座超级机房。 |
| `01:50–02:22` | 同一颗母星重新出现。先看右侧暖色物质向内坠落，再看它在蓝色冲击波前被短暂压回，直到冲出那一刻摄影机才跟上。 |
| `02:22–03:00` | 暖金与银白两股物质继续向前。半秒走完，摄影机从侧面追平、越过并回望来处；星云两翼沿硅片铜线发亮，最后一声是沙粒落下。 |

<table>
  <tr>
    <td><img src="docs/media/still-storm.jpg" alt="雪峰到落沙" width="100%"><br><sub>雪峰起风与落沙</sub></td>
    <td><img src="docs/media/still-grains.jpg" alt="两粒沙近景" width="100%"><br><sub>灰白与赭色两粒沙</sub></td>
  </tr>
  <tr>
    <td><img src="docs/media/still-matrix.jpg" alt="机房到演算" width="100%"><br><sub>硅片铜线与机房演算</sub></td>
    <td><img src="docs/media/still-shock.jpg" alt="核心坍缩与冲击波" width="100%"><br><sub>核心坍缩与蓝色冲击波</sub></td>
  </tr>
  <tr>
    <td><img src="docs/media/still-backward.jpg" alt="半秒回望" width="100%"><br><sub>半秒之后回望母星残骸</sub></td>
    <td><img src="docs/media/still-finale.jpg" alt="片尾芯片星云" width="100%"><br><sub>片尾 · 芯片里的星云</sub></td>
  </tr>
</table>

*注：恒星内部、时间刻度、晶圆与芯片中的星云均为艺术化三维演绎，不构成科研计算结果或实测影像宣称。*

---

## 仓库结构与 V1 → V23 迭代脉络

本仓库完整保留了全片从最初 18 秒开篇试验到 V23 三分钟完整版的**全部源码、GLSL 着色器、编曲/音效程序、质检脚本与 OpenMotion 时间线**（已剥离数十 GB 的中间视频/音频渲染缓存与大体积外部素材，并保留相对目录结构以维持版本间源码引用）。

```text
.
├── README.md
├── ASSETS.md                 # 第三方公开数据、纹理、乐器采样与字体清单及获取方式
├── LICENSE                   # MIT License
├── docs/
│   ├── storyboard-v1.md      # 分镜剧本第一稿
│   ├── camera-draft-v2.md    # 连续运镜第二稿
│   ├── camera-notes-74s.md   # 前 74 秒运镜手稿
│   ├── bilibili-v23/         # B 站投稿标题、简介、标签与封面试排说明
│   └── media/                # V23 封面与 6 张关键帧复核图
└── StarSand/
    ├── requirements.txt      # Python 依赖（numpy / scipy / moderngl / soundfile 等）
    ├── film.py / music.py / samples.py / src/   # V1：开篇 18 秒原型与《远岸》初版编曲
    ├── FocusStudy/           # 一次弹跳的跟拍运镜试验（含 C++ 物理模拟 sim.cpp 与交互手稿）
    ├── V2/  … V7/            # 18s–30s 开篇星爆、礁石、水滴与星尘扑面迭代
    ├── V8/                   # 48s 星尘与潮汐（引入 Mapzen 高程地形与山脊造山）
    ├── V9/  … V15/           # 74s 沙漏、棱镜、炉火与连续长镜头打磨
    ├── V16/ … V20/           # 110s 单晶提拉、晶圆铜线、超级机房与风雪奔流（V17/V18 产多段终版母片）
    ├── V21/ … V22/           # 142s 核心坍缩与“逃出那颗星”（Collapse32 / Crest / Glass）
    └── V23/                  # 180s 终版全片（六章合龙、终章《回头》、完整混音与 OpenMotion edit 层）
```

### V23 终版无字画面（`Journey180.mp4`）的分段源码归属

V23 采用增量重算与无损 IDR 帧拼接，各段终版画面的直接生产版本如下：

| 终版分段 | 来源版本 | 核心入口脚本 |
| --- | --- | --- |
| `Light.mp4`（片头 0–5s） | `StarSand/V14` | `V14/camera.py`、`V14/rebuild.zsh` |
| `Salt268.mp4`（5–13.93s） | `StarSand/V23` | `V23/camera.py`、`V23/both.zsh` |
| `Orbit.mp4`（尘盘与矿脉） | `StarSand/V15` | `V15/camera.py`、`V15/rebuild.zsh` |
| `Summit.mp4`（雪峰） | `StarSand/V18` | `V18/rebuild.zsh` |
| `Crest.mp4` / `Glass.mp4` | `StarSand/V22` | `V22/rebuild.zsh` |
| `Breeze450.mp4`（38–53s 风雪落沙） | `StarSand/V23` | `V23/camera.py`、`V23/both.zsh` |
| `Prism` / `Temper` / `Monocrystal` / `Fabric` | `StarSand/V17` | `V17/camera.py`、`V17/advance.py`、`V17/rebuild.zsh` |
| `Collapse32.mp4`（110–142s 核心坍缩） | `StarSand/V22` | `V22/pulse.py`、`V22/rebuild.zsh` |
| `Unbroken38.mp4`（142–180s 半秒与回头） | `StarSand/V23` | `V23/finale.py`、`V23/part23.zsh` |
| 终版配乐与环境声（180s） | `StarSand/V23` | `V23/returnscore.py`、`V23/presence.py` |
| 字幕、片名与计时叠加 | `StarSand/V23/edit` | `edit/index.html`、`edit/compositions/memory.html` |

---

## 环境要求与复现指南

### 1. 环境准备

- **系统与 GPU**：原片在 Apple Silicon（Apple M2 / macOS）上运行，需支持 **OpenGL 4.1 Core Profile**。
- **软件依赖**：Python 3.13、`ffmpeg` / `ffprobe`（含 H.264 编码器）、可选 C++ 编译器（用于 `FocusStudy/sim.cpp`）。

```bash
cd StarSand
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. 下载公开外部素材与乐器采样

本仓库未打包体积庞大的第三方公开素材（NASA 图像、Mapzen 地形瓦片、Poly Haven HDRI/沙地贴图、VSCO 2 乐器采样、Noto 字体）。详细清单与下载链接见 **[ASSETS.md](ASSETS.md)**。

```bash
# 在 StarSand/ 目录下自动拉取 VSCO 2 Community Edition 管弦乐单音采样
python samples.py

# 拉取 Mapzen Terrarium 地形瓦片（生成 V8/assets/height.npy）
(cd V8 && python peaks.py)
```

### 3. 运行与渲染

- **快速体验 V1 开篇 18 秒**（最轻量、独立可跑）：
  ```bash
  cd StarSand
  mkdir -p cache render checks
  python film.py -W 1920 --aa 4 -o render/Flight-new.mp4
  python music.py
  ```
- **重建 V23 终章与完整拼片**：准备好上游版本资产与中间母片后，进入 `StarSand/V23` 执行 `./rebuild.zsh`（详情见 [StarSand/V23/README.md](StarSand/V23/README.md) 与 [StarSand/V23/VERIFY.md](StarSand/V23/VERIFY.md)）。

---

## 素材致谢与许可

- 本仓库自研源码（Python、GLSL、C++、Shell、Swift 质检脚本及文档）采用 **[MIT License](LICENSE)** 开源。
- 第三方公开素材归原版权方与各自协议所有（详见 [ASSETS.md](ASSETS.md)）：
  - **星面纹理**：NASA SDO / AIA（171 Å、304 Å）
  - **仙后座 A 遗迹**：NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University); image processing by Alyssa Pagan (STScI)
  - **高程地形**：Mapzen Terrain Tiles（USGS GMTED2010 / SRTM, NOAA ETOPO1）
  - **环境光与沙地材质**：Poly Haven（CC0）
  - **管弦乐采样**：VSCO 2 Community Edition（CC0）
  - **字幕字体**：Noto Serif CJK SC（SIL Open Font License 1.1，见 `StarSand/cache/OFL.txt`）
- 运镜灵感致谢：《两千年前我们抬头问天，两千年后我们奔赴星海！》（BV1u5U7zqE58），参考视频的画面与音轨未混入本片。
