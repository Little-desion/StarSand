# External Assets & Attribution Guide · 外部素材与致谢清单

为保持开源仓库轻量化并遵循第三方素材的原始分发协议，本仓库未直接打包大型图像、地形数据、HDRI 环境贴图、音频采样和字体文件。下方列出复现完整渲染所需的公开外部素材来源、用途与许可说明。

| 素材名称 | 对应本地路径 | 来源与下载链接 | 许可 / 署名要求 |
| --- | --- | --- | --- |
| **NASA SDO/AIA 太阳极紫外图像** (`171 Å`, `304 Å`) | `StarSand/V*/assets/sun171.jpg`<br>`StarSand/V*/assets/sun304.jpg` | [NASA SDO Data](https://sdo.gsfc.nasa.gov/data/) · [171 Å](https://sdo.gsfc.nasa.gov/assets/img/latest/latest_2048_0171.jpg) · [304 Å](https://sdo.gsfc.nasa.gov/assets/img/latest/latest_2048_0304.jpg) | Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams |
| **JWST 仙后座 A (Cassiopeia A) NIRCam 影像** | `StarSand/V*/assets/casa.png` | [NASA / Webb Cas A NIRCam](https://science.nasa.gov/asset/webb/cassiopeia-a-nircam-image/) | NASA, ESA, CSA, STScI, Danny Milisavljevic (Purdue University), Ilse De Looze (UGhent), Tea Temim (Princeton University); image processing by Alyssa Pagan (STScI) |
| **Poly Haven HDRI & 沙地贴图** | `belfast_sunset_puresky_4k.hdr`<br>`coast_sand_01_{diff,nor_gl}_2k.jpg`<br>`sand_02_{diff,nor_gl}_2k.jpg` | [Belfast Sunset Pure Sky](https://polyhaven.com/a/belfast_sunset_puresky) · [Coast Sand 01](https://polyhaven.com/a/coast_sand_01) · [Sand 02](https://polyhaven.com/a/sand_02) | [CC0 1.0](https://polyhaven.com/license) |
| **Mapzen Terrain Tiles (Terrarium 高程)** | `StarSand/V8/assets/maps/*.png` → `height.npy` | 由 `StarSand/V8/peaks.py` 自动从 AWS `elevation-tiles-prod` 拉取 | [Mapzen Attribution](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) (USGS GMTED2010 / SRTM, NOAA ETOPO1) |
| **NASA CGI Moon Kit**（仅 V9–V13 历史版本使用，V14+ 未用） | `StarSand/V9/assets/lroc_color_16bit_srgb_4k.tif`<br>`StarSand/V9/assets/ldem_16.tif` | 由 `StarSand/V9/rebuild.sh` 自动从 [NASA SVS 4720](https://svs.gsfc.nasa.gov/4720/) 拉取 | NASA's Scientific Visualization Studio, Ernie Wright, LRO, LROC and LOLA |
| **VSCO 2 Community Edition 管弦单音采样** | `StarSand/cache/instruments/*.wav` | 由 `StarSand/samples.py` 自动从 [sgossner/VSCO-2-CE](https://github.com/sgossner/VSCO-2-CE) 拉取 | CC0 1.0 |
| **Noto Serif CJK SC Medium 字幕字体** | OpenMotion 编辑层字体目录 | [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) | SIL Open Font License 1.1（完整协议见 `StarSand/cache/OFL.txt`） |

## 物理与中间缓存说明

以下二进制缓存均由本仓库内源码生成，不随 Git 分发：

- `FocusStudy/cache.bin`、`FocusStudy/scene.npz`：由 `FocusStudy/sim.cpp` 编译运行并经 `FocusStudy/scene.py` 打包生成。
- `V*/assets/strand.npy`、`foam.npy`、`glyphs.npy`、`relief.npy`、`ejecta.bin`：由对应版本的地形/粒子预处理脚本（如 `V8/peaks.py`、`V8/relief.py`、`V4/shot/spume.py` 等）生成。
- `V11/checks/throws.npy`、`V21/render/matter.bin`：分别由 `V11/throws.py`、`V21/matter.py` 预计算生成。
- `V23/edit/assets/gsap.min.js`：OpenMotion 本地编辑环境自带运行时依赖，请通过 OpenMotion 环境加载，未随本 MIT 仓库再分发。
