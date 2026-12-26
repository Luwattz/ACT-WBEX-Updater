# ACT WBEX Updater 桌面设计规范

使用者是需要替换已有扩展的 Ansys 工程师。第一眼要能确认插件文件和目标版本，随后决定仅检查还是执行更新。采用 Fluent 2 的 Windows 布局和语义变量，保留中文字体、深浅主题和紧凑的单窗口流程。

## 操作和层级

- 由上到下依次为标题和低频工具、插件包、Ansys 目录、检查及更新。主操作靠右，只有更新按钮使用实色蓝。路径框按 Enter 仅检查。切换主题、调整大小不能改变输入、触发安装或重置选择。
- 同一行路径框和浏览按钮等高，两行左右边缘对齐。长文件名仅在标题中间省略，保留扩展名，路径仍可编辑和横向滚动。错误提供说明文字。拖入、焦点、按下、禁用和选中必须能区分。
- 许可证和技术详情单独显示，长文本换行并可滚动，导出和关闭保持可见。遵循减少动画设置。启用动画时可以随时反向切换，尺寸和焦点保持稳定。

## Design Tokens

唯一运行时入口为 [tools/wbex_design.py](tools/wbex_design.py)。Tk 的几何值以 96 DPI 逻辑像素表示，由 px 或 scale_widget_tree 缩放一次。字体为 pt。平台绘制标题栏和窗口阴影。

| 变量组 | 基准与使用 |
| --- | --- |
| FONT | Microsoft YaHei UI 正文 10、分组 12 粗、主标题 17 粗，Consolas 10 日志，Segoe MDL2 Assets 12 图标 |
| PALETTES | 浅色画布 #f5f5f7、正文 #1d1d1f、强调 #0865c8。深色画布 #161618、正文 #f5f5f7、强调 #0b6bd5。按角色使用面板、输入、次要、错误、焦点、选中、禁用、悬停和按下色 |
| SPACE / GRID | 基准 4，图文 8，同行与卡片间 12，组间 16，画布水平 24、竖向 20。单列主栅格，内部弹性输入列加内容宽度按钮列 |
| RADIUS / SHADOW | 按钮 10、面板 12、主题轨道 11、滑块 8。输入框保留原生边界，内部阴影为 none |
| SIZE | 主题开关 132×34，按钮内边距 16×10，输入框 12×8。按钮按字体自适应，进度条长 100、厚 4 |
| WINDOW | 常规 700×384，下限 560×360。首次排版按实际字体请求补足空间。详情与许可默认 850×550，最小 320×200，优先保留操作行。更大 DPI 按比例缩放，横向余量交给路径框 |

## 每次变更的验收

共享的 48 个变量由桌面端维护。双端修改时运行 `python -m tools.sync_design build/website` 比对预览色、品牌色、圆角、间距与内边距。已获两端修改授权时，加 `--write` 修复差异，审查官网 diff 并重新构建。此命令仅处理本地 JSON，独立检出时替换官网路径。其他网站专用变量由官网维护。

先读本文件和 [Skill](.agents/skills/wbex-desktop-ui/SKILL.md)。用 Windows Python 3.9+ 和 Tcl/Tk，审查工具单独使用 Pillow 与 pywin32，产品仅依赖标准库。

```powershell
python -m tools.review_ui --label before
# 修改源码后
python -m unittest discover -s tests -p 'test_*.py'
python -m tools.review_ui
```

截图和报告保存在被忽略的 `build/ui-review/`。审查默认窗口、最小窗口、长中文路径、格式错误、深浅切换、焦点、技术详情和许可证。缩放覆盖 100%、125%、150%、200%。检查实际客户区和文字边界，复查两卡对齐与正文对比度。逐张审查层级和留白，主动修复并重新渲染。截图只能使用虚构示例。若涉及官网，另跑官网的三端验收，手机预览不代表 Windows 软件在手机上运行。

## 七套规范的取舍

| 官方资料 | 本项目采用的做法 | 取舍依据 |
| --- | --- | --- |
| [Microsoft Fluent 2 布局](https://fluent2.microsoft.design/layout) · [Tokens](https://fluent2.microsoft.design/design-tokens) · [字体](https://fluent2.microsoft.design/typography) | 主体系。用 4 单位步进、语义色、原生字体、邻近关系和独立焦点态组织操作 | Windows 工程工具需要可预期的控件位置和高信息密度，保留品牌蓝与双主题，无需加载组件库 |
| [Apple HIG 布局](https://developer.apple.com/design/human-interface-guidelines/layout) | 阅读顺序决定视觉权重，路径标题左对齐，低频内容按需展开 | 官网首屏保留留白，技术资料放到独立视图或折叠区，避免无关装饰与材质 |
| [Material 3 典型布局](https://m3.material.io/foundations/layout/canonical-examples/overview) · [Google 窗口分级](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) · [布局案例](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts) | 依可用宽度决定并排或堆叠，切换尺寸保留输入与主题 | 官网借鉴 600、840 分界并以 CSS px 实测。Windows 窗口以内容尺寸和 DPI 单独约束，避免直接换算 Android dp |
| [IBM Carbon 间距](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview) | 组件内间距小于组间距。日志与版本信息用稳定的行距和等宽数字 | 密集信息优先可扫描，营销段落可以留更大间隔 |
| [WCAG 2.2 文本](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [非文本](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) · [重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) | 普通文字至少 4.5∶1，大字最低 3∶1，必要的控件边界、状态与焦点提示至少 3∶1，按未经四舍五入的值判断 | 项目对可操作状态文字统一按 4.5∶1 检查。装饰分隔线与禁用控件单独评估。网页检查 320 CSS px 回流 |
| [Atlassian 间距](https://atlassian.design/foundations/spacing) | 基础刻度映射到语义变量，复用小、中、大密度层级 | 采用它的变量组织方式，保留 Fluent 的 4 单位基准，避免两套刻度并存 |
| [Ant Design 栅格](https://ant.design/components/grid) | 把三列、两列、单列解释为 8、12、24 份，列沟随宽度变化 | CSS Grid 直接表达等分，Tk 的路径列弹性伸缩，浏览按钮按文字取宽，不引入 React |

这些是项目决策。尺寸、色值和断点以本仓库实现为准，两个仓库可以独立构建。
