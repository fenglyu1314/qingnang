# assets — 二进制资源

存放图片、音频、地图等资源。`.gitattributes` 已配置这些格式走 Git LFS。

## 要求

- 首次使用前运行 `git lfs install`。
- 文件名使用小写字母、数字和连字符，不使用空格。
- 按用途建子目录，例如 `assets/maps/`、`assets/portraits/`、`assets/audio/`。
- 每个资源在对应文档中用相对路径引用，如 `../../assets/maps/village.png`。
- 未授权的参考素材放在 `assets/private/`（已被 `.gitignore` 忽略），不要提交。
