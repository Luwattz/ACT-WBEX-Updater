## 本次更新

- 更新器统一按 GUID 查找已安装的插件。插件更名或更改 shortid 后，仍可更新同一 GUID 的旧版本。默认加载项会使用新包的名称、shortid 和版本号。
- 如果文件名相同但 GUID 不同，更新器会为新包的文件名追加数字，保留原插件及其资源。
- 新增回归测试，覆盖插件更名、同名包共存、默认加载项更新和无效字段校验。

## Windows x64 下载

- **文件夹版（推荐）** 下载 `ACT_WBEX_Updater-v1.2.5-windows-x64.zip`，完整解压后运行 `ACT_WBEX_Updater.exe`，保留同级 `_internal` 文件夹。
- **单文件版** 下载 `ACT_WBEX_Updater-v1.2.5-windows-x64.exe`，可直接运行。

更新插件前请保存工作，关闭 Workbench、Mechanical 和 SpaceClaim。若需要核对将被替换的文件，可运行命令行 `--dry-run`，查看 JSON 报告的 `result.replaced` 字段。

`SHA256SUMS.txt` 提供附件校验值，`VERIFICATION.json` 记录两种版本的自检结果。第三方许可原文见 `THIRD_PARTY_LICENSES.zip`。
