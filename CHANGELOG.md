# 更新日志 · 编剧创作台

单文件 Web 应用，源码入口为 `index.html`。本文件随 GitHub 备份同步更新，按版本记录每次上线/同步的变更。

## [v1.4.0] - 2026-12-30

**顶栏模式切换 / 文风上传分析 / 本地路径选择 / MBTI「无」与人物留空 · 线上部署版**

### 新增
- **顶栏剧本 / 小说切换**：顶栏原「推演本场」按钮改为 `#modeSwitch`（剧本 / 小说），`setProjectMode()` 切换当前项目 `p.mode` 并同步 `applyModeUI()` 高亮与 `aria-pressed`；无项目时置灰并提示先建立项目。⌘/Ctrl+Enter 推演快捷键与剧本输出页「生成／重写本场」保留。
- **文风预设「上传文字自动分析」**：文风面板新增 `#styleUploadBtn`、`#styleFile` 与 `#styleSource` 区（粘贴框 `#st_source`、分析/清空按钮与状态提示）。`localStyleAnalysis` 按句长、长短句、引号对白、第一人称、感叹疑问、段落等统计本地生成七字段；配置 API 时 `analyzeStyleFromText` 以 `requestJSONChat`（temperature 0.4，样本前 6000 字）深度分析，失败自动回退本地并标红提示；结果填入 `#styleEditor` 可修改后保存。
- **本地存储路径选择**：`#defaultProjectPath` / `#currentProjectPath` 默认只读，点击输入框或「选择文件夹」调出路径选择，另有「手动输入」切换（`toggleManualPath`）。`chooseLocalFolder` 优先走 Mac 客户端原生桥 `window.webkit.messageHandlers.pickFolder` → 回调 `window.__onFolderPicked(path)` 返回真实路径；浏览器依次降级 `showDirectoryPicker`（仅文件夹名）与 `webkitdirectory`。Mac 客户端同步支持 `pickFolder` 消息与 `NSOpenPanel` 选文件夹。

### 调整与修复
- **MBTI「无」与人物未填项留空**：`#cf_mbti` 改为「暂不设定」+「无 · 不作性格分类」+ 16 型；新增 `normMbti()` / `isMbtiNone()`，提示词增加「标为『无』时不套用类型框架」。手动新建/编辑人物不再调用 `autoFillCharacter`，未填字段保持「暂不设定」（无姓名显示「未命名人物」）；删除 MBTI 自动推导与旧数据兜底。AI 路径（创建配角、推演识别新角色、导入分析）保留自动补全并兼容「无」；帮助文案同步。
- **输入框光标修复**：`setFieldValue()` 仅在非焦点时回写 value，修复作者信息、大纲、场景、搜索等输入框在中间按删除键时光标跳到末尾的问题；`renderColors()` 同样跳过正在编辑的颜色输入框。
- **文件与图片兼容**：`bindFileOverlay()` 以覆盖式原生文件输入替代隐藏 `input.click()`，兼容 Safari / WKWebView；`compressImage()` 支持 12MB 与更多图片后缀，WebP 编码失败时降级 JPEG 并按尺寸/质量重试。

### 校验
- `index.html` 共 522,831 字节 / 7,393 行，相对 v1.3.0 新增 317 行、删改 59 行；与线上部署版一致。输入框编辑、文风本地/API 分析回退、文件夹选择、MBTI「无」、旧数据迁移与窄屏布局均已验证通过。

## [v1.3.0] - 2026-12-30

**多格式导出（TXT / Word / PDF）与作品文件导入解析 · 线上部署版**

### 新增 · 导出全剧
- 「导出全剧」按钮改为下拉菜单（`#exportWrap` / `#exportMenu`），可选 **纯文本 `.txt`**、**Word 文档 `.docx`**、**PDF 文档 `.pdf`**，并附格式说明；点击外部或 Esc 关闭，≤720px 窄屏适配。
- Word 导出为纯前端实现：`crc32` + `zipStoreBlob` 打包标准 OOXML（`[Content_Types].xml`、`_rels/.rels`、`word/document.xml`、`word/styles.xml`），默认宋体 12pt、1.5 倍行距，按块识别场景标题与段落，无需第三方依赖。
- PDF 导出通过专用打印样式（`exportPrintCss` / `exportPdfHtml`）调起打印面板，由用户选择「存储为 PDF」；TXT 导出保留原有纯文本格式。

### 新增 · 导入文件解析
- 「导入作品」与「新建项目 → 导入文件」均扩展为支持 **`.txt` / `.md` / `.markdown` / `.text` / `.pdf` / `.doc` / `.docx`**，单文件上限 30MB。
- PDF 由 pdf.js 按页提取文本（含密码保护与Worker加载处理）；`.docx` 由 mammoth 解析 HTML 后转纯文本；旧版 `.doc` 由内置 CFB 复合文档流解析（`cfbStreams` / `extractWordBinaryText` / `wordFieldCleanup`）；另支持 RTF、HTML 与多编码文本（`decodeTextBytes`、`normalizeExtractedText`）。
- 提取失败时给出明确提示（文件过大、格式不支持、密码保护、损坏、扫描件无可提取文字），并引导手动粘贴文本。

