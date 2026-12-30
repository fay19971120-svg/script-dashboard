# 更新日志 · 编剧创作台

单文件 Web 应用，源码入口为 `index.html`。本文件随 GitHub 备份同步更新，按版本记录每次上线/同步的变更。

## [v1.6.0] - 2026-12-30

**整本剧本生成/修改 / 云端登录同步 / 垃圾桶 / 批注片段替换 / 文案（宣传片 TVC）模式 · 线上部署版**

### 新增 · 整本剧本工作流
- 剧本视图改为「一次生成 / 修改完整剧本」：项目级新增 `scriptVersions`、`scriptVerIdx`、`scriptNotes`、`revDraft`，各场 `s.script` 仍为存储单元，由完整正文按分场标题精确锚点拆分回写（`fullScriptRaw` / `splitFullScript` / `applyFullText`）。
- `generate()` 按约 2200 字预算分批（`buildFullBatches` / `buildFullMessages`），对用户是一次点击、流式写入同一正文区，批间以前文衔接；中断保留已完成部分，重新生成前确认，`autoExtractCharactersFull` 整本识别新配角。
- 修改模式整本送 AI；定版按小/较大/大修改递增 `X.Y.Z` 版本号并标记全部场次 confirmed；`syncProjectAfterRevision` 整本对比回写各场标题/内外景/时间/地点/出场人物、人物档案、大纲、梗概与世界观，弹窗逐项汇总；无 API 时 `localCastSyncAll/One` 兜底。批注、校对、复制、确认、国内格式切换均改为整本操作，`cnScriptToHollywood` 切回好莱坞格式时还原标题与对白。

### 新增 · 云端登录与同步
- 引入 `workbuddy-cloud-sdk`，云端表 `studio_states` 按 `owner_id` 与 RLS 隔离；新增 `#authModal`（手机号验证码 / 微信 / WorkBuddy 登录）与顶栏 `#syncBtn`（登录同步 / 保存同步 / 已同步 / 同步中）。
- `afterLoginSync` 按云端与本机数据状态决定上传、覆盖或比对 `rev` 后确认；`uploadCloud` 按 `owner_id` upsert；`saveAndSync` / `scheduleAutoSync(6s)` 与 ⌘/Ctrl+S 手动同步。

### 新增 · 日历、垃圾桶与无项目切模式
- 首页创作日历改由 `works` 数组驱动，摘要、活跃格点与当日详情可添加 / 改名 / 删除。
- 新增 `S.trash` 垃圾桶（`#projTrashPanel`）：各入口删除项目改为移入垃圾桶，支持恢复、彻底删除与清空。
- 无项目时也能切换 剧本 / 小说 / 文案 模式（写入 `S.ui.globalMode`），新建项目默认沿用当前模式。

### 新增 · 批注片段替换
- 带引用原文（quote）的批注新增「替换该片段」：`#noteReplaceModal`，`replaceQuoteInProject` 仅替换该片段并记版本、批注置 done、可撤回；AI 仅改写该片段，`aiNoteReplace` 失败时本地兜底。

### 新增 · 文案（宣传片 / TVC）模式
- 第三种项目模式 `copy`：TVC 分镜格式系统提示（`COPY_SYSTEM_PROMPT`，镜号｜分镜标题/时长/画面/旁白/字幕/音效/宣传点），宣传点设计视图与分组，分镜编辑器（`#shotEditor` 含镜号、时长、拍摄地点、分镜标题、出镜人物、宣传点、画面内容、旁白台词、字幕音效）。
- 生成 / 修改定版 / 同步 / 导出全面适配：文案导出 txt/docx/pdf 走文案内容，分镜表 docx（`buildCopyScenesDocxBody`）与 xlsx（`buildCopyScenesSheet`）含分镜标题与宣传点。

### 依赖与校验
- 本仓库同步备份 `libs/` 三个静态解析库（`pdf.min.js`、`pdf.worker.min.js`、`mammoth.browser.min.js`），保证从仓库单独打开时 PDF / Word 导入解析可用；云端 SDK 由 CDN 加载。
- `index.html` 共 673,100 字节 / 9,494 行，相对 v1.5.0 新增 1,718 行、删改 511 行；与线上部署版 sha256 一致。整本生成/修改/定版同步、垃圾桶、日历、批注替换、登录同步 UI 与 390px 移动端均测试通过。

