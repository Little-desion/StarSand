# 第二版开篇成片复核

- 检查时间 2026-12-19 18:22:57 UTC
- [成片](../../output/一粒沙的宇宙史-开篇18秒-v2.mp4)
- OpenMotion 工程（本地 OpenMotion 剪辑工程）
- 工程版本 `451bb0aa-1b84-4df1-a6a9-58c7d88da3cf`
- 工程修订 `c00b9a806140dac125add30fd75870a5771fdef4a93ce4804d21085b27fdcc86`
- 导出任务 `6009d65c-4f94-4fae-ab64-9ac2ed0b64c9`
- 本地文件与导出文件的 SHA-256 相同，均为 `8364bfcf5e6bb7bfd67900737ed1ede57ddbcc626f471f9a7130e8fd8b225005`

输出 H.264，1920 × 1080，30 fps，540 帧。画面和 AAC 双声道音轨均长 18.000 秒。完整解码、定位和首尾帧通过 [技术检查](checks/technical.json)。原生编辑器能显示整颗恒星的首帧和 17.58 秒的沙面，现已回到 0 秒。

- [AVPlayer 记录](checks/player.log) 显示 1 倍速从头播放到 18 秒，跳到 0 秒、9 秒、17.25 秒并再次从头播放，均未报错。
- [音频检查](checks/sync.txt) 将 AAC 音轨分三段与母带互相关，三个峰值的时间偏移均为零采样。响度 −13.6 LUFS，真峰值 −1.5 dBTP。
- [分段检查](reviews/findings.md) 和 [成片帧图](checks/result2.jpg) 记录角色、运镜和字幕的核对结果。