### 文案与校验
- 帮助说明同步更新导出/导入格式。
- `index.html` 共 502,382 字节 / 7,135 行，相对 v1.2.0 新增 610 行、删改 34 行；与线上部署版一致。

## [v1.2.0] - 2026-12-30

**API 设置支持拉取模型列表 · 线上部署版**

### 新增
- API 设置面板新增「**拉取模型**」按钮（`#fetchModels`）：以 `GET ${base}/models` 请求模型清单，自动归一化 Base URL（去除末尾 `/` 与 `/chat/completions`），携带 `Authorization: Bearer <API Key>`。
- 兼容 `{data:[{id}]}`、`{models:[{id|name}]}` 与纯数组三种常见返回格式，去重并按名称排序；拉取结果展示在 `#modelPick` 中，支持 `#modelFilter` 关键词筛选与 `#apiModelSelect` 列表点选回填 `#api_model`。
- 模型名称输入框为空时默认选中列表第一项；拉取中禁用按钮并显示进度；失败或空列表时在 `#apiModelTip` 给出红字提示，并始终保留手动输入模型名称的能力。
- 点选预设按钮会清空已拉取的模型列表；保存后照旧写入 `S.api.model`。

### 布局与样式
- 模型名称与「拉取模型」按钮同行排列，创造性 temperature 单独成行（限宽 240px）；补充 `.api-model-*` 样式及 ≤720px 窄屏换行适配。

### 配套与校验
- 同版本已部署上线（分享链接不变），Mac 客户端下次打开或 ⌘R 即同步；同期客户端更换了小橘猫图标。
- `index.html` 共 470,916 字节 / 6,559 行，相对 v1.1.0 新增 108 行、删改 4 行；无头浏览器覆盖格式兼容、筛选、点选、URL 归一、HTTP/网络错误、空列表、预设重置，以及 1280 / 390 截图核对均通过。

## [v1.1.0] - 2026-12-30

**自定义主题逐项配色 · 线上部署版**

### 新增
- **自定义主题六项逐项配色**：`S.appearance` 在原有 `ink`（正文文字）之外新增 `bg / surface / sidebar / sidebarInk / navActive` 五个可选项；每项都可单独指定颜色，未指定的项仍按正文墨色与强调色自动调和，且页面底色、卡片/表面/分隔线、导航栏/次级文字/高亮项联动变化。
- 外观面板 `#customPanel` 内新增 `#ccGrid`，由 `CC_FIELDS` + `buildCustomColorFields()` 统一生成 6 行配置（正文文字 / 页面底色 / 卡片底色 / 导航栏底色 / 导航栏文字 / 导航高亮）。每行包含取色器、HEX 输入、应用、恢复自动，并标注「默认 / 自动 / 已自选」状态；`#ccResetAll` 一键全部恢复自动，保留常用字色预设。
- `customPalette(ink, accent, ov)` 支持逐项覆盖、非法色值校验提示，以及 ≤620px 窄屏自适应布局。
- 加入 WorkBuddy 访问统计脚本（异步加载，不影响核心功能）。

### 兼容与文案
- `normalizeState` 为旧数据自动补齐 `appearance` 新字段，旧主题配置平滑迁移。
- 皮肤卡片说明、帮助文案同步更新为「自定义主题六项可自选」。

### 配套发布与校验
- 同版本已部署为云端静态页面并封装 Mac 客户端；本仓库保存可独立打开运行的源码快照。
- `index.html` 共 465,744 字节 / 6,455 行，与线上部署版一致；相对 v1.0.0 新增 114 行、删改 35 行。自定义配色写入、单项/全部恢复、皮肤切换、深色配色与 390px 移动端布局均已验证通过。

## [v1.0.0] - 2026-12-30

**首次 GitHub 备份**（460,113 字节）

- 完整单文件创作台：首页（问候、统计、创作日历、摘抄）、我的项目、人物窗口（小传/头像/性格/动机/秘密/关系图/配角）、世界观与素材组、大纲与分场、场景编排、剧本/小说双模式、导入作品、剧本输出与格式导出。
- AI 剧情推演引擎（OpenAI 兼容接口，流式生成 + 逐场确认）、AI 助手抽屉（上下文带入、快捷提问、联网搜索、动作卡片写入项目、人设自定义）。
- 工作台管理（作者信息、称呼、文风与习惯预设、全局规则、文学性设定、完整备份导入导出）、五套皮肤（简洁 / 护眼 / 活力 / 深夜 / 自定义）、macOS / Windows 平台适配与侧边栏收起。
- 数据全部保存在浏览器 `localStorage`，不上传源码仓库；API 密钥、联网搜索密钥与作品数据均不入库。

---

## 维护说明

- **常规更新**：修改 `index.html` 后，在仓库根目录运行 `GITHUB_TOKEN='<有 Contents: Read and write 权限的密钥>' python3 sync_to_github.py`，并在本文件顶部追加新版本条目后一并同步。
- **直接打开**：双击 `index.html` 即可本地使用；在创作台「工作台管理 → 本地存储」中可导出/导入完整备份以迁移作品数据。