## [v1.5.0] - 2026-12-30

**人物定位自选 / 剧本修改模式与版本号 / 人物表与场景表导出 · 线上部署版**

### 新增 · 人物定位自选
- 人物编辑弹窗新增 `#cf_role` 下拉（主角 `lead` / 配角 `supporting` / 群演 `extra`，新建默认主角），`saveChar` 写入 `data.role = normRole(...)`；新增 `normRole()`、`roleChipHTML()`、`roleSuffix()`、`roleOrderNum()`，兼容中文与英文写法。
- 卡片芯片、详情定位、人物窗口统计（主角 x · 配角 y · 群演 z）、关系弹窗下拉后缀、关系图节点副标题与旧数据归一化均适配；「主角」兜底查找改为严格 `=== 'lead'`，避免误选群演。

### 新增 · 剧本改名、生成/修改模式、定版同步与版本号
- 「剧本输出」更名为「剧本」（小说模式为「小说」），导航、视图标题、首页快捷入口与使用说明同步。
- 剧本界面新增 `#scriptModeSeg` 模式切换（生成模式 / 修改模式）。修改模式隐藏生成/确认按钮，显示 `#revisePanel`：修改级别（小修改 / 较大修改 / 大修改）、修改意见、「按意见修改」「定版」「撤回未定版修改」与状态提示；切场次自动清空意见，无正文时禁用按钮。
- `runRevision` 调 AI 带项目 brief / 场次 / 级别 / 意见 / 现有正文，改动记为「待定版」草稿 `s.revDraft`，不改版本号，可重复修改或撤回；`finalizeRevision` 定版时按级别 `bumpScriptVersion` 递增 `X.Y.Z`（小改 Z+1、较大改 Y+1 且 Z=0、大改 X+1 且 Y=Z=0），累计 `revisionCount`，当前版本记录加 `ver/level/final/opinion`，拦截重复定版；顶栏 `#scriptVerBadge`、版本面板 `#verSummary` 与版本列表显示版本号。
- 定版同步 `syncProjectAfterRevision`：AI 返回 JSON（logline / outline / 场景字段 / 人物含 `isNew` / cast / worlds），合并时已有角色只更新非空字段、新角色按 `normRole` / `normMbti` 建档并按姓名解析 cast、场景仅非空覆盖；无 API 或失败时 `localCastSync` 只补出场人物，结果由 `#revSyncModal` 逐项列出。

### 新增 · 人物表 / 场景表导出（Word .docx + Excel .xlsx）
- 人物窗口与场景编排头部各增导出菜单（`#charExportMenu` / `#sceneExportMenu`），可选 Word / Excel，互斥打开、点外部或 Esc 关闭；小说模式下场景表按钮文案切为「导出章节表」。
- 人物表 Word：横向 A4、统计行、9 列主表（按定位排序，MBTI「无」显示「无（不作性格分类）」），后附逐人「人物小传」条目；场景表 Word：横向 A4、统计行、11 列主表与「人物出场统计」表（小说模式改为章节列）。新增 Word 表格辅助 `docxCellXml/docxTableXml/docxPackage/docxDocXml/docxLandscapeSect`（表头重复、行不拆分、固定列宽）。
- 人物表 Excel：3 个工作表「人物表」（17 列全字段、冻结前 3 行、自动筛选、表头深绿白字、隔行浅底）、「人物关系」（双向去重、标注单向/双向）、「概览」；场景表 Excel：3 个工作表「场景表 / 人物出场 / 统计」。由 `buildXlsxBlob` 手写 OOXML（inlineStr + styles.xml + worksheet），`zipStoreBlob` 支持自定义 mime。

### 校验
- `index.html` 共 586,290 字节 / 8,270 行，相对 v1.4.0 新增 919 行、删改 48 行；与线上部署版一致。四类表格导出经 `textutil` / `openpyxl` 读取核对，版本号序列、修改/撤回/定版/同步流程、人物定位与 390px 移动端布局均验证通过。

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
