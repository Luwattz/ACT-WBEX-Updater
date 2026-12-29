## 本次更新

修复了 Windows 下安装 WBEX 时，因资源暂存路径超过 260 个字符而提示找不到文件或目录的问题。使用深层目录或较长的中文路径时，更新器会保留插件原有的文件名和目录结构，无需修改系统长路径设置。

- 读取插件包、解压资源、更新默认加载项、备份和失败回退均支持长路径。
- 日志和报告保留常规路径格式，方便核对安装和备份位置。

此修复适用于更新器。Workbench、Mechanical 和插件自身读取长路径的能力仍取决于各自的运行环境。

## Windows x64 下载

- **文件夹版（推荐）** 下载 `ACT_WBEX_Updater-v1.2.6-windows-x64.zip`，完整解压后运行 `ACT_WBEX_Updater.exe`，保留同级 `_internal` 文件夹。
- **单文件版** 下载 `ACT_WBEX_Updater-v1.2.6-windows-x64.exe`，可直接运行。

更新插件前请保存工作，关闭 Workbench、Mechanical 和 SpaceClaim。

`SHA256SUMS.txt` 提供附件校验值，`VERIFICATION.json` 记录两种版本的自检结果。第三方许可原文见 `THIRD_PARTY_LICENSES.zip`。
