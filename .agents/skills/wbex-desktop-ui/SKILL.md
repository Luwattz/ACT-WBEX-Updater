---
name: wbex-desktop-ui
description: 设计、修改和验收 ACT WBEX Updater 的 Windows Tk 窗口、对话框、主题和 DPI 布局。纯后台更新逻辑或独立官网任务不触发。
---

从更新器仓库根目录工作。

1. 动手前完整读取 [DESIGN.md](../../../DESIGN.md)、AGENTS.md 和 tools/wbex_design.py。确定修改的屏幕、状态、阅读顺序和复用的 Token。检查工作区，先跑一次下方渲染命令保存基线。
2. 修改 Tk 源码。颜色和布局改动从设计变量入口开始。缩放只应用一次。不要对用户真实的插件、Ansys 进程或配置做验收操作。
3. 运行 `python -m unittest discover -s tests -p 'test_*.py'` 和 `python -m tools.review_ui`。使用带 Tcl/Tk 的 Windows Python，截图工具另需 Pillow、pywin32。新增窗口或状态必须扩展场景。用 `--label before` 保存前一轮。
4. 打开本轮 build/ui-review 下的 JSON 和各张 PNG，逐项检查字体、焦点、标题与输入框、按钮基线、留白、溢出、对话框和主题切换。对照基线与规范。即使脚本通过也要看图。
5. 发现问题立即改源文件或 Token，补充可复现的检查，再跑测试、渲染全部场景并查看新图，直到无已知缺陷或有具体阻塞。保留失败证据，不降低阈值。
6. 涉及官网预览、共享色值或用户要求双端时，在独立官网仓库按其 AGENTS.md 和 Skill 另跑三端。只报告实测范围、修复、证据和限制。发布须另有授权。
