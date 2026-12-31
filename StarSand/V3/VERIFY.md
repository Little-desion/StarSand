# 第三稿交付核对

[播放 30 秒版](../../output/一粒沙的宇宙史-开篇30秒-v3.mp4)　·　[每秒画面](checks/result0.jpg)　·　[前段转场](checks/result1.jpg)　·　[后段转场](checks/result2.jpg)

- H.264 High，1920 × 1080，30 fps，Rec.709，900 帧，时长 30.000 秒。AAC-LC 立体声，48 kHz。文件 117046258 bytes。
- [全片解码结果](checks/technical.json)及[相邻帧差异](checks/release-metrics.txt)正常。第 360、570、720 帧附近未检测出孤立跳变。
- [本地 AVPlayer 验证](checks/player.log)以一倍速静音播放至片尾。跳转到 0、15、21、29.25 秒后均可继续播放，末次回到开头重播成功。另分三段各 10 秒听审成片声音。
- [响度](checks/levels.txt)为 −13.7 LUFS，真峰值 −1.7 dBTP。[解码音频与混音母带互相关](checks/sync.txt)的五段最佳位移均为 0 采样点。
- OpenMotion 工程 `96196879-c34c-445d-b8d0-d2f818375d89`，版本 `cb9edc6e-ba57-4125-96ed-bfc2c534c476`，导出 `8975344d-a972-40ae-a9f5-d6dec8ae7ce5`。编辑器定位至 27.52 秒可见尘盘与熔岩地球，已返回 0 秒。
- 导出原件与工作区副本 SHA-256 相同，均为 `89be61900b255160ee5e633f6bc0ab204d7df9ca4a22658002a7f4ae3fc4635a`。

[审片记录](reviews/findings.md)
