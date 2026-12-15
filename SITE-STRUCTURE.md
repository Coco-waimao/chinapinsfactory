# China Pins Factory（CPF）站点结构规划

> 目标：面向 Google 与 AI 搜索场景的 B2B 批发外贸站。纯批发，不做零售。
> 品牌：China Pins Factory，标识缩写 CPF。域名：`chinapinsfactory.com`。
> 报价策略：全站不公开价格，采用国际 B2B 工厂的 Quote only 做法，价格走询价。
> 语言：仅纯英文站，不做中文版。
> 本文件是实施的唯一依据。改结构前先改这里。

---

## 〇、实施状态（2026-10-25 更新）

**18 个页面已全部建成并通过全站校验。** Phase 1-3 完成，Phase 4 待办。

| 页面 | 状态 | 主词 | JSON-LD |
|---|---|---|---|
| index.html | 已重写 | custom lapel pins wholesale | Organization + WebSite + WebPage + ItemList + HowTo + FAQPage |
| products/custom-enamel-pins.html | 已重写 | wholesale custom enamel pins | BreadcrumbList + ItemList + Service×6 + FAQPage |
| products/custom-metal-swag.html | 已重写 | wholesale custom challenge coins | BreadcrumbList + ItemList + Service×7 |
| guides/bulk-order-guide.html | 已建 | bulk order lapel pins | BreadcrumbList + Service + OfferCatalog + FAQPage |
| company/factory.html | 已重写 | china lapel pin factory | BreadcrumbList + Organization + LocalBusiness |
| products/request-a-quote.html | 已重写 | custom lapel pin quote | BreadcrumbList + ContactPage + Service + OfferCatalog |
| blog/index.html | 已建 | 内容中枢 | BreadcrumbList + Blog + ItemList |
| blog/how-to-order-custom-lapel-pins-from-china.html | 已建 | how to order custom lapel pins from china | BreadcrumbList + BlogPosting + FAQPage |
| blog/hard-enamel-vs-soft-enamel-pins.html | 已建 | hard enamel vs soft enamel pins | BreadcrumbList + BlogPosting + FAQPage |
| blog/lapel-pin-sizes-guide.html | 已建 | lapel pin sizes | BreadcrumbList + BlogPosting + FAQPage |
| blog/custom-challenge-coin-sizes-guide.html | 已建 | custom challenge coin sizes | BreadcrumbList + BlogPosting + FAQPage |
| blog/trade-terms-fob-cif-ddp-guide.html | 已建 | FOB vs CIF vs DDP | BreadcrumbList + BlogPosting + FAQPage |
| legal/privacy-policy.html | 已建 | 无 | BreadcrumbList + WebPage |
| products/custom-metal-badges.html | 已建 | custom metal badges | Organization + Service |
| products/samples.html | 已建 | custom lapel pin samples | Organization + Service |
| guides/faq.html | 已建 | lapel pin faq | FAQPage（27 问） |
| company/contact.html | 已建 | contact lapel pin factory | Organization + ContactPage + LocalBusiness |
| 404.html | 已建 | 无 | WebPage（noindex） |
| thank-you.html | 已建 | 无 | WebPage（noindex, nofollow）· 仅表单提交后展示，站内无任何入口链接 |

**校验结果（全部通过）**

- 禁用词扫描零命中：`$[0-9]`、`MOQ`、`price list`、`per piece`、`Free mold on`、`Sedex`、`SMETA`、`aggregateRating`、`aggregateOffer`、`priceSpecification`
- 18/18 页面：Title ≤ 60 字符、Description 140-158 字符、恰好 1 个 H1、全部图片有 alt 与 width/height
- 全部 JSON-LD 可解析；Schema 禁用字段零命中
- canonical ↔ sitemap 双向一致（16 个可索引 URL，404 与 thank-you 不入 sitemap）
- 内链零断链，锚点零失效，图片引用零缺失
- 桌面 1440px 与移动 390px（DPR 2）均无横向溢出，零断图
- Spec Builder 在首页原地提交 Web3Forms，不跳转；规格实时同步到隐藏字段，工艺参数与表单 select 值完全对齐
- Spec Builder 交期矩阵 30 组合全部自洽（数量档位只延长、不缩短工艺交期）

**Phase 4 待办（上线前）**

- [x] 移除主题切换器（DOM、`applySkin` JS、`<head>` 内联脚本，`ink` 变量固化为 `:root`）—— 2026-10-27 完成，连带删除读 `localStorage` 的内联脚本，否则老访客会继续看到 graphite 皮肤 |
- [ ] 替换邮箱、电话、WhatsApp、证书编号为真实信息
- [ ] 确认 8,000 ㎡ / 240 万枚 / 22 CNC / 16 冲压 / 8 压铸 / 24 点胶 / 18 技师为真实数据
- [ ] 确认认证覆盖范围，未覆盖则删除对应声明块
- [ ] 域名 www 与否最终确认（当前全站用 `https://www.chinapinsfactory.com`）
- [ ] 询价表单接后端（Formspree / Cloudflare Worker / 邮件转发）
- [ ] GA4 / Search Console 接入

**新增样式组件**（`assets/css/styles.css` 第 22-26 节）：`.page-hero`、`.stats--dark`、`.article__*`、`.toc`、`.post-meta`、`.author-box`、`.rows__*`、`.timeline__*`、`.callout`、`.bullets`、`.split__*`、`.deflist__*`、`.linkband`。

**页面生成器**：站点的 18 个页面由同一套 chrome 模板生成（head / 公告条 / 页头 / 面包屑 / 页脚 / 浮条 / 移动端吸底条 / 主题切换器），保证风格零漂移。改公共部分时改模板再重跑，或直接改各页 HTML（结构一致，手改同样安全）。

---

## 一、定位与买家

**一句话定位**：中国昆山（江苏）的自有工厂，做定制徽章（lapel pin / enamel pin / metal badge）的批量代工，只接批发单。

**站点主张**（贯穿全站的一句话）：Factory-direct. Wholesale only. Quote on request. 你直接跟工厂谈。

### 1.1 三类买家与站内落点

| 买家 | 他在搜什么 | 他要什么证据 | 站内落点 |
|---|---|---|---|
| 进口分销商 / 批发商 | wholesale custom lapel pins, lapel pin manufacturer | 交期、产能、能否小批量、能否盲发到 ASI/PPAI 仓 | 工厂页 + 批量下单指南 + 询价页 |
| 促销品代理商 / 创意公司 | custom enamel pins bulk, promo pin supplier | 打样速度、起订门槛、能否做小批量、工艺参数 | 品类页 + 规格速配器 + 博客 |
| 终端品牌 / 企业采购 | custom challenge coins, employee recognition pins | 材质工艺、认证、交期 | 工艺目录 + 工厂页 + 博客 |

### 1.2 工厂硬数据基准（全站唯一数据源）

首页、工厂页、品类页、Schema、FAQ 里的每一个数字都必须来自这张表，任何页面出现表外的数字都算错误。

| 项目 | 设定值 |
|---|---|
| 成立年份 | 2009 年（16 年制造经验） |
| 厂房面积 | 8,000 ㎡ |
| 年产能 | 240 万枚 |
| 出口国家 | 40 多个国家 |
| CNC 雕刻机 | 22 台 |
| 液压冲压机 | 16 台（最高压力 200 吨） |
| 锌合金压铸机 | 8 台 |
| 点胶机器人 | 24 台 |
| 手工上色技师 | 18 名 |
| 车间 | 6 大车间：模具 / 冲压压铸 / 抛光 / 电镀 / 上色 / 品控包装 |
| 认证 | ISO 9001:2015、BSCI 社会责任审核、RoHS |
| 常规生产交期 | 7-10 个工作日 |
| 加急交期 | 5 个工作日（可选，需在询价时确认产能窗口） |
| 打样 | 免费 2D/3D CAD 效果图，12 小时内出 |
| 起订量 | 无最低起订量，单枚起可打样 |
| 报价方式 | 逐单询价，页面不公开单价与阶梯价 |

**认证口径**：只保留 ISO 9001:2015、BSCI 社会责任审核、RoHS 三项。Sedex 4-Pillar 与 SMETA 全站不出现。

---

## 二、信息架构

采用**分类目录 URL**，按买家路径分五组，根目录只留系统文件与入口页。

最初（2026-10-24）用的是扁平 URL，18 个页面全堆在根目录。2026-10-25 改为分类目录，理由是文件一多就没法看了，18 个平铺文件和 5 个目录在维护时的差别很大 —— 找一条产品页要在一屏长列表里扫，而目录结构本身就是给维护者看的地图。

改结构时保住了两条原扁平结构的好性质：

1. **静态托管零配置。** 子目录被静态服务器原样映射成 URL 路径，Cloudflare Pages / Netlify / Nginx / 虚拟主机都不用额外配置，GitHub Pages 直接就能跑。
2. **`file://` 双击就能预览，不用起服务。** 站内链接一律用相对路径（`../products/request-a-quote.html`），不写目录形式（`../products/`）—— 浏览器打开 `file://` 目录时显示的是文件列表而不是 `index.html`，写成目录形式会丢掉双击预览。代价是 `blog/index.html` 的对外 URL 仍由 canonical 指向干净的 `/blog/`。

```
/  (index.html)                                   首页 · 工厂定位 + 信任锚 + 规格速配器 + FAQ + RFQ
│
├── products/                                    买什么
│   ├── index.html                               ★ 目录中枢 · 5 条产品线聚合页（对外 URL /products/）
│   ├── custom-enamel-pins.html                  核心品类 · 5 种工艺 + 电镀 + 背扣 + 包装
│   ├── custom-metal-swag.html                   延伸品类 · 挑战币 / 奖牌 / 钥匙扣 / 皮带扣 / 袖扣
│   ├── custom-metal-badges.html                 延伸品类 · 徽章类目（服务徽章 / 盾形 / 机构徽章）
│   ├── materials.html                           ★ 规格页 · 五种基底金属与厚度
│   ├── plating-finishes.html                    ★ 规格页 · 12 种电镀与表面处理
│   ├── backings.html                            ★ 规格页 · 五种背扣与徽章固定方式
│   ├── samples.html                             ★ 打样与原型 · 四类样品 / 成本 / 交期
│   └── request-a-quote.html                     询价页 · 全站唯一转化落地页
│
├── guides/                                      怎么买
│   ├── index.html                               ★ 目录中枢 · 按买家任务分组（对外 URL /guides/）
│   ├── bulk-order-guide.html                    ★ 批量下单指南 · 长尾承接页，无任何金额
│   ├── design-file-specs.html                   ★ 设计文件规范 · 线宽 / 色块 / 字号 / 格式
│   ├── process-comparison.html                  ★ 五工艺对比矩阵 · 同口径横向对比
│   └── faq.html                                 ★ 独立 FAQ · 27 问长尾承接
│
├── company/                                     是不是靠谱
│   ├── index.html                               ★ 目录中枢 · 工厂 / 联系 / 样品（对外 URL /company/）
│   ├── factory.html                             工厂与品控 · E-E-A-T 信任页
│   └── contact.html                             ★ 联系页 · 联系方式 / 工厂档案 / 联系表单
│
├── blog/                                        知识
│   ├── index.html                               ★ 内容中枢 · 文章索引（对外 URL /blog/）
│   ├── how-to-order-custom-lapel-pins-from-china.html   长尾 · 采购流程
│   ├── hard-enamel-vs-soft-enamel-pins.html             长尾 · 工艺对比
│   ├── lapel-pin-sizes-guide.html                      长尾 · 尺寸规格
│   └── custom-challenge-coin-sizes-guide.html           长尾 · 挑战币规格
│
├── legal/
│   └── privacy-policy.html                      ★ 信任与合规
│
├── 404.html                                     ★ 兜底页
└── thank-you.html                               ◦ 表单提交后展示 · 不挂链接、不进 sitemap
```

**最终 26 个页面**（原 5 + 新增 21）。文件名相对旧版的三处变化：

| 旧文件名 | 新文件名 | 变化原因 |
|---|---|---|
| `bulk-pricing.html` | `guides/bulk-order-guide.html` | 页面不再承载价格表，改为批量下单流程与贸易条款指南 |
| `blog-lapel-pin-sizes-and-pricing-guide.html` | `blog/lapel-pin-sizes-guide.html` | 去掉价格字眼，主词收敛到 lapel pin sizes |
| `blog-custom-challenge-coin-sizes-and-price-guide.html` | `blog/custom-challenge-coin-sizes-guide.html` | 去掉价格字眼，主词收敛到 custom challenge coin sizes |

### 2.0.1 2026-10-25 目录重构的旧 URL 映射

重构后旧地址全部失效。`404.html` 内置了旧路径 → 新路径的跳转表，命中即自动跳走；真正的 301 需要在 Cloudflare 侧配 Bulk Redirect（规则表见 `README.md`）。完整对照：

| 旧路径 | 新路径 |
|---|---|
| `/wholesale-custom-pins.html` | `/products/custom-enamel-pins.html` |
| `/custom-metal-swag.html` | `/products/custom-metal-swag.html` |
| `/custom-metal-badges.html` | `/products/custom-metal-badges.html` |
| `/samples.html` | `/products/samples.html` |
| `/wholesale-quote.html` | `/products/request-a-quote.html` |
| `/bulk-order-guide.html` | `/guides/bulk-order-guide.html` |
| `/faq.html` | `/guides/faq.html` |
| `/china-pin-factory.html` | `/company/factory.html` |
| `/contact.html` | `/company/contact.html` |
| `/blog.html` | `/blog/` |
| `/blog-how-to-order-custom-lapel-pins-from-china.html` | `/blog/how-to-order-custom-lapel-pins-from-china.html` |
| `/blog-hard-enamel-vs-soft-enamel-pins.html` | `/blog/hard-enamel-vs-soft-enamel-pins.html` |
| `/blog-lapel-pin-sizes-guide.html` | `/blog/lapel-pin-sizes-guide.html` |
| `/blog-custom-challenge-coin-sizes-guide.html` | `/blog/custom-challenge-coin-sizes-guide.html` |
| `/privacy-policy.html` | `/legal/privacy-policy.html` |

### 2.0.2 2026-10-25 子页 hero 改为单栏居中

**改动前的问题**：`.page-hero h1` 上有 `max-width: 20ch`。`ch` 是"0"字符的宽度，h1 字号在 1440px 视口下是 49.6px，20ch 只有 668px——这是给窄栏设计的行宽约束，却被套在了 1232px 宽的容器上。后果有两个：标题被强行折行（"Notes from the workshop floor" 733px 放不下，"floor" 孤零零掉到第二行），加上 `.lede` 的 68ch = 741px，容器右边界 1336px 处**空出 491px，占可用宽度的 40%**。`.page-hero::after` 的网格纹理又用 `mask-image: radial-gradient(70% 70% at 20% 40%)` 锚在左侧 20%，往右直接淡出，所以右半边连纹理都没有，只剩背景上那一小块金色辉光。

**改成什么**：子页 hero 改为**单栏居中**。

- `.page-hero .container` 加 `text-align: center`；h1 改 `max-width: 25ch`（≈805px），`margin: 0 auto`，加 `text-wrap: balance`。
- 段落 `max-width: 68ch` 居中 + `text-wrap: pretty`；`.hero__actions`、`.post-meta` 改 `justify-content: center`。
- 背景辉光从 `at 88% 8%` 移到 `at 50% 0%`，网格纹理的 mask 锚点从 `20% 40%` 移到 `50% 36%`，左右对称。

**为什么不加右栏图片**：首页 hero 已经是"左文 + 右侧出血图"的两栏结构（`.hero__media` 绝对定位占 48%），子页是纯文字页，硬塞一张图会与首页抢戏，也会让子页的转化路径（标题→导语→按钮）被视觉噪音打断。单栏居中是"一句话抬头"的正确形态：左右留白对称，看起来是刻意的版式而不是没排满。

**首页保持不变**：`index.html` 的 `.hero` 仍是左文 + 右图的两栏。首页是形象页，子页是陈述页，两者形态不同是合理的区分。

### 2.0.3 2026-10-25 统计条与 404 页的两个修复

**统计条对齐**：`.stats` 是 5 列网格，1440px 下每格内容区只有 197px，而 `.stat__num` 是 36.8px 的展示数字。实测 `7 to 10 business days` 宽 354px，必然折成 3 行，标签比其他格子低 73px，一排数字参差不齐。

- **文案拆分**：把"单位"从数字挪到标签。`7 to 10 business days` → 数字 `7 to 10` + 标签 `Business days, standard production lead time`；`5 business days` → 数字 `5 days` + 标签 `Business days, rush option where a window allows`；`20 to 60 mm` → `20–60 mm`。事实不变，全站两种交期写法也统一了（原先 24 处写 "7 to 10 business days"、2 处写 "7 to 10 days"）。
- **组件改法**：分隔线不再用 `gap: 1px` + 容器底色，改成每个单元格的 `box-shadow: inset -1px -1px 0`。这样当列数除不尽条目数时（平板 3 列放 5 条），剩下的空格子会和格子底色融为一体，而不是露出一块灰底。
- **断点**：≤860px 统计条改 3 列（原先是 5 列，数字会被挤到折行）；≤640px 保持 2 列并把单元格内边距从 `30px 24px` 收到 `24px 14px`。

**404 页在 `file://` 下丢样式**：`404.html` 里有一段脚本，在页面被请求到子路径时把相对引用改写成站点根绝对路径。原来的守卫是 `window.location.origin !== 'null'`，但 Chrome 在 `file://` 下返回的是字符串 `"file://"` 而不是 `"null"`，守卫失效，脚本把样式表改写成了 `/assets/css/styles.css`，Windows 上被解析到磁盘根 `C:/assets/...`，整页裸奔。改成按 `location.protocol` 判断协议，并算出真正的 ROOT（`file://` 下取 404.html 所在目录），同时给 `absolute()` 加了 `file:` 前缀和幂等判断，避免二次改写时重复套 ROOT。

**头部在 861–1024px 区间溢出**：全宽导航（当时 6 项）+ wordmark + 头部按钮在 900px 视口下需要 990px，超出 115px，"Get a Quote" 按钮被推出屏幕右缘，产生横向滚动条。最初加了 `max-width: 1024px` 断点隐藏 `.header__cta`，并把导航间距从 26px 收到 16px、字号从 .92rem 收到 .85rem。

2026-10-27 导航项由 6 项减为 5 项（删除与 CTA 重复的 `Request a Quote`）后释放约 143px，隐藏断点相应放宽到 `max-width: 1000px`，1001px 起 CTA 单行完整可见。

### 2.0.4 响应式不变量（改版时的验收线）

以下三条是 2026-10-25 实测 360–1920px 全区间后固化的验收标准，改样式时不要破坏：

1. **统计数字必须单行。** `.stats` 在 ≥1101px 是 5 列，每格内容区只有 198px，`.stat__num` 是 36.8px 的展示数字。数字文本必须控制在 180px 以内（约 12 个窄字符），否则标签会被顶得比邻居低 73px。单位放到标签里（`7 to 10` + `Business days, standard production`）。
2. **hero 标题的比例稳定。** h1 用 `max-width: 25ch`，ch 随字号缩放，所以在 1440px 占列宽 65%、900px 占 71%、手机占 91%——随视口收放但始终居中，不会出现"某档宽度特别空"。
3. **任何断点都不能产生横向滚动条。** 用 `document.documentElement.scrollWidth - clientWidth` 判定。表格的 `min-width: 640px` 在 `.table-wrap` 里是安全的滚动容器，不算溢出。
4. **页头询价按钮的下断点是 880px，隐藏时必须保留占位。** 2026-10-27 实测：三个 caret 全部显示（触屏指针，hover 不存在）时，字标、导航、按钮三者在 871px 以上仍能并排不重叠，所以按钮可以一直显示到 880px。但隐藏时不能用 `display: none`，只能用 `visibility: hidden`：一旦按钮彻底离开布局，`justify-content: space-between` 会把导航推到视口右缘，230px 宽的 Guides 下拉面板就会超出屏幕 1px，整页出现横向滚动。改导航结构后重跑 `python scripts/nav_responsive.py`，它会同时验这三条。

### 2.0.5 导航三层结构与下拉分组（2026-10-27 定案）

**三层各司其职，不重复。**

| 层 | 装什么 | 当前内容 |
|---|---|---|
| 导航 | 买家意图直达 | 4 个顶级项 + 10 个二级项 |
| 面包屑 | 目录层级 | `Home / 目录 / 当前页` |
| 页脚 | 平铺实用链接 | 28 页完全一致，无目录项 |

**导航结构**

```
导航        Products            Guides                 Our Factory      Journal
            4 个二级项          4 个二级项             2 个二级项         平铺，无二级
            ├ Custom enamel pins        ├ How to order in bulk from China
            ├ Challenge coins, medals and swag  ├ Design file specifications
            ├ Custom metal badges       ├ Five processes, side by side
            └ Samples and prototyping    └ Frequently asked questions
                                         ├ Our factory and quality control
                                         └ Contact our export desk
```

**四条定案规则**

1. **顶级项是意图，不是目录。** 三个下拉组的父项本身就是通往目录中枢的真实 `<a>`（`products/index.html` / `guides/index.html` / `company/index.html`），所以脚本不运行时二级页面照样可达，父项链接不空。
2. **Journal 保持平铺。** 入口层稳态不增长：每加一篇新文章就往导航里加一项，导航会退化成文章列表。文章级入口由 `blog/index.html` 聚合页承担，导航只留一个指向聚合页的入口。
3. **二级项不进页脚。** 目录层级只出现在面包屑里。页脚三列装的是具体工艺与杂项链接，塞进目录节点会打乱层级。
4. **不重复同一功能的入口。** 导航项与紧邻的 CTA 按钮都指向 `request-a-quote.html` 就是重复。询价入口全站只有页头 `Get a Quote` 按钮、移动端吸底条与各页语境 CTA 三类。

**当前项标记规则**

- 目录组里的任意页面（hub 或二级项）→ 该组 `<li>` 加 `is-active`
- 当前页恰好是 hub → 父 `<a>` 加 `aria-current="page"`
- 当前页是某个二级项 → 该 sublink 加 `aria-current="page"`
- 全页 `is-active` 至多 1 个、`aria-current` 至多 1 个（`scripts/check.py` 强制）

**降级与无障碍**

- 父项是真链接，`<button class="nav__caret">` 只负责展开，`aria-expanded` 与展开状态同步
- 桌面端 `hover` / `focus-within` / `.is-open` 三态叠加，`:focus-within` 保证纯键盘 Tab 也能展开
- 移动端（≤860px）导航变竖排抽屉，下拉降级为手风琴。**这是本次改造最大的回归风险点**：hover 在触屏上不存在，触屏用户会一次性丢掉全部 10 个二级入口
- `Esc` 关闭当前组并把焦点还给 caret，焦点离开导航区自动收起

### 2.0 Thank You 页的规则

`thank-you.html` 是全站唯一一个"没有人会主动点进去"的页面，它只为表单提交后的落地展示服务。三条硬规则：

1. **站内没有任何链接指向它。** 全站 `<a href="thank-you.html">` 数量恒为 0，导航、页脚、内容区都不出现它。它只由 `assets/js/main.js` 在提交成功后用 `window.location.href` 程序化跳转进入。
2. **不进 sitemap，`noindex, nofollow`。** 它没有可索引价值，也不该稀释站点的页面信号。canonical 指向自身即可。
3. **只做一件事。** 确认已收到、说明下一步（12 小时内出图与报价）、给出紧急联系方式、给出少量出站链接让人继续逛。不放导航、不放页脚之外的入口、不做二次转化。

四个表单（首页 RFQ、Spec Builder、询价页、联系页）提交成功后统一跳到这里，失败时留在原地报错。

### 2.1 页面角色表

| 页面 | 页面职责 | 主关键词 | 转化目标 |
|---|---|---|---|
| index.html | 回答"这厂靠谱吗、卖什么、能做什么规格" | custom lapel pins wholesale | 跳批量下单指南 / 询价页 |
| products/custom-enamel-pins.html | 工艺选型与规格决策 | wholesale custom enamel pins | 跳询价页 |
| products/custom-metal-swag.html | 承接徽章之外的金属品类 | wholesale custom challenge coins | 跳询价页 |
| guides/bulk-order-guide.html | 教买家怎么批量下单、怎么谈贸易条款 | bulk order lapel pins | 跳询价页 |
| company/factory.html | 证明是工厂不是贸易商 | china lapel pin factory | 跳询价页 |
| products/request-a-quote.html | 收表单 | custom lapel pin quote | 表单提交 |
| blog/index.html + 4 篇 | 吃信息型长尾，建主题集群 | how to order lapel pins from china 等 | 跳品类页 / 批量下单指南 / 询价页 |
| products/custom-metal-badges.html | 承接徽章类目的独立采购意图 | custom metal badges | 跳询价页 |
| products/samples.html | 讲清打样流程，化解"先买样品"的顾虑 | custom lapel pin samples | 跳询价页 |
| products/materials.html | 讲清基底金属如何决定线宽下限与可选工艺 | lapel pin base metals | 跳品类页 / 询价页 |
| products/plating-finishes.html | 列出 12 种电镀与表面处理，解释旧色工艺原理 | enamel pin plating finishes | 跳询价页 / 样品页 |
| products/backings.html | 讲清五种背扣与徽章固定方式 | lapel pin backings | 跳询价页 / 样品页 |
| guides/faq.html | 27 问承接疑问型长尾 | lapel pin faq | 跳品类页 / 询价页 |
| company/contact.html | 联系方式与工厂档案，补 E-E-A-T 信任 | contact lapel pin factory | 跳询价页 |
| legal/privacy-policy.html | 合规与信任 | 无 | 无 |
| 404.html | 留住误入流量 | 无 | 跳首页 |

### 2.2 guides/bulk-order-guide.html 内容大纲

长尾 SEO 价值来自真实的采购流程知识，页面不出现任何金额、单价、阶梯价、"起订量"门槛。

1. 为什么工厂要先问数量与用途（数量区间如何影响排期与工艺选择）
2. 数量档位与生产排期的关系（档位区间表，列出对交期、包装、打样安排的影响，不写金额）
3. 从草图到出货的完整流程（草图 / 2D-3D CAD 效果图 12 小时 / 确认开模 / 打样 / 确认色稿 / 大货 / 检验 / 包装 / 出货）
4. 打样与开模流程（模具类型、修改次数、免费效果图范围）
5. 包装选项（单枚吸塑、背卡、胶头袋、礼盒、贴牌分装）
6. 付款方式与节点（定金 / 尾款节点、常见结算方式）
7. 贸易条款：FOB / CIF / DDP 的适用场景与买家责任
8. 关税与进口注意事项（HTS 编码由买家确认、进口商身份、申报责任）
9. 常见下单问题（FAQ，覆盖设计文件格式、数量灵活度、样品与量产一致性、交期变更）

---

## 三、关键词地图（防内耗）

规则：**一个页面一个主词**，主词不重复；支撑词允许交叉，但主词必须唯一。

| 主词 | 页面 | 支撑词（该页可覆盖） |
|---|---|---|
| custom lapel pins wholesale | index.html | lapel pin manufacturer, bulk enamel pins, enamel pin supplier |
| wholesale custom enamel pins | products/custom-enamel-pins.html | hard enamel pin, soft enamel pin, die struck pin |
| wholesale custom challenge coins | products/custom-metal-swag.html | custom medals, metal keychains, belt buckles |
| bulk order lapel pins | guides/bulk-order-guide.html | how to order in bulk, bulk lapel pin order process, bulk pin order guide |
| china lapel pin factory | company/factory.html | OEM lapel pin manufacturer, factory direct pins, custom pin manufacturer china |
| custom lapel pin quote | products/request-a-quote.html | get lapel pin quote, lapel pin supplier quote, request pin quote |
| how to order custom lapel pins from china | blog/how-to-order-custom-lapel-pins-from-china.html | import lapel pins, China pin supplier, sourcing pins from china |
| hard enamel vs soft enamel pins | blog/hard-enamel-vs-soft-enamel-pins.html | cloisonne vs soft enamel, enamel finish comparison |
| lapel pin sizes | blog/lapel-pin-sizes-guide.html | lapel pin size chart, lapel pin dimensions |
| custom challenge coin sizes | blog/custom-challenge-coin-sizes-guide.html | challenge coin diameter chart, coin thickness |
| custom metal badges | products/custom-metal-badges.html | service badges, shield badges, organisation badges |
| custom lapel pin samples | products/samples.html | lapel pin sample order, prototype sample, sample kit finishes |
| lapel pin faq | guides/faq.html | enamel pin questions, custom pin minimum order, pin lead time |
| contact lapel pin factory | company/contact.html | contact china pin supplier, kunshan pin factory contact |
| lapel pin base metals | products/materials.html | brass lapel pin, zinc alloy pin, stainless steel lapel pin, enamel pin metal gauge |
| enamel pin plating finishes | products/plating-finishes.html | gold plating for lapel pins, antique gold finish, black nickel plating, matte ruthenium |
| lapel pin backings | products/backings.html | butterfly clutch pin, safety pin back, screw back lapel pin, magnetic pin back |

四篇文章互相不抢词，每篇都往品类页、批量下单指南与询价页导流。

**关键词层面的取舍**：主动放弃 pricing、price list、cost、how much 这一类词的落地页，把它们降级为询价页与批量下单指南里的支撑语义，页面照常能被相关词命中，但不做专门的比价型落地页。

---

## 四、内链枢纽

```
                          index.html
        ┌───────────┼───────────┬────────────┐
        ▼           ▼           ▼            ▼
   品类页       金属周边页   批量下单指南    工厂页
   products/    products/    guides/       company/
        │           │           │            │
        └───────────┴─────┬─────┘            │
                          ▼                  │
                     blog/index.html        │
                          │                  │
              文章 ×4 ─────┴──────────────────┘
             （每篇 → 品类页 / 批量下单指南 / 询价页，3 条内链起步）

                  products/request-a-quote.html
                 （全站唯一转化落地页，被以上所有节点指向）
```

规则：

1. 每页页头导航固定 5 个链接（品类页 / 金属周边页 / 批量下单指南 / 工厂页 / 博客），保证任意两页之间 ≤2 跳。询价入口由页头 CTA 按钮与移动端吸底条承担，不占导航项。
2. 文章正文里出现的品类词必须链到对应品类页，**不做锚文本堆砌**，用自然句做锚。
3. 面包屑只在子页出现，首页不出现（首页本身就是根）。
4. 批量下单指南是第二强承接页，至少被首页、文章、品类页各链一次。
5. 每页页脚固定"批量下单指南 + 询价"双 CTA，链接到 `guides/bulk-order-guide.html` 与 `products/request-a-quote.html`。

---

## 五、每页 head 模板

所有页面统一这套结构，变量部分替换即可：

```html
<meta name="description" content="…">            <!-- 140-158 字符 -->
<link rel="canonical" href="https://chinapinsfactory.com/…">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta property="og:type" content="website">
<meta property="og:site_name" content="China Pins Factory">
<meta property="og:url" content="https://chinapinsfactory.com/…">
<meta property="og:image" content="https://chinapinsfactory.com/assets/images/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" hreflang="en" href="https://chinapinsfactory.com/…">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
```

**规则**

- Title ≤ 60 字符，主词靠前，结尾不硬塞品牌名。
- Description 140-158 字符，带一个具体数字（来自 1.2 数据表）和一个差异化承诺。
- **删掉 `meta keywords`**（Google 2009 年起不读，留着显得不专业）。
- canonical 必须是绝对 URL，且与 sitemap 完全一致。
- 每页一个 H1，H2 分区，H3 细分，不跳级。
- 单语言站，只留 `hreflang="en"`，不写 `zh-cn`，不做多语言互指。

---

## 六、结构化数据矩阵

| 页面 | Schema 类型 |
|---|---|
| index.html | `Organization` + `WebSite` + `WebPage` + `ItemList` + `FAQPage` + `HowTo`（下单流程） |
| products/custom-enamel-pins.html | `BreadcrumbList` + `ItemList` + `Service` × 6（1 个页面级 + 5 个工艺段，只写材质、尺寸、工艺属性） |
| products/custom-metal-swag.html | `BreadcrumbList` + `ItemList` + `Service` × 7（1 个页面级 + 6 个品类段，只写材质、尺寸、工艺属性） |
| guides/bulk-order-guide.html | `BreadcrumbList` + `Service` + `OfferCatalog`（catalog 只列服务项目，不带金额） |
| company/factory.html | `BreadcrumbList` + `Organization` + `LocalBusiness`（geo 坐标） |
| products/request-a-quote.html | `BreadcrumbList` + `ContactPage` + `Service` + `OfferCatalog`（服务项，无金额） |
| blog/index.html | `BreadcrumbList` + `Blog` + `ItemList` |
| 文章页 | `BlogPosting` + `BreadcrumbList` + `FAQPage`（有 FAQ 段落的文章） |
| legal/privacy-policy.html | `WebPage` + `BreadcrumbList` |
| 404.html | `WebPage` + `noindex` |

**为什么用 `Service` 而不是 `Product`**（2026-10-26 修正）：

Search Console 报过一条严重错误「应指定 offers、review 或 aggregateRating」。根因是这两个页面各有 5 个和 6 个 `Product` 节点，而它们描述的是**工艺板块**（hard enamel、die struck、challenge coins……），不是可直接下单的商品条目，所以既没有 `offers` 也没有 `review`。

本站**不公布价格、不采集评价**，编造 `offers` 或 `aggregateRating` 属于虚假标注，处罚比缺属性更重，还会和页面正文自相矛盾。Google 对此的官方口径是：无效标记只影响对应富媒体结果的资格，不影响页面收录；不适用商品摘要时应移除 `Product` 标记。

因此这 11 个节点改为 `Service`——这才是它们的实际语义（按图生产的代工服务），也跟 `guides/bulk-order-guide.html` 里对同样五种工艺用 `Service` 的写法一致。属性映射：

| 原 `Product` 属性 | 改为 | 说明 |
|---|---|---|
| `@type: Product` | `@type: Service` | |
| `manufacturer` | `provider` | Service 的规范属性名 |
| `category` | `serviceType` | Service 的规范属性名 |
| `material` | 并入 `additionalProperty` | Service 无此属性，不丢弃而是转成 `PropertyValue` |
| — | 新增 `areaServed` | "Worldwide"，页面可如实声明 |
| — | 新增 `url` | 指向页内锚点，与 `@id` 一致 |

`name` / `description` / `image` / `brand` / `additionalProperty` 原样保留，所有 `@id` 仍指向同一页面的同一锚点，指向这些板块的站内链接不受影响。

**不变量**：全站不得出现 `Product` / `Offer` / `AggregateOffer` / `Review` 节点——除非站内真的开始公开价格或采集到真实评价。到那时才引入 `Product` + `offers`（价格须与页面可见文字完全一致）或 `aggregateRating`（须是页面上可见的真实评分）。

**OfferCatalog 的正确用法**（替代被删掉的价格表）：

```json
{
  "@context": "https://schema.org",
  "@type": "OfferCatalog",
  "name": "China Pins Factory custom lapel pin services",
  "itemListElement": [
    { "@type": "OfferCatalog", "name": "Craft services",
      "itemListElement": [
        { "@type": "Service", "name": "Hard enamel pin production" },
        { "@type": "Service", "name": "Soft enamel pin production" },
        { "@type": "Service", "name": "Die struck pin production" },
        { "@type": "Service", "name": "3D die cast pin production" },
        { "@type": "Service", "name": "Offset printed pin production" }
      ] },
    { "@type": "OfferCatalog", "name": "Tooling services",
      "itemListElement": [
        { "@type": "Service", "name": "Custom 2D and 3D CAD artwork" },
        { "@type": "Service", "name": "Steel die engraving" }
      ] },
    { "@type": "OfferCatalog", "name": "Sampling services",
      "itemListElement": [
        { "@type": "Service", "name": "Single piece sample production" },
        { "@type": "Service", "name": "Pre-production sample approval" }
      ] },
    { "@type": "OfferCatalog", "name": "Packaging services",
      "itemListElement": [
        { "@type": "Service", "name": "Backing card packing" },
        { "@type": "Service", "name": "Custom gift box packing" }
      ] }
  ]
}
```

**四条硬规矩**

1. Schema 里写的任何数字，必须在页面上肉眼可见。工厂面积、设备台数、交期、产能全部对得上 1.2 表。FAQ 同理，FAQ 里的答案必须在页面正文里逐条出现。
2. **禁止任何价格类字段**：`offers`、`priceSpecification`、`AggregateOffer`、`priceRange`、带金额的 `Offer` 一律不写。报价入口统一用 `Service` 加 `url` 指向询价页。
3. **不写 `aggregateRating`**。原站 `4.9 / 428 条评价` 配三条编造人名的证言，这是 Google 虚假评价政策的红线，真实商家有被人工处罚和降权的风险。
4. 证言改成不带虚构人名的「行业结果卡」（客群类型 + 地区 + 达成结果），真实评价等客户授权后自行填写。

---

## 七、图片资产与 alt 映射

30 张内容图已生成在 `raw-images/`（原始 PNG，含水印），压缩产物在 `assets/images/`（.webp + .jpg 双格式），另有 1 张 og-cover 社交分享图。

**命名规范**：语义化英文小写连字符，与槽位一一对应。alt 文本里不出现价格、单价、起订量类措辞。

| 文件名 | 用途 | alt 文本（最终稿） |
|---|---|---|
| hero-enamel-pins | 首页主视觉 | Wholesale custom hard enamel and soft enamel lapel pins with polished gold plating, produced in bulk at our China factory |
| pin-hard-enamel | 首页卡片 | Custom hard enamel lapel pin wholesale with flat glossy enamel fill flush to raised gold metal lines |
| pin-soft-enamel | 首页卡片 | Wholesale soft enamel lapel pin with recessed Pantone colour fill and raised black nickel border |
| pin-die-struck | 首页卡片 | Die struck all-metal antique brass lapel pin with sandblasted recess and polished relief |
| pin-3d-die-cast | 首页卡片 | 3D die cast zinc alloy lapel pin with multi-level relief and internal cutouts |
| pin-offset-printed | 首页卡片 | Offset printed lapel pin with full colour CMYK artwork under a clear epoxy dome |
| pin-glitter-glow | 首页卡片 | Wholesale trading lapel pins in glitter, glow-in-the-dark and stained glass enamel finishes |
| swag-challenge-coins | 首页卡片 | Wholesale custom challenge coins with dual-sided 3D relief and diamond-cut edges |
| swag-medals | 首页卡片 | Custom finisher medals with full colour sublimated neck ribbons, wholesale production |
| swag-keychains | 首页卡片 | Wholesale custom metal keychains including enamel, bottle opener and leather fob styles |
| swag-cufflinks-buckles | 首页卡片 | Custom wholesale cufflinks, tie bars and cast zinc alloy belt buckles |
| detail-hard-enamel-macro | 工艺页 | Macro view of a hard enamel lapel pin showing enamel polished flush with raised gold borders |
| detail-soft-enamel-recess | 工艺页 | Close-up of soft enamel recessed into the cavities of a custom lapel pin |
| detail-die-struck-antique | 工艺页 | Antique brass die struck lapel pin showing contrast between polished relief and matte recess |
| detail-3d-die-cast-mechanism | 工艺页 | 3D die cast lapel pin with working spinner mechanism and cast internal cutouts |
| detail-offset-print-epoxy | 工艺页 | Offset printed lapel pin sealed under a clear non-yellowing epoxy resin dome |
| detail-plating-finishes | 工艺页 | Twelve custom lapel pin electroplating finishes including 24K gold, black nickel and rose gold |
| detail-pin-backings | 工艺页 | Lapel pin backings including brass butterfly clutch, rubber PVC cap and locking clutch |
| detail-retail-packaging | 工艺页 | Wholesale lapel pin retail packaging with backing cards, header bags and gift boxes |
| factory-cnc-mold | 工厂页 | CNC engraving machine cutting a precision steel die for custom lapel pins |
| factory-stamping-diecast | 工厂页 | Hydraulic stamping press and zinc alloy die casting machines producing lapel pin blanks |
| factory-polishing | 工厂页 | Polishing workshop with metal lapel pins tumbled to a mirror finish |
| factory-electroplating | 工厂页 | Electroplating line with racks of lapel pin blanks entering a plating tank |
| factory-enamel-dispensing | 工厂页 | Robotic enamel dispensing machine filling Pantone colour into lapel pin cavities |
| factory-qc-inspection | 工厂页 | Quality control inspector checking lapel pins under a daylight magnifier with XRF tester |
| sample-kit-finishes | 询价页 | Free distributor sample kit showing twelve custom lapel pin plating finishes |
| blog-ordering-workflow | 博客 | Artwork, CAD proof and packed cartons showing the custom lapel pin order workflow |
| blog-enamel-comparison | 博客 | Hard enamel and soft enamel lapel pins side by side showing the difference in finish |
| blog-pin-sizes | 博客 | Six custom lapel pins arranged from 0.75 inch to 2 inch diameter beside a steel ruler |
| blog-coin-guide | 博客 | Custom challenge coins in four diameters with 3D relief and diamond-cut edges |
| og-cover | 社交分享 | China Pins Factory wholesale custom lapel pin manufacturing, factory direct |

**技术要求**

- 全部输出 WebP + JPG 双格式，用 `<picture>` 交付，WebP 优先。

```html
<picture>
  <source srcset="/assets/images/hero-enamel-pins.webp" type="image/webp">
  <img src="/assets/images/hero-enamel-pins.jpg"
       alt="Wholesale custom hard enamel and soft enamel lapel pins with polished gold plating, produced in bulk at our China factory"
       width="1200" height="630" fetchpriority="high" decoding="async">
</picture>
```

- 首屏 hero 用 `fetchpriority="high"`，其余全部 `loading="lazy" decoding="async"`。
- 每张图写死 `width` / `height` 属性，杜绝 CLS。
- CSS 统一 `aspect-ratio` + `object-fit: cover`，源图比例不同也不会变形。
- 全部图片走绝对路径 `/assets/images/…`，与 canonical 域名一致。
- WebP 全部 < 250KB。

---

## 八、转化组件

| 组件 | 位置 | 说明 |
|---|---|---|
| 顶部公告条 | 全站 | 6 个短标签：Wholesale only（徽章）· 12H Free Proof · 24/7 Customer Support · No Minimum Qty · Factory Direct · Global Shipping。徽章后 5 条用金色圆点分隔。**响应式不变量**：公告条恒为单行 44px；≤1150px 隐藏右侧联系方式（邮箱与电话在每页页脚和移动端吸底条都有），≤900px 左区改为横向滚动并加右端渐隐，绝不换行堆叠 |
| 页头询价 CTA | 页头右侧 | 所有页面固定 |
| 浮动咨询条 | 右下角 | WhatsApp + 邮件，桌面端常驻 |
| 移动端吸底条 | 底部 | WhatsApp / 邮件 / 询价三按钮，中国出口站标配 |
| 规格速配器 Spec Builder | index.html | 选工艺 × 尺寸 × 数量，输出推荐交期 / 开模费是否免除 / 建议包装 / 工艺说明 / 预计生产排期，全站零金额输出，卡片底部内嵌询价表单，提交后原地返回结果，不跳转页面 |
| 数量档位与排期表 | guides/bulk-order-guide.html | 数量区间对应的排期影响、包装建议、打样安排，无金额 |
| RFQ 表单 | products/request-a-quote.html | 10 个字段（必填 5 + 选填 5），带成功态 |
| 主题切换器 | index.html 右下角 | 仅评审期启用，上线前移除 |

### 8.1 规格速配器（Spec Builder）

替代原来的价格计算器。输入三项，输出五项决策信息，输出区永远不出现金额。

**输入**：工艺（hard enamel / soft enamel / die struck / 3D die cast / offset printed）、尺寸（inch 或 mm）、数量（件）。

**输出字段**

| 字段 | 规则 |
|---|---|
| 推荐交期 | 常规 7-10 个工作日；数量落在小批量区间时提示可加急 5 个工作日 |
| 开模费用是否免除 | 给出"免除"或"计入本次询价"的结论与理由说明，具体判定门槛以当次询价确认为准，页面不写死数量门槛 |
| 建议包装 | 按数量区间给单枚吸塑 / 卡纸 / 礼盒 / 贴牌分装 |
| 工艺说明 | 该工艺的成型方式、常见尺寸区间、耐久特性 |
| 预计生产排期 | 打样确认 → 开模 → 大货 → 检验 → 包装的时间段 |

**提交询价（原地，不跳转）**：卡片底部内嵌 Web3Forms 表单 —— 姓名、邮箱、公司三个可见字段，加工艺、尺寸、数量、表面处理、留言五个隐藏字段。点击 "Send this spec for a quote" 不离开当前页面，fetch 提交到 `https://api.web3forms.com/submit`，成功与失败都在原地提示。提交成功后 `form.reset()` 会清空隐藏字段，由 `renderSpec()` 重新写回当前规格，重复提交不丢规格。需要更长说明（预算、交期）时，卡片底部保留 "Open the full quote form" 入口跳到 `products/request-a-quote.html`。

**Query 预填仍保留**：`products/custom-enamel-pins.html` 等产品页继续用 `products/request-a-quote.html?process=...&size=...&qty=...&finish=...` 直接跳询价页并自动预填，首页不再走这条链路。

### 8.2 RFQ 表单字段（bulk 询价页）

| 字段 | 必填 | 说明 |
|---|---|---|
| 工艺类型 | 是 | 单选，五个工艺 |
| 数量 | 是 | 数字，不设下限校验 |
| 尺寸 | 是 | 英寸或毫米 |
| 联系方式（邮箱或 WhatsApp） | 是 | 唯一强制的联系方式 |
| 公司名 | 否 | 用于识别客户类型 |
| 电镀 / 表面处理 | 否 | 12 种电镀选项 |
| 目标价位区间 | 否 | 仅用于加速核价，不作为报价依据 |
| 期望交期 | 否 | 常规或加急 |
| 收货国家 / 港口 | 否 | 影响贸易条款建议 |
| 设计文件上传 | 否 | 支持 AI / EPS / PDF / PNG |

必填只有 5 项，配合 1 个工作日内回报价的承诺，构成"无公开价格"策略的转化补偿。

---

## 九、"无公开价格"策略：利弊与执行要点

### 9.1 好处

1. **避开价格战**。价格一旦公开，谈判空间被压缩到最低，只能拼成本。隐藏单价后，议价权留在工厂侧，可按工艺复杂度、数量、交期、目的地、包装逐单核算。
2. **询价成为强转化动作**。页面浏览是弱信号，提交表单是强信号。没有价格表，访客只有一条通往转化的路，落地页的转化结构更干净。
3. **防止单一页被抄走价格表**。竞品能抄页面结构，抄不走按你的实际产能核算出来的报价逻辑与配比。
4. **符合进口商预期**。B2B 进口商习惯"send details, get quote"，页面不挂价在采购圈层属于常规做法，不构成信任障碍，前提是信任模块足够强。

### 9.2 风险

1. **买家无法自筛量级**，多一轮沟通才能确认，转化周期变长，部分小买家会直接跳出。
2. **少一批 pricing 类落地页**，依赖 pricing、cost 词的搜索流量承接变弱，泛流量占比下降。
3. **缺少价格锚点时**，页面可信度完全依赖信任模块（设备、产能、认证、交期、样品）是否足够硬。
4. **销售侧压力上升**，询盘质量参差，同一份配置可能被反复问价。

### 9.3 补偿动作

1. 把交期、产能、工艺参数、免费打样、响应速度做成显性卖点，写进首屏、工厂页、FAQ 首条。
2. 在 FAQ 里明确说明为什么不挂价，位置放在报价相关问题附近，给出可验证的替代信息清单。
3. 询价表单控制在 5 个必填字段以内，提交后 1 个工作日内回报价，页面写明这个承诺。
4. 规格速配器承接原本价格计算器的决策功能，输出交期、排期、免模费判定，让访客在不看金额的情况下也能推进决策。
5. 批量下单指南给出完整的流程与贸易条款知识，用专业度替代价格透明度。
6. 询盘侧做一次筛选：数量、尺寸、工艺、目标价位区间四栏齐全的询盘进入优先队列，其余走自动回执 + 常见问题回复。

### 9.4 全站禁用词与替代表述

| 禁用表述 | 替代表述 |
|---|---|
| `$0.24-$1.85` 及任何单价、单价区间 | Quote on request / Request a quote for your configuration |
| 阶梯价表、price list、pricing tiers | Quantity tiers and production scheduling（只写档位与排期影响） |
| MOQ 100 pcs / MOQ 50 / minimum order quantity | No minimum order quantity |
| Free mold on 500+ 等与起订量绑定的免模门槛 | 速配器里逐单判定，页面不写死门槛 |
| Samples from $X | Samples from a single piece |
| 每件多少钱、per piece price | 每档数量对应的交期与包装建议 |
| Volume discount from X pieces | Volume discounts apply automatically |

上线前用 grep 全站扫描：`\$[0-9]`、`MOQ`、`minimum order`、`price list`、`per piece`、`Free mold on`，命中即视为未完成。

---

## 十、可选皮肤机制（评审用工具）

三套主题用 CSS 变量实现，靠 `<html data-theme="...">` 切换，首页右下角放一个低调的切换器，localStorage 记忆选择。

### 10.1 三套主题定义

| 主题 key | 主色 | 辅助色 | 底色 | 定位 |
|---|---|---|---|---|
| `ink` | 深墨蓝 `#0B2733` | 香槟金 `#C8A45C` | 冷白灰 | 默认主题，premium 工业质感 |
| `graphite` | 石墨灰 `#1C2126` | 钢蓝 `#4A7C94` | 冷灰白 | 工具感、工程感 |
| `porcelain` | 墨黑棕 `#2A1E1A` | 赭铜 `#B4572F` | 暖白瓷 | 工艺感、礼品感 |

### 10.2 变量表

```css
/* assets/css/themes.css */
:root,
[data-theme="ink"] {
  --brand-900: #0B2733;
  --brand-700: #123A4B;
  --brand-100: #E7EDF0;
  --accent-500: #C8A45C;
  --accent-600: #A8843F;
  --accent-spark: #C8A45C;
  --bg-page: #F7F6F3;
  --bg-surface: #FFFFFF;
  --text-900: #14262E;
  --text-600: #5C6B73;
  --line-200: #E2E0DA;
  --radius-sm: 6px;
  --radius-lg: 14px;
  --shadow-soft: 0 1px 2px rgba(11, 39, 51, .06), 0 12px 32px rgba(11, 39, 51, .08);
}

[data-theme="graphite"] {
  --brand-900: #1C2126;
  --brand-700: #2A3138;
  --brand-100: #E6E9EB;
  --accent-500: #4A7C94;
  --accent-600: #3A6478;
  --accent-spark: #C9702F;
  --bg-page: #F4F5F6;
  --bg-surface: #FFFFFF;
  --text-900: #1B2024;
  --text-600: #5E676E;
  --line-200: #DFE3E6;
  --radius-sm: 4px;
  --radius-lg: 8px;
  --shadow-soft: 0 1px 2px rgba(28, 33, 38, .07), 0 10px 28px rgba(28, 33, 38, .09);
}

[data-theme="porcelain"] {
  --brand-900: #2A1E1A;
  --brand-700: #3C2C26;
  --brand-100: #F1E7DE;
  --accent-500: #B4572F;
  --accent-600: #96431F;
  --accent-spark: #B4572F;
  --bg-page: #FBF7F2;
  --bg-surface: #FFFDFB;
  --text-900: #241A16;
  --text-600: #6B5B52;
  --line-200: #E9DFD5;
  --radius-sm: 8px;
  --radius-lg: 18px;
  --shadow-soft: 0 1px 2px rgba(42, 30, 26, .06), 0 14px 34px rgba(42, 30, 26, .10);
}
```

所有颜色、圆角、阴影一律引用变量，组件样式里不写死十六进制色值，保证换肤一处生效。

### 10.3 切换器实现

```html
<!-- index.html 右下角，默认隐藏于移动端 -->
<div class="theme-switcher" role="group" aria-label="Theme preview">
  <button type="button" data-theme-set="ink" aria-pressed="true">Ink</button>
  <button type="button" data-theme-set="graphite" aria-pressed="false">Graphite</button>
  <button type="button" data-theme-set="porcelain" aria-pressed="false">Porcelain</button>
</div>
```

```js
// assets/js/main.js
const THEME_KEY = 'cpf-theme';
const THEMES = ['ink', 'graphite', 'porcelain'];

function applyTheme(name) {
  const theme = THEMES.includes(name) ? name : 'ink';
  document.documentElement.setAttribute('data-theme', theme);
  document.querySelectorAll('[data-theme-set]').forEach((btn) => {
    btn.setAttribute('aria-pressed', String(btn.dataset.themeSet === theme));
  });
}

applyTheme(localStorage.getItem(THEME_KEY) || 'ink');

document.querySelectorAll('[data-theme-set]').forEach((btn) => {
  btn.addEventListener('click', () => {
    const theme = btn.dataset.themeSet;
    localStorage.setItem(THEME_KEY, theme);
    applyTheme(theme);
  });
});
```

`<head>` 内联一段极小脚本，防止刷新时闪回默认主题：

```html
<script>
  try {
    var t = localStorage.getItem('cpf-theme');
    if (t) document.documentElement.setAttribute('data-theme', t);
  } catch (e) {}
</script>
```

### 10.4 外观与上线要求

- 定位 `position: fixed; right: 18px; bottom: 18px`，与右下角浮动咨询条错位排布，切换器上移，两者不重叠。
- 低调处理：默认 `opacity: .5`，hover 提到 `1`，圆角胶囊，尺寸控制在 130px 宽内。
- 移动端（≤768px）隐藏切换器，避免遮挡吸底条。
- **这是评审用工具，正式上线前必须移除**：删除切换器 DOM、`applyTheme` 相关 JS、`<head>` 里的内联读取脚本，并把 `themes.css` 中 `ink` 的变量固化为 `:root` 默认值。移除后全站只剩一套配色，减少 CSS 体积与维护面。
- 移除动作列入上线前清单，不允许带着切换器上线。

---

## 十一、技术 SEO 与性能清单

- [ ] `robots.txt`：放行全部 + sitemap 指向 + 显式允许 `Googlebot-Image`
- [ ] `sitemap.xml`：16 个可索引 URL（18 个页面去掉 `404.html` 与 `thank-you.html`），逐页挂 `<image:image>`，带 `lastmod` 与优先级分层
- [ ] `canonical` / `og:url` / `sitemap.xml` / `robots.txt` 里的绝对 URL 全部指向 `https://chinapinsfactory.com`
- [ ] 全站无金额、无 MOQ、无阶梯价：grep `$[0-9]`、`MOQ`、`minimum order`、`price list`、`per piece`、`Free mold on` 全部零命中
- [ ] 全站无 `Sedex`、`SMETA`、`aggregateRating`、`aggregateOffer`、`priceSpecification`
- [ ] 单语言站：只保留 `hreflang="en"`，无 `zh-cn`，无 `x-default` 互指
- [ ] 首屏图片 `fetchpriority="high"`，其余 `loading="lazy" decoding="async"`，全部走 `<picture>` 交付 WebP + JPG
- [ ] 字体：`Manrope`（标题）+ `Inter`（正文），`display=swap`，preconnect
- [ ] 无横向滚动条，容器 `max-width` 统一
- [ ] 移动端单列，导航折叠为抽屉
- [ ] 所有内部链接用相对路径 `xxx.html`，canonical 用绝对 URL
- [ ] 外链 `rel="noopener noreferrer"`
- [ ] 图片体积：WebP 全部 < 250KB
- [ ] 主题变量集中在 `themes.css`，组件样式零硬编码色值
- [ ] 无第三方追踪脚本占位（GA4 / GTM 留位，但默认不加载，避免拖慢首屏）

---

## 十二、实施阶段

**Phase 1 · 地基**

1. 建立 CSS 变量主题系统：`assets/css/themes.css`（三套变量）+ 重写 `assets/css/styles.css`（引用变量，不写死色值）
2. 扩写 `assets/js/main.js`：规格速配器、FAQ 手风琴、抽屉导航、吸底条、表单态、主题切换器、URL query 预填
3. 建品牌 SVG favicon 与 CPF 标识，替换 `pin-placeholder.svg`
4. 全站 `<picture>` 组件与图片路径落地，WebP + JPG 双格式

**Phase 2 · 页面**

5. 重写 5 个现有页面（修 SEO 硬伤 + 换新设计 + 换真图 + 注入工厂硬数据）
6. 新建 `guides/bulk-order-guide.html`、`blog/index.html`、`legal/privacy-policy.html`、`404.html`
7. 组装 4 篇文章（2 篇改名：`blog/lapel-pin-sizes-guide.html`、`blog/custom-challenge-coin-sizes-guide.html`），全文清除价格表述
8. 首页落地规格速配器与"配置带入询价表单"链路，询价页落地 query 预填与成功态

**Phase 3 · 内容与数据校验**

9. `sitemap.xml` + `robots.txt` 重写，域名统一为 `chinapinsfactory.com`
10. 结构化数据全量校验，确认无价格类字段
11. 全站禁用词扫描（价格、MOQ、Sedex、SMETA、aggregateRating），逐条清理
12. 全站链接与断链检查，内链枢纽按第四章规则复核

**Phase 4 · 上线前**

13. **移除主题切换器**（DOM、JS、内联脚本一并清除，`ink` 变量固化为 `:root`）
14. 替换邮箱、电话、真实产能数据、认证证书编号
15. 域名与品牌名确认，canonical 与 og:url 复核，出《上线前替换清单》

---

## 十三、上线前必须替换与确认的数据

**这一节最重要。** 下表区分"已确定"与"待确认"两类。已确定的只需核对一致性，待确认的必须补真实信息后才能上线。工厂硬数据按 1.2 表的设定值写入，文案保持保守自洽。

| 位置 | 内容 | 状态 | 处理方式 |
|---|---|---|---|
| 域名 | `chinapinsfactory.com` | 已确定 | 只需确认拼写与主域/子域选择，全站绝对 URL 统一 |
| 品牌名 | China Pins Factory（标识缩写 CPF） | 已确定 | 只需确认大小写与缩写用法，Logo、alt、Schema 保持一致 |
| 认证 | ISO 9001:2015、BSCI、RoHS | 已确认持有 | 补证书编号、颁发机构、有效期到官网可查 |
| 已删除的认证 | Sedex 4-Pillar、SMETA | 已决定删除 | 全站零出现，确认无残留 |
| 通讯 | 邮箱与电话 | 待用户确认填写 | 换成真实邮箱与 WhatsApp 号码，页脚、浮条、Schema 保持一致 |
| 产能与设备 | 年产能、设备台数、厂房面积 | 待用户确认填写 | 按 1.2 表写入作为基线，最终以真实数据替换，替换后同步 Schema 与 FAQ |
| 合规声明 | CPSIA / Prop 65 / REACH / EN71-3 检测、XRF | 待用户确认 | 确认检测报告确实覆盖所售合金与表面处理，没有就删掉整块 |
| 交期与打样 | 7-10 个工作日、5 天加急、12 小时免费效果图 | 待用户确认填写 | 与实际排产能力对齐，FAQ 与 Schema 同步 |
| 起订量表述 | No minimum order quantity | 待用户确认填写 | 与实际接单政策一致，全站统一 |
| 证言 | 行业结果卡（无虚构人名） | 待用户提供 | 真实评价等客户授权后填写，结构化数据不写评分 |
| 结构化数据 | `aggregateRating` | 已删除 | 保持删除 |
| 结构化数据 | `Product` 类型 | 已改为 `Service`（2026-10-26） | Search Console 报严重错误「应指定 offers/review/aggregateRating」。本站无公开价格、无真实评价，编造这三个属性属于虚假标注，处罚更重。11 个 `Product` 节点已改为 `Service`（`manufacturer`→`provider`，`category`→`serviceType`，`material` 并入 `additionalProperty`）。**除非站内真的开始公开价格或采集到真实评价，否则不得再引入 `Product` / `Offer` 节点** |
| 价格相关内容 | 单价、阶梯价、MOQ、免模门槛 | 已决定全部删除 | 按第九章禁用词清单扫描 |

**域名一旦最终确认，`canonical`、`og:url`、`sitemap.xml`、`robots.txt` 里的绝对 URL 需要全局替换一次。**

---

## 十四、后续可扩展项

第一阶段上线后，按数据表现决定是否加：

1. 更多工艺页：软珐琅单独页、挑战币单独页（把长尾词各自拆出来）。
   过渡方案已落地：`guides/process-comparison.html` 先用同口径对比矩阵承住这批意图，拆页等该页在 GSC 里跑出查询数据再做。
2. 案例页：按买家类型分的项目案例（能吃到大量长尾）
3. 询价表单接后端（Formspree / Cloudflare Worker / 邮件转发），并做询盘入库与跟进状态管理
4. GA4 + Search Console 接入与事件埋点，重点跟踪速配器配置次数与表单提交率
5. 下载型物料：产品目录 PDF、工艺对照表 PDF、尺寸对照表 PDF，走 gated download 收线索
6. 数字样品册：把 12 种电镀与 5 种工艺做成可点击的在线样品册
7. 独立域名策略评估：是否需要为 challenge coins 或 keychains 单开子域

## 十五、内容更新机制（2026-10-27 建立）

### 15.1 先厘清一个前提

「定期更新提升 SEO」这个说法有一半不成立，落地时必须按下面的口径执行，否则会做出 Google 点名的 search-first 动作：

| 常见做法 | Google 官方口径 | 本站执行 |
|---|---|---|
| 提高发文频率换排名 | 发布频率不是排名因素。John Mueller 明确讲过每天发博客不会自动提升排名，Google 没有「内容计数器」 | 不设发文日历指标，只按意图缺口排队列 |
| 改日期让页面显得新 | helpful content 文档把「Are you changing the date of pages to make them seem fresh when the content has not substantially changed?」列为自查项，并明确这对排名没有帮助 | `dateModified` 只在正文实质变更时动 |
| `lastmod` 全站刷一遍 | `lastmod` 只有在持续可验证准确时才被采信。全站同一个日期等于告诉爬虫这字段没有信息量，整站被降级忽略 | `lastmod` 从 `git log -1 --format=%cd -- <文件>` 推导，不手写 |

判定一条内容「值不值得刷新」只有一条标准：**老读者这次会不会得到不一样的答案**。会 → 改正文并同步日期；不会 → 一个字都别动。

### 15.2 三类内容，三种节奏

更新触发源不同的内容混在一起做是最常见的错：

1. **事实会自然变质的（真时效内容）**——交期与加急窗口、年产能、设备台数、认证有效期、材料工艺边界、样品政策、海运空运时效、贸易条款与关税口径。**季度复核，只改真变了的。**
2. **意图缺口（该新增的页面）**——见 15.4 的优先级表。**以新增为主，刷新为辅。**
3. **每次都跟着动的技术层**——sitemap、JSON-LD、ItemList 计数、feed、可见日期。**由脚本同步，不靠人记得。**

### 15.3 四层展示位模型

新内容落位靠这张表，不靠「想到哪贴到哪」：

| 层 | 位置 | 规则 |
|---|---|---|
| 入口层 | 主导航（4 个顶级项 + 10 个二级项）、页头 CTA、页脚、公告栏、首页 journal 精选卡 | **稳态，不随内容量增长。** 新内容默认不进 |
| 聚合层 | `products/` `guides/` `company/` `blog/` 四个目录 index | **新内容的主展位。** 卡片网格 + `ItemList`，`numberOfItems` 必须等于可见卡片数 |
| 上下文层 | 各页底部 linkband、页内锚点、正文内链 | **每张新页至少进 2 个强相关页的 linkband**，新页自己的 linkband 4–6 条且含 1 条指回父 hub |
| 机器层 | `sitemap.xml`、各页 JSON-LD、`feed.xml`、`llms.txt` | **必须与可见内容一一对应**，手工同步是这里唯一的失分点 |

#### 15.3.1 目录层级由面包屑承担，不由页脚承担

目录级页面（`products/` `guides/` `company/`）的入口走**面包屑**，不走页脚。理由：

- **语义层级不同。** 页脚三列是「平铺的实用链接区」——Products 列装的是具体工艺的锚点（Hard enamel、Soft enamel、Die struck…），Company 列装的是杂项。往里塞目录页，等于在平铺列表里混进一层目录，用户点进去发现又是一层。
- **面包屑本来就是为此设计的。** `.crumbs` 样式自建站起就存在，`SITE-STRUCTURE` 第四章也写着「面包屑只在子页出现，首页不出现」。此前的问题是**样式建好了却没在各页填上目录层级**——全站 23 页里只有 6 页带层级，其余只有孤零零的 `Home`。现已补齐为通例：

  ```
  叶子页：Home / Products / Custom Pins      ← Products 是可点链接，指向 products/index.html
  目录页：Home / Products                     ← Products 是当前项，链接到自身
  ```

  面包屑层级与 JSON-LD `BreadcrumbList` 保持一一对应。

- **页脚保持 28 页完全一致。** 全站页脚结构只有一个变体（结构签名校验），改它必须 28 页同步改且不能只改部分页。目录入口放在面包屑后，页脚无需任何改动。

每个目录页因此获得的入口：面包屑（同目录所有兄弟页）+ 首页语境按钮 + 目录内互相引用。

入链数在导航下拉改造后已重新拉平（2026-10-27 晚）：`products/index.html` 22、`guides/index.html` 22、`company/index.html` 22，三者完全一致，均来自导航下拉 + 面包屑 + 页脚。改造前分别是 7、28、4。

#### 15.3.2 主导航改为下拉分组（2026-10-27 晚修订，推翻同日早前的「不做二级菜单」结论）

**早前的结论**：导航保持平铺，不引入 hover 展开的二级菜单。理由是空间不够、导航项是买家意图而非目录、悬停菜单在触屏与无 JS 场景不可用。

**修订原因**：这三条理由在实测后都不成立，或者可以通过别的手段解决。

1. **空间问题已经解决。** 导航从 6 项减到 4 项后，桌面布局在 871px 以上都能容纳字标、导航与询价按钮不重叠，页头按钮的隐藏断点也因此从 1000px 下调到 880px。
2. **「意图直达」不等于「只能一级」。** 顶级项仍然是买家意图（Products / Guides / Our Factory / Journal），下拉只是把同一意图下的具体页面展开，没有多加一层目录跳转。
3. **触屏与无 JS 的问题可以工程解决。** ≤860px 降级为手风琴（caret 按钮 + `aria-expanded`）；父项本身就是指向目录中枢的真实链接，脚本不运行时二级页面照样可达。

**最终结构**：

```
导航        Products            Guides                 Our Factory      Journal
            ├ Custom enamel pins        ├ How to order in bulk from China
            ├ Challenge coins, medals and swag  ├ Design file specifications
            ├ Custom metal badges       ├ Five processes, side by side
            └ Samples and prototyping    └ Frequently asked questions
                                         ├ Our factory and quality control
                                         └ Contact our export desk
```

**新增的硬约束**（写进 `scripts/check.py`）：

- 归一化后的顶级项与二级项集合在 28 页上必须完全一致
- nav 块内不得出现 `request-a-quote`（询价入口只有页头 CTA、移动端吸底条与各页语境 CTA）
- 每页 `is-active` 至多 1 个，`aria-current="page"` 至多 1 个
- 导航的唯一来源是 `scripts/nav_sync.py`，禁止手改单页 nav 块

详见 2.0.5（导航三层结构定案）与 15.9（改造实录）。

### 15.4 内容缺口优先级队列

| 优先级 | 页面 | 理由 |
|---|---|---|
| **P0** | ✅ 设计文件规范 `guides/design-file-specs.html` | GS-JJ、bulkcustom、maxemblem、pinsfun、miracle-custom 五家竞品全都有，本站全无。高意图「画图前必看」流量，离询价最近 |
| **P0** | ✅ 五工艺对比矩阵 `guides/process-comparison.html` | 五家竞品都是五方一张表，本站原来只有 hard vs soft 两方。最容易被引用和链出的类型 |
| **P1** | ✅ 材质页 `products/materials.html` | 站内已有黄铜 / 铁 / 不锈钢 / 青铜 / 锌合金的厚度数据，规划里提的「铜」「铝」无任何站内依据，按不编造原则未写 |
| **P1** | ✅ 电镀 12 色承接页 `products/plating-finishes.html` | 12 个色名以产品页为唯一口径，首页 Spec Builder 与 FAQ 原先各说各的，已一并统一 |
| **P1** | ✅ 背扣页 `products/backings.html` | 五种背扣与徽章固定方式均来自产品页原文 |
| **P2** | 钥匙扣 / 奖牌 / 皮带扣 / 袖扣 各自独立成页 | 现在全塞在 `custom-metal-swag.html`，一页扛 6 个词，主词被稀释 |
| **P2** | ✅ 贸易术语页 `blog/trade-terms-fob-cif-ddp-guide.html` | 2026 年美国对华关税变动频繁，真时效内容，值得季度复核。正文不写税率数字，只指向 USITC 与 WCO 的权威出处 |
| **P2** | 成本构成页（**不写单价**，写「什么决定报价」：尺寸 / 线宽 / 色数 / 镀层 / 厚度 / 数量 / 包装 / 模具 / 运费） | 与「不公开价格」不冲突：讲构成不报价，却能吃到 cost 类意图。全站最值得重新取舍的一处 |
| **P3** | 场景页（企业活动 / 校园社团 / 婚礼 / 球队 / 公益募款 / 粉丝周边）、展会页、案例页 | 搜索量大但竞争激烈，等前两档站稳再打 |

### 15.4.1 写一篇 blog 的固定流程（2026-10-30 定案）

**这个流程以后不再逐次讨论，用户说「按流程来」就直接照做。**

| 阶段 | 动作 | 谁做 | 产出 |
|---|---|---|---|
| 1 | **选题与规划**。从 15.4 队列里挑缺口，先核实站内有没有足够数据撑起整篇，再给用户看：主词、结构、每个数字的站内出处、内链外链清单、入口位置、**要不要配图** | AI | 规划文本，等用户拍板 |
| 2 | **用户确认规划** | 用户 | 拍板选题与配图方案 |
| 3 | **生成图片母版**。900×600 JPG，落在 `raw-images/<slug>/masters/`，**必须带文件名语义**（如 `blog-cost-quote.jpg`） | AI | 母版 JPG + PNG 原图 |
| 4 | **用户去水印**。AI 生成的图右下角有「AI生成 WORKBUDS」水印，用户处理完放回原位 | 用户 | 去水印后的母版 |
| 5 | **转码**。跑 `scripts/blog_images.py`，输出 1400×933 + 700×467 的 webp 与 jpg | AI | `assets/images/` 下 3 个文件/图 |
| 6 | **写正文与接线**。正文 + 内链 2–5 条 + 外链 1–4 条 + FAQ + CTA，机器层（sitemap / feed / llms.txt）同步，索引页收录 | AI | 全部代码改动 |
| 7 | **全量校验**。`check.py` 11 项 + `nav_responsive.py` + 截图肉眼过一遍 | AI | 校验报告 |
| 8 | **给用户看效果**，展示页面链接与图片 | AI → 用户 | 等确认 |
| 9 | **提交并 push**。用户确认后才动 git，commit message 不带任何智能体署名 | AI | commit + push |

**硬约束**（每一步都要守住）：

- **正文不出现任何单价、单价区间、百分比成本或汇率**。讲「什么决定报价」，不报数。
- **不写具体关税数字**。关税只指向 USITC / WCO 等权威出处。
- **每个数字都要有站内出处**，先 grep 核实再写。不够就换角度，不够就少写。
- **不编造工厂参数**（产能、设备台数、认证、交期）。
- 规划阶段**必须问配图方案**，不要自作主张。
- 母版文件名要有语义，脚本里用显式映射，不要靠 glob 顺序。
- 提交前跑 `check.py`，不要上线后再补。

**入口规则**：新文章进 `blog/index.html`（新文章自动成为头条大卡），**不进导航**，不进首页 Journal 精选（精选是人工挑的，不自动轮换）。机器层由 sitemap / feed / llms.txt 收录，上下文层由 2–5 个强相关页内链。

---

### 15.5 新内容上线清单

每加一页要走的固定动作，漏任何一步就是新的不一致：

| # | 动作 | 归属层 | 必做 |
|---|---|---|---|
| 1 | 建页面，放进对应目录 | — | 必做 |
| 2 | 补 meta / H1 / canonical / og / JSON-LD | 机器层 | 必做 |
| 3 | 加进该目录 index 的卡片网格 + `ItemList` | 聚合层 | 必做 |
| 4 | 加进 `sitemap.xml`（`lastmod` 取 git 日） | 机器层 | 必做 |
| 5 | 进 `feed.xml` 与 `llms.txt` | 机器层 | 必做 |
| 6 | 在 2 个强相关页的 linkband 或正文里加链接 | 上下文层 | 必做 |
| 7 | 新页自己底部写 4–6 条 linkband，含指回父 hub | 上下文层 | 必做 |
| 8 | 可见日期 + `datePublished` / `dateModified` 对齐 | 机器层 | 必做 |
| 9 | 页脚对应列加一条 | 入口层 | 仅目录级，且需全站同步 |
| 10 | 首页 journal 精选卡 | 入口层 | 可选，需人工挑 |

**5 分钟判据**：新页写完之后，如果第 3、6、7 步做不了，说明它不该独立成页，应该并进某个已有页面的一个 section。**先有内容缺口，再有页面**，不是反过来。

### 15.6 日期纪律

一次真实更新，日期要落在四处且完全一致：页面可见的 `Updated` 日期、JSON-LD 的 `dateModified`、`sitemap.xml` 的 `lastmod`、feed 的 `pubDate`。

- `datePublished` 永远不动
- `dateModified` 只在正文实质变更时动
- `lastmod` 与 `pubDate` 从 git 推导，不手写

配套的反查链：某个日期突然集体变化，说明当天有批量改动，可以复核是不是模板级改动污染了所有页面的 `lastmod`。

### 15.7 本轮实际执行（2026-10-27）

| 动作 | 文件 | 性质 |
|---|---|---|
| 新建目录中枢 | `products/index.html` `guides/index.html` `company/index.html` | 纯新增，`CollectionPage` + `ItemList` |
| 新建 P0 内容页 | `guides/design-file-specs.html` `guides/process-comparison.html` | 纯新增，`TechArticle` + `ItemList` |
| 新建机器层产物 | `feed.xml`（RSS 2.0）、`llms.txt` | 纯新增 |
| 补 sitemap | `sitemap.xml` | 16 → 21 条；修正 2 条失真 `lastmod`；修 3 处 `</url><url>` 连写 |
| 补入口 | `index.html` journal 区块 | +8 行 linkband |
| 补上下文层内链 | `guides/faq.html` `guides/bulk-order-guide.html` `products/custom-enamel-pins.html` `products/samples.html` `products/request-a-quote.html` | 共 +10 行 |

本轮**未创建任何新图片**，全部复用 `assets/images/` 既有资产，因此不存在图片上线风险。

### 15.8 目录入口与提交前检查（2026-10-27 补做）

补做原因：目录中枢页建好后，站内只有首页一处链接指向 `products/index.html` 和 `guides/index.html`，`company/index.html` **入链为 0**（仅出现在 `sitemap.xml` 与 `llms.txt`），属于孤岛页。首页 journal 区块末尾那一行 linkband 也不足以构成稳定入口。

| 动作 | 文件 | 性质 |
|---|---|---|
| 补全面包屑目录层级 | 17 个页面 | `Home` 一级 → `Home / 目录 / 当前页`；目录项为可点链接，指向同目录 hub |
| 补首页语境入口 | `index.html` | swag 区块加「All product lines」按钮；factory 区块加「Company overview」按钮 |
| 撤掉页脚目录入口 | 23 个页面 | 试加后判定层级错误，已全部撤销，页脚恢复全站一致 |
| 对齐 JSON-LD 与可见标题 | 3 个 hub 页 | `ItemList` 的 `name` 与页面可见卡片标题逐字一致（Google 要求结构化数据描述可见内容） |
| 建提交前检查 | `scripts/check.py` `scripts/reachability.py` `scripts/install-hooks.sh` | 新增，`pre-commit` 与 `pre-push` 自动执行 |
| 导航去重 | 23 个页面 | 删除与页头 CTA 重复的 `Request a Quote` 项，导航由 6 项减为 5 项 |
| guides hub 进导航 | 23 个页面 | `Bulk Order Guide` 项改为 `Guides` 指向 `guides/index.html` |

**目录入口的最终分布**（不靠页脚，靠面包屑 + 语境按钮）：

```
面包屑        Home / Products / Custom Pins          ← 目录项可点，指向 products/index.html
首页          swag 区块    → All product lines         ← 语境正确
              factory 区块 → Company overview
              journal 区块 → All buying guides
页脚          23 页保持完全一致，无目录项
```

**提交前检查**覆盖 10 项：JSON-LD 解析、内部链接（含站内绝对链接与 canonical）、图片引用、`ItemList` 条目数与可见性、`FAQPage` 计数、H1 与 canonical 唯一性、sitemap/feed/llms 三者一致、孤岛页检测、面包屑层级、目录 hub 入链数、行尾翻转。任一项不通过则 commit 与 push 被拦截。

新增 `scripts/reachability.py` 输出全站链接图明细：每个页面的入链数、出链数、距首页的层级，以及三个目录 hub 各自被哪些页面链接。当前 23 页中 21 页可达，`404.html` 与 `thank-you.html` 按设计例外。

### 15.9 导航下拉改造与新文章落位（2026-10-27）

**改造前的现状**：导航 5 项平铺（Custom Pins / Metal Swag / Guides / Our Factory / Journal），目录中枢页只能靠面包屑和语境按钮进入，`company/index.html` 全站只有 4 个页面直连，入口太浅、层级不清。

**改造后的结构**：三个下拉组（Products / Guides / Our Factory）+ 一个平铺项（Journal），规则见 2.0.5。

| 动作 | 文件 | 性质 |
|---|---|---|
| 建导航唯一来源 | `scripts/nav_sync.py` | 新增，定义菜单模型并批量重写 23 页 nav 块 |
| 下拉样式 | `assets/css/styles.css` | 桌面面板 + 移动手风琴，媒体查询隔离 |
| 下拉交互 | `assets/js/main.js` | 显式展开状态、`aria-expanded` 同步、`Esc` 关闭 |
| 改写 23 页导航 | 23 个 HTML | 每页 +36/-5 行，nav 块整段替换 |
| 导航校验改造 | `scripts/check.py` | 从「硬编码 5 项文本」改为「归一化链接集合全站一致」 |
| 响应式实测 | `scripts/nav_responsive.py` | CDP 驱动，14 页 × 9 断点 = 126 组合 |
| 补机器层目录入口 | `llms.txt` | 新增 `## Directories` 段，列 4 个目录 hub |
| 修页头断点 | `assets/css/styles.css` | 询价按钮断点 1000px → 880px，隐藏改为保留占位，顺带修掉 880–1000px 区间 1px 横向溢出 |

**改造后的 hub 入链数**：`products/index.html` 7 → 22，`guides/index.html` 28 → 22，`company/index.html` 4 → 22。三个中枢页入链数现在完全一致，全部来自导航下拉、面包屑与页脚。

**Bulk Order Guide 的进入路径**：`导航 → Guides → How to order in bulk from China`，一步直达，并放在 Guides 下拉第一位（它是 P0 长尾页）。`scripts/check.py` 额外禁止 `request-a-quote` 出现在任何 nav 块内，防止日后回潮。

**以后新写的文章放哪里**

1. 文件落在 `blog/<slug>.html`，与现有 4 篇同目录
2. 聚合页 `blog/index.html` 收录卡片，并同步 `ItemList` 条目
3. 机器层：`sitemap.xml`、`feed.xml`、`llms.txt` 各加一条
4. 上下文层：在 2 个强相关页（品类页或批量下单指南）加内链
5. **不进导航**。导航只保留 `Journal` 一个入口指向 `blog/index.html`，入口层稳态不增长是硬规则；每加一篇就往导航里塞一项，导航会退化成文章列表，顶级项也会被顶出首屏。

**导航的唯一来源是 `scripts/nav_sync.py`。** 要增删二级项，改脚本里的 `NAV_GROUPS` / `NAV_FLAT`，然后跑 `python scripts/nav_sync.py` 批量重写 23 页；`--check` 只报告差异不落盘。**不要手改单个页面的 nav 块**，23 页手改必然漂移，`scripts/check.py` 会在提交前把漂移拦下来。

### 15.10 P1 规格页三件（2026-10-27 晚）

补齐规划 15.4 队列里的三个 P1 缺口。这三页是**规格页**，不是产品线：它们回答的是一笔订单里
"用什么金属、做什么表面、用什么背扣"三个具体问题，与品类页互补而不是抢词。

| 页面 | 主词 | 数据来源 |
|---|---|---|
| `products/materials.html` | lapel pin base metals | 工艺对比页的基底金属列 + 设计文件规范页的线宽推导 |
| `products/plating-finishes.html` | enamel pin plating finishes | 珐琅徽章页的 12 色段落 + FAQ 的电镀答案 |
| `products/backings.html` | lapel pin backings | 珐琅徽章页的背扣段落 + 徽章页的 Fixing 规格行 |

**数据纪律**：三页的每一个数字、每一个色名、每一个扣具名都能在站内既有内容里找到出处。
规划里提到的「铜」与「铝」作为基底金属在站内没有任何依据，因此材质页只写黄铜、铁、不锈钢、
青铜、锌合金五种；电镀色卡里的「铜」是镀层颜色，不是基底金属，两者不混。

**顺带修掉的两处站内矛盾**：

1. **电镀色卡有两套。** 产品页写 12 种（shiny/matte 24K gold、antique gold、silver、brushed silver、
   black nickel、matte black nickel、rose gold、copper、antique brass、antique silver、matte ruthenium），
   首页 Spec Builder 的下拉与 FAQ 的答案却写 8 种（含 silver nickel、matte black、rainbow anodized），
   两边都自称十二种。买家在 Spec Builder 里选到 "Rainbow anodized"，工厂这边没有这个色可对。
   已统一到产品页那套，首页下拉改为完整 12 项，FAQ 的答案（JSON-LD 与可见文本各一处）同步。
2. **配图里出现了彩虹色。** `detail-plating-finishes` 与 `sample-kit-finishes` 两张图各含一个彩虹色样品，
   与文字清单对不上。**待用户核实**：若工厂确实做彩虹阳极氧化，应把 rainbow anodized 补进清单；
   若不做，这两张图需要换。新的电镀页暂时避开色卡图，以免把矛盾再放大。

**落位**：三页进 `products/index.html` 的卡片网格（单独一个「Specification」区块，3 张卡正好一行），
`ItemList` 扩到 8 条；sitemap 24 条、feed 16 条、llms.txt 22 个 URL；
上下文层由珐琅徽章页（正文内链 + linkband）、工艺对比页、设计文件规范页、徽章页各贡献一条。
三页入链数分别为 materials 6、backings 5、plating-finishes 4，均超过「至少 2 个强相关页」的要求。

### 15.10 第五篇文章与索引页版式改版（2026-10-28）

**文章**：`blog/trade-terms-fob-cif-ddp-guide.html`，主词 `FOB vs CIF vs DDP`。
这是规划 15.4 队列里的 P2 缺口，也是全站唯一天然需要外链的题材：讲贸易术语
必须指到「规则是谁定的」和「税率去哪儿查」，不指反而是内容不完整。

| 动作 | 文件 | 性质 |
|---|---|---|
| 新文章 | `blog/trade-terms-fob-cif-ddp-guide.html` | 正文 + 3 图 + 6 问 FAQ + 4 处内链 + 4 处外链 |
| 索引页改版 | `blog/index.html` | 头条大卡 + 4 列网格，H2 去数量词，说明段重写 |
| 头条卡样式 | `assets/css/styles.css` | `.post-card--lead`、`.post-grid`、`.post-card__flag` |
| 机器层 | `sitemap.xml` / `feed.xml` / `llms.txt` | 各加一条 |
| 上下文层 | `blog/how-to-order-custom-lapel-pins-from-china.html`、`blog/custom-challenge-coin-sizes-guide.html` | 各加一条内链 |
| 图片转码 | `scripts/blog_images.py` | 900×600 jpg 母版 → 1400×933 + 700×467 webp |

**索引页为什么要改版**

新增文章后索引页会有 5 张卡。「每行 4 张」意味着第 5 张必然单独落在第二行，
右侧留下三个空位。改版后的结构是：

```
头条大卡（最新文章，图文左右排，通栏）
下方网格 4 列 × 1 行（其余 4 篇）
```

这样 5 篇文章填满版面，没有任何空位或孤儿卡。而且以后每加一篇，新文章自动
变成头条位，网格始终是 4 张一行，版面结构是稳态的。

**H2 与说明段**

- H2 从 `Four guides worth reading before you order` 改为 `What to read before you order`。
  去掉数量词以后，再加文章也不用改标题。
- 说明段按三种阅读场景重写：不知道流程的看采购指南，知道流程只想定规格的看
  尺寸与工艺指南，关心运费与关税的看贸易术语指南。

**内容纪律**

- **正文不写任何税率数字，也不写单价。** 2026 年关税变动频繁，写死数字就是
  埋过期地雷，而且违反站内「不公开价格」硬规则。只说「税率到 USITC 查、按你
  的 HS 编码定」。
- 4 个外链全部实测可达：ICC Incoterms 2020 规则原文、USITC 关税表检索、
  CBP 进出口指引、WCO HS 制度说明。
- 内链只链语义相关的：`guides/bulk-order-guide.html`、
  `blog/how-to-order-custom-lapel-pins-from-china.html`、
  `products/custom-enamel-pins.html`、`products/request-a-quote.html`。

**入口**：`blog/index.html` 收录为第 5 张（头条位），ItemList `numberOfItems`
同步为 5。文章自身落 `blog/<slug>.html`，**不进导航**（导航的 Journal 仍是平铺
入口层稳态不增长）。用户到达路径：导航 Journal → 索引页头条卡 → 文章。

### 15.11 文章侧栏改造（2026-10-29）

**问题**：五篇文章的右侧栏只有一张「On this page」目录卡，正文区 74ch 宽，
目录卡以外全是空白。买家的下一个动作（继续读 / 下单）没有任何出口。

**方案**：把侧栏从「一个目录卡」升级为「一栏三件」，整栏 sticky：

```
<aside class="rail">
  <nav class="toc">On this page</nav>          目录，不单独 sticky
  <section class="rail__card rail__related">   相关文章 4 条
  <section class="rail__card rail__cta">       深色下单卡
</aside>
```

| 决策 | 理由 |
|---|---|
| 右栏 300px → 340px | 340px 才放得下「标题 + 日期」并排的 Related 行 |
| 整栏 sticky，目录不再单独 sticky | 目录跟着 Related 和 CTA 一起走，读到正文底部时三者仍同屏 |
| Related 列 4 条 = 站内其余 4 篇 | 每篇都指向别的文章，站内文章间形成闭环，不引出站 |
| CTA 卡用深色 `--ink-800` 底 | 与旁边白卡拉开层级，一眼看到是行动召唤不是内容 |
| CTA 只给「提交需求」和「先打一件样品」两个动作 | 样品页确实存在且不设起订量，两者都有站内依据 |

**相关数据纪律**：Related 的标题按站内各页 H1 口径简写，日期直接取各页
`datePublished`，不另编一套。

**窄屏降级**：≤1100px 侧栏落到正文下方堆叠，卡片限宽 460px（不撑满正文
measure），≤640px 解除限宽。

**高度控制**：最长的一篇（11 条目录）侧栏总高 818px，在 900px 视口内完整可见；
超出时侧栏自身滚动，滚动条做低调处理。

### 15.12 第六篇 blog 与 rows--lines 变体（2026-10-30）

**新文章**：`blog/lapel-pin-cost-factors-guide.html`
《What actually determines the price of a custom lapel pin》。主词
`custom lapel pin cost factors`，讲报价构成但不报任何数。

**选题来源**：15.4 队列里那条 P2「成本构成页」。站内原本有三处零散提到成本
构成（FAQ 的定价问答、批量下单指南 Stage 3、询价页的一句 "breaks down
tooling, production, plating, packaging and freight"），各说半句。新文章把
这五条线拆开逐个讲，并落到「九个变量里哪四个你还能改」这个可执行结论上。

**数据出处（正文零单价、零百分比、零汇率）**：

| 说法 | 出处 |
|---|---|
| 黄铜/铁 0.3 mm、不锈钢 0.4 mm | `products/materials.html` |
| 硬珐琅 4 色、软珐琅 6 色、线宽 0.3 mm | `guides/design-file-specs.html` |
| 12 种电镀 | `products/plating-finishes.html` |
| 模具归档三年 | `products/materials.html` |
| 样品费抵扣 | `products/samples.html` |
| 四种包装 | `guides/faq.html` |
| 7–10 工作日 | `guides/process-comparison.html` |

**外链**：World Bank 大宗商品数据（金属价如何传导到报价）、USITC HTS（关税自查）。
上一轮用过的 CBP 子页现被 Akamai 拦（403），未再引用。

**新组件 `.rows--lines`**：`.rows__item` 原本是三列 grid（92px 编号列 +
内容列 + 260px 媒体列），给「只有文字没有图」的场景用时正文会落进 92px 的
编号列里被挤成一条。新增两列变体，56px 编号 + 满宽正文，编号用
`.rows__num`。**以后写只有文字的条目列表用这个类，不要直接用 `.rows`。**

**Related 列表随文章数增长**：侧栏 Related 从 4 条变 5 条（文章数减一），
每篇都列其余全部，按日期倒序。标题沿用各页 H1 口径的简写，日期取各页
`datePublished`。

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（6 条，position 1–6），
机器层由 sitemap / feed / llms.txt 收录，上下文层由 `guides/faq.html`
（JSON-LD 与可见正文两处同步改）和 `guides/bulk-order-guide.html` 各加一条
内链。不进导航，不进首页 Journal 精选。
### 15.13 第七篇 blog：出货前的质检与验收（2026-11-01）

**新文章**：`blog/lapel-pin-quality-inspection-guide.html`
《How custom lapel pins are inspected before they ship》。主词
`custom lapel pin quality inspection`。讲的是**买家侧**的收货不确定性怎么被
消除，而不是我们自己车间里怎么干活。

**选题来源**：15.4 队列里没有这一条，是从站内已有的零散内容里识别出来的缺口。
质检这件事站内原本有四处提到，但都是半句：FAQ 一条问答、工厂页一张质检节点
表、样品页一句"sample is credited"、批量下单指南的付款结构。买家问"我收到的
东西凭什么可信"，站内没有一篇文章正面回答。新文章把这四处合成一条完整链路。

**数据出处（正文零单价、零百分比成本、零汇率）**：

| 说法 | 出处 |
|---|---|
| 六道质检节点（冲压/抛光/电镀/上色/组装/装箱） | `company/factory.html` |
| 24 台点胶机器人 + 18 名手工上色技师 | `company/factory.html` |
| 每挂具 XRF 测铅 | `company/factory.html` |
| 100% 逐件检查、日光 LED 放大镜 | `company/factory.html` |
| ISO 9001:2015 / BSCI / RoHS | `company/factory.html` |
| 珐琅在一个 Pantone step 内 | `guides/process-comparison.html` |
| 5 种背扣、蝴蝶扣带橡胶帽 | `products/backings.html` |
| 样品费抵扣、12 色成品样品套 | `products/samples.html` |
| 定金/尾款结构，尾款在验货通过后 | `guides/bulk-order-guide.html` |
| 检验员姓名上批次记录 | `guides/faq.html` |

**外链**（均为政府/标准机构一手页面，逐个 fetch 验证过可访问）：
CPSC 总铅含量、欧盟 RoHS 指令、EUR-Lex 玩具安全指令 2009/48/EC。
ISO 9001 页面上 2015 版已被 2026 版取代（`iso.org/standard/62085.html` 标
Withdrawn），**正文不引 ISO 链接**，只写证书名，避免引到一个已撤回版本的页面。

**图片**：ImageGen 端点当时不可用（连续 9 次 fetch failed）。改用站内
`raw-images/` 里**已有但从未上线**的 AI 原图裁切，右下角「AI生成 WORKBUDS」
水印正好落在 x>1410 之外，裁到 1400 宽即自然避开，**无需用户去水印**。
三张母版：`blog-quality-inspection`（质检放大镜）、`blog-quality-plating`
（电镀挂具）、`blog-quality-colour`（珐琅色盘）。
`scripts/blog_images.py` 新增 `quality-check` slug，DEFAULT_SLUG 也改为它。

**Related 列表扩到 6 条**：文章数变 7，Related 规则是「其余全部、按日期倒序」，
所以 6 篇旧文章的侧栏全部同步加了一条，文案统一为 "How pins are inspected"
+ "1 Nov 2026"。**这个数字以后每加一篇都要全站同步改，不要只改新文章。**

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（7 条，position 1–7），
旧头条（成本构成）降为网格第一张。机器层由 sitemap / feed / llms.txt 收录。
上下文层新增 4 条内链：`guides/faq.html`、`company/factory.html`、
`products/samples.html`、`guides/bulk-order-guide.html`。
不进导航，不进首页 Journal 精选。



### 15.14 第八篇 blog：别针、挑战币、金属徽章该选哪个（2026-11-03）

**新文章**：`blog/lapel-pin-vs-challenge-coin-vs-badge.html`
《Lapel pin, challenge coin or metal badge: which one should you order?》。
主词 `lapel pin vs challenge coin vs metal badge`。讲的是**买家决策起点**：
大多数人不是带着产品来的，是带着「一个活动/一套周边」来的，先要判断该做哪一类件。

**选题来源**：15.4 队列里没有这一条，是从站内内容结构里识别出来的缺口。
三条产品线的规格站内全都有（`products/custom-enamel-pins.html`、
`products/custom-metal-swag.html`、`products/custom-metal-badges.html`），但**没有任何一页
做横向对比**——products 中枢只是平铺介绍，徽章页只有 badge vs pin 两列对比，
挑战币页根本不提别针。买家问「我该做哪一款」时站内无处可查。

**数据出处（正文零单价、零百分比、零汇率）**：

| 说法 | 出处 |
|---|---|
| 别针 14 mm–60 mm | `products/custom-enamel-pins.html` |
| 挑战币 44 mm–80 mm | `products/custom-metal-swag.html` |
| 徽章 20 mm–60 mm；姓名牌 55–70 × 20–30 mm | `products/custom-metal-badges.html` |
| 浮雕最深 3.0 mm（冲压面） | `products/custom-metal-swag.html` |
| 0.3 mm 黄铜 + 2.0–6.0 mm 浮雕，或实心锌合金 | `products/custom-metal-swag.html` |
| 奖章绶带 25 / 38 / 50 mm | `products/custom-metal-swag.html` |
| 12 种电镀 | `products/plating-finishes.html` |
| 5 种背扣（蝴蝶扣/别针/螺纹/磁吸/双扣） | `products/backings.html` |
| 五种工艺的浮雕深度、线宽、色数、模具、交期 | `guides/process-comparison.html` |
| 12 名内部设计师、12 小时出 CAD 与报价、无起订量 | `guides/design-file-specs.html`、`guides/bulk-order-guide.html` |
| 交期：奖章/钥匙扣 7–10、腰带扣 10–14、四种主要工艺 7–10、offset printed 5–7 工作日 | `products/custom-metal-swag.html`、`guides/process-comparison.html` |
| 每挂具 XRF 测铅 | `company/factory.html` |

**外链**：CPSC 总铅含量页（`cpsc.gov/lead`）、EUR-Lex REACH 法规原文
（`CELEX:32006R1907`），均逐个 curl 验证 200 可访问。新增了站内原先没有的
**合规章节**（"The part that does not change between the three"），因为三种产品共用
同一条电镀线，材料规则对买家是同一个答案。
Pantone 美国站 `/articles/` 与 `/color-resources` 全部 404、`pantonecn.com` 连不上，
**本次不引 Pantone 链接**，正文只写"matched to a Pantone reference"。

**图片**：ImageGen 恢复了，三张母版由 `raw-images/product-choice/masters/` 的
原始 PNG（1536×1024）转出，语义化命名：`blog-product-three-lines`（三件产品并排，
头条图）、`blog-product-enamel-bench`（放大镜下质检珐琅别针）、
`blog-product-coin-line`（金属礼品产线）。`scripts/blog_images.py` 新增 
`product-choice` slug。

**图片流程的红线（这一条以后不许再犯）**：AI 生成的图右下角带「AI生成 WORKBUDS」
水印，**必须由用户手动去水印，AI 不许自己裁掉或遮盖**。
本次 AI 擅自判断"水印落在 x>1400 之外，裁切即可避开"，直接跳过用户环节就把图
上线了，等于吞掉了用户的审核动作。**正确顺序恒定为：AI 生成母版 → 用户去水印并
放回原位 → AI 才跑 `scripts/blog_images.py` 转 webp。**
注意 15.13 那节写的"裁到 1400 宽即自然避开、**无需用户去水印**"是当时的特例，
**不能推广**——只要是新生成的图，一律走用户去水印流程。

**Related 列表扩到 7 条**：文章数变 8，规则是「其余全部、按日期倒序」，
所以 7 篇旧文章的侧栏全部同步重排。新文章在 Related 里的文案为
"Pins, coins or badges" + "3 Nov 2026"。**每加一篇都要全站同步改。**

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（8 条，position 1–8），
旧头条（质检文章）降为网格第一张。机器层由 sitemap / feed / llms.txt 收录。
上下文层新增 4 条内链：`products/index.html`（五大产品线 lede）、
`products/custom-metal-badges.html`（badge vs pin 章节）、
`products/custom-metal-swag.html`（六大品类 lede）、
`guides/process-comparison.html`（callout 第二段）。
不进导航，不进首页 Journal 精选。

**校验结果**：check.py 11 项全绿（30 页、321 张图片引用、FAQPage 15、
feed 20 条、llms.txt 26 URL、sitemap 28 条）；nav_responsive.py 126 组合通过；
1440/390 两宽度实测横向溢出均为 0px。
**校验结果**：check.py 11 项全绿（29 页、309 张图片引用、FAQPage 14、
feed 19 条、llms.txt 25 URL、sitemap 27 条）；nav_responsive.py 126 组合通过；
1440/900/390 三宽度实测横向溢出均为 0px。移动端表格超出视口是
`.table-wrap` 的 `overflow-x:auto` 既有设计，与其余 4 篇博客文章一致。

### 15.15 文章末尾深色 CTA 的口径（2026-11-03 修正）

**问题**：第八篇及之后的三篇文章（`lapel-pin-vs-challenge-coin-vs-badge`、
`lapel-pin-cost-factors-guide`、`lapel-pin-quality-inspection-guide`）在文章末尾
用了 AI 自创的 `cta-band` / `cta-band__inner` / `cta-band__actions` / 
`cta-band__link` / `btn--lg` 标记，**这五个类名在 `assets/css/styles.css` 里
从来没有定义过**。没有背景规则，于是 `lede--light` 的白字直接落在白色正文底上，
对比度只有 1.00，肉眼完全看不见。按钮文字还被 `.article__body a` 的 accent-700 
覆盖，对比度 3.42。**其中两篇当时已经上线。**

**根因不是漏写一条 CSS，是发明的类名没配套样式。** 站内既有的做法是文章末尾用 
`section--ink` 整块深色带（见 `custom-challenge-coin-sizes-guide`、
`lapel-pin-sizes-guide`、`hard-enamel-vs-soft-enamel-pins`、
`how-to-order-custom-lapel-pins-from-china`）。

**修法（已执行）**：三篇文章的 `cta-band` 整块换成 `section section--ink`，
放在 `</article>` 之后、`</main>` 之前，与其余四篇完全一致。不新增任何 CSS 类，
不造第二套口径。改完对比度：lede 1.00 → 8.24，按钮 3.42 → 15.53，h2 15.53。

**文章末尾 CTA 的唯一标准写法**（与文章正文的 `article__body` 是兄弟，不在它里面，
否则 `.article__body a` 会覆盖按钮文字颜色）：

```html
<section class="section section--ink">
  <div class="container">
    <div class="section-head section-head--center">
      <span class="eyebrow eyebrow--light">Ready to order</span>
      <h2>一句话说清这一篇要买家做什么</h2>
      <p class="lede lede--light">统一的询价说明。</p>
    </div>
    <div class="hero__actions" style="justify-content:center">
      <a href="../products/request-a-quote.html" class="btn btn--primary">Request a Factory Quote</a>
      <a href="../guides/bulk-order-guide.html" class="btn btn--ghost">Read the bulk order guide</a>
    </div>
  </div>
</section>
```

**新增校验项**：`scripts/check.py` 第 10 项 `check_classes` 扫描全站每一页的
`class` 属性，逐一在 `styles.css` 和 `assets/js/*.js` 里找对应规则，
找不到就报错（脚本运行时切换的类名计入已知集合）。
**这条检查就是为了拦住本节这类事故**——哑类名的失败是静默的：
标记本身看起来完全正确，只有渲染结果才暴露问题。
当前全站 30 页零哑类名。

**手工核查时怎么确认颜色对不对**：不要只看标记，用无头浏览器读 `getComputedStyle` 的
实际颜色和背景，再算对比度。`.lede--light` 在白底上永远是 rgba(255,255,255,.7)，
只有父级有深色背景时才成立。

### 15.16 第九篇 blog：社团与球队徽章怎么定（2026-11-05）

**新文章**：`blog/club-and-team-lapel-pins.html`
《Custom lapel pins for clubs and teams: a practical guide》。
主词 `custom lapel pins for clubs and teams`。是**场景篇**：不讲单一工艺，
讲一个组织怎么把徽章需求拆成会员徽章 / 赛事徽章 / 收藏交换章三套，
每套的尺寸、工艺、色数、数量、交期和分发方式都不一样。

**选题来源**：15.4 队列里没有，是从站内内容结构里识别出来的缺口。站内三页
产品规格都齐，但没有一页站在「俱乐部 / 球队」这个买家身份上说话。
GS-JJ 覆盖的是定价、材料工艺对比、包装、交期、佩戴保养，场景维度是空的。

**数据出处（正文零单价、零百分比、零汇率）**：

| 说法 | 出处 |
|---|---|
| 14–60 mm，25 mm 主力尺寸，30 mm 姓名牌起排，35 mm 社团徽章 | `blog/lapel-pin-sizes-guide.html` |
| 0.3 mm 最小线宽；0.4 mm 不锈钢最薄；渐变做不了；1 mm 以下摄影细节做不了 | `guides/design-file-specs.html` |
| 12 小时出 CAD 与报价；打样 3–5 工作日；生产 7–10 工作日；加急 5 天 | `company/factory.html`、`guides/bulk-order-guide.html` |
| 无最低起订量 | `company/factory.html` |
| 12 种电镀（亮/哑/复古是表面处理不是不同金属） | `products/plating-finishes.html` |
| 5 种背扣 | `products/backings.html` |
| 5 种包装方式；模具归档三年，复购不重新开模 | `guides/bulk-order-guide.html` |

**不写具体俱乐部案例**：场景篇最容易翻车的是编客户故事（"某某俱乐部订了 500 枚"）。
全文用"一个俱乐部通常要三套徽章"这种推演式写法，一个真实案例都没编。

**外链**：CPSC 总铅含量页（`cpsc.gov/lead`）、EUR-Lex REACH 1907
（`CELEX:32006R1907`）。合规提醒对应儿童成员徽章与赛事徽章。

**图片**：三张母版在 `raw-images/club-team-pins/masters/`，原始 PNG 1536×1024，
语义化命名 `blog-club-pins-bench`（上色工位近景，头条图）、
`blog-team-pins-press`（冲压机出模）、`blog-club-pins-inspection`（品控包装台）。
`scripts/blog_images.py` 新增 `club-team-pins` slug，并改成 JPG / PNG 都认
（母版是 PNG 时旧代码会报 `master missing`）。本批三张构图刻意与上一篇的
"三件产品平铺"错开：近景手部 / 工业机械 / 俯视工位。

**Related 列表扩到 8 条**：文章数变 9，规则是「其余全部、按日期倒序」，
所以 8 篇旧文章的侧栏全部同步重排。新文章在 Related 里的文案为
"Club and team pins" + "5 Nov 2026"。**每加一篇都要全站同步改。**

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（9 条，position 1–9），
旧头条（选型对比文章）降为网格第一张。`Blog.blogPost` 数组这次也一并补齐到
9 条——它此前漏了最近三篇（产品对比、成本构成、贸易条款），只维护了 5 条，
属于一直没被 `check.py` 覆盖到的盲区。机器层由 sitemap / feed / llms.txt 收录。
上下文层新增 4 条内链：`products/custom-enamel-pins.html`（五工艺 lede）、
`products/custom-metal-badges.html`（六大形状 lede）、
`guides/design-file-specs.html`（文件格式章节）、
`blog/lapel-pin-sizes-guide.html`（选尺寸章节）。
不进导航，不进首页 Journal 精选。

**og:title 漏改的坑**：从上一篇模板整页复制后，`og:title` 与 `twitter:title`
还留着上一篇的 headline（"Lapel Pin, Challenge Coin or Metal Badge..."），
跟 `<title>` 不一致。模板复制型加页必须同时校验这四个标签：
`title` / `og:title` / `twitter:title` / JSON-LD `headline`。

**校验结果**：check.py 12 项全绿（31 页、333 张图片引用、ItemList 9、
FAQPage 16、feed 21 条、llms.txt 27 URL、sitemap 29 条、零哑类名）；
nav_responsive.py 126 组合通过；1440/1024/768/390 四宽度实测横向溢出均为 0px。

### 15.17 第十篇 blog：怎么分辨工厂和贸易商（2026-11-07）

**新文章**：`blog/factory-vs-trading-company.html`
《Factory or trading company: how to tell before you order》。
主词 `how to tell a factory from a trading company`。与前九篇零撞词——
前九篇占的是尺寸、材质、电镀、背扣、硬软珐琅、成本、质检、贸易术语、
下单流程、选型对比、社团场景，这篇占「供应商身份验证」。

**选题来源**：15.4 队列里没有。竞品在包装、供应商验证、Pantone 配色、
工艺对比、价格拆解五个方向都做得深，硬碰没有优势。站内反而有大量
「自有产线」的硬证据没有文章化——六个车间、22 台 CNC、16 台压机、
每挂具 XRF、模具归档三年，这些数据散落在 `company/factory.html` 里，
没有一篇站在买家一侧的文章把它们组织成可执行的核查方法。

**写法上的自我约束（这篇最大的坑）**：题材天然容易写成自我推销。
处理方式是**通篇站在买家一侧**，写「该问什么、答案意味着什么」，
自家电厂数据只在「What countable evidence looks like」一节作为
「一个可验证的例子」出现一次。红旗信号一节写的是通用行业信号，
不指涉任何具体同行。**不写**任何具体公司名字、不写「某某公司是贸易商」
这类指控、不写查不到出处的行业统计（竞品那种「74% 的阿里工厂是贸易商」
没有可靠来源，不引用）。

**数据出处（逐条回查）**：

| 说法 | 出处 |
|---|---|
| 2009 年成立、8000㎡ 自有厂房、6 车间、240 万枚年产能、40+ 国家 | `company/factory.html` |
| 22 台 CNC / SKD11 / 0.01mm / EDM 内部角、模具归档三年 | `company/factory.html` |
| 16 台 200 吨液压摩擦压机 + 8 台热室锌合金压铸、模具上限 80mm | `company/factory.html` |
| 12 种电镀、0.2–0.5 micron 镀层 + 铜底、每挂具 XRF | `products/plating-finishes.html`、`company/factory.html` |
| 24 台点胶机器人 + 18 名手工上色师、Pantone 校准线 | `company/factory.html` |
| 逐件日光 LED 放大镜检验、背扣拉拔测试、不合格返工 | `company/factory.html` |
| ISO 9001:2015、BSCI、RoHS；CPSIA / Prop 65 / REACH / EN71-3 按需 | `guides/faq.html` |
| 打样费与开模费可抵扣、样品单件起 | `products/samples.html` |
| CAD 12 小时、生产 7–10 工作日、加急 5 天、无起订量 | `guides/bulk-order-guide.html` |

**外链**：CPSC 总铅含量页（`cpsc.gov/lead`）。EN71-3 站内已多处出现，
本文不重复引。

**图片**：三张母版在 `raw-images/factory-vs-trader/masters/`，原始 PNG
1536×1024，语义化命名 `blog-factory-workshop`（车间纵深全景，无人，头条图）、
`blog-plating-line`（挂具浸入镀液槽）、`blog-inspection-bench`（日光灯下
手持徽章对光 + XRF 探头 + 批次记录）。三张恰好对应文章三条主线——
自有车间、电镀线自有、逐件检验，图文互相咬合。`scripts/blog_images.py`
新增 `factory-vs-trader` slug。

**Related 列表扩到 9 条**：文章数变 10，规则是「其余全部、按日期倒序」，
所以 9 篇旧文章的侧栏全部同步重排。新文章在 Related 里的文案为
"Factory or trading company" + "7 Nov 2026"。**每加一篇都要全站同步改。**

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（10 条，position 1–10），
旧头条（社团篇）降为网格第一张。`Blog.blogPost` 同步到 10 条。机器层由
sitemap / feed / llms.txt 收录。上下文层新增 4 条内链：
`company/factory.html`（六大车间 lede）、`guides/bulk-order-guide.html`
（模具 lede）、`products/samples.html`（四种样品 lede）、
`blog/lapel-pin-quality-inspection-guide.html`（提交前章节）。
不进导航，不进首页 Journal 精选。

**新踩的坑：模板里的分隔符可能是字面字符**。上一篇的 eyebrow 写的是
`Club and team · Sourcing`（字面 `·`，U+00B7），不是 `&middot;` 实体。
按实体去 replace 会静默失败——脚本不报错、页面也不报错，只是 eyebrow
仍是上一篇的分类。同类还有 `&thinsp;`、`&rsquo;` 等。**做模板替换前
先 `repr()` 看一下那段源码的真实字节**，别凭肉眼猜。

**校验结果**：check.py 12 项全绿（32 页、345 张图片引用、0 缺失链接、
ItemList 10、FAQPage 17、feed 22 条、llms.txt 28 URL、sitemap 30 条、
零哑类名）；nav_responsive.py 126 组合通过；1440/1024/768/390 四宽度
横向溢出均为 0px；末尾 CTA 说明文字对比度 8.24、按钮 15.53。
### 15.18 第十一篇 blog：画图前必看——图稿怎么准备才能做出来（2026-11-10）

**新文章**：`blog/lapel-pin-artwork-guide.html`
《How to prepare artwork for custom lapel pins》。
主词 `how to prepare artwork for custom lapel pins`。与前十篇零撞词——
前十一篇占的是尺寸、材质、电镀、背扣、硬软珐琅、成本、质检、贸易术语、
下单流程、选型对比、社团场景、供应商身份验证，这篇占「图稿准备」。

**选题来源**：SITE-STRUCTURE 15.4 队列里的 P0。五家竞品（GS-JJ、bulkcustom、
maxemblem、pinsfun、miracle-custom）全都有「画图前必看」页，本站一度全无。
站内 `guides/design-file-specs.html` 已是 P0 规格页，信息量极大但从未
被文章化。这篇是它的**买家视角长文版**：规格页回答「数字是多少」，
本文回答「为什么是这个数字」+「你自己怎么查」。

**结构**：11 节 + 7 条 FAQ。核心是「五步自查法」——1:1 打印、量最细线、
量最小字高、找最窄色块间隙、放大查尖角。这节是本文的原创增量，
规格页没有。

**数据出处（逐条回查）**：

| 说法 | 出处 |
|---|---|
| 0.3mm 线宽绝对下限、0.5mm 以上为目标值 | `guides/design-file-specs.html`、`products/materials.html` |
| 0.3mm 黄铜 / 0.3mm 铁 / 0.4mm 不锈钢 | `products/materials.html` |
| 色块可见边 0.3–0.4mm；0.2mm 间隙不可靠；两色间留 0.3mm 裸金属 | `guides/design-file-specs.html` |
| 5 行文字表（直径 → 最小字高 → 对应 pt） | `guides/design-file-specs.html` |
| 三件做不出来：珐琅渐变 / 1mm 以下摄影细节 / 色块内尖角 | `guides/design-file-specs.html` |
| 硬珐琅 4 个 Pantone、软珐琅 6 个 | `guides/design-file-specs.html` |
| 5 行文件格式表（AI/EPS/PDF 最佳 → 手绘可用） | `guides/design-file-specs.html` |
| 7 条预检清单 | `guides/design-file-specs.html` |
| 12 名内部设计师免费重画 | `guides/design-file-specs.html`、`index.html` |
| 24 台点胶机器人 + 18 名手工上色师；两年后补单颜色一致 | `company/factory.html` |
| CAD 12 小时出 2D/3D 证明 + 逐项报价；确认前不开模不收开模费 | `guides/bulk-order-guide.html` |

**口径纪律**：本文一律用 `0.3mm`，**不用**首页那三处孤例数据
（首页写最小线宽 `0.18mm`、挑战币 `38-63mm`、奖牌 `50-115mm`，与全站
其余 22 处冲突）。首页孤例是既有问题，未在本轮改动，待单独处理。
本文引挑战币尺寸时一律不出数字，只链接尺寸专文。

**图片**：三张母版在 `raw-images/artwork-spec/masters/`，PNG 1536×1024，
语义化命名 `blog-artwork-desk`（开发台：屏幕上是矢量图稿与图层面板 +
桌面实体徽章、色卡、卡尺、放大镜，头条图）、
`blog-line-width-check`（放大镜下的镀金徽章细线 + 游标卡尺）、
`blog-colour-match`（日光放大灯下 Pantone 色卡扇 + 五个珐琅徽章）。
三张分别咬合文章三条主线——图稿怎么给、线宽怎么测、颜色怎么对。
`scripts/blog_images.py` 新增 `artwork-spec` slug。

**Related 列表扩到 10 条**：文章数变 11，规则是「其余全部、按日期倒序」，
所以 10 篇旧文章的侧栏全部同步重排。新文章在 Related 里的文案为
"Preparing your artwork" + "10 Nov 2026"。**每加一篇都要全站同步改。**

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（11 条，position 1–11），
旧头条（工厂 vs 贸易商）降为网格第一张。`Blog.blogPost` 同步到 11 条。
机器层由 sitemap / feed / llms.txt 收录。上下文层新增 4 条内链：
`guides/design-file-specs.html`（正文 + linkband）、
`blog/lapel-pin-sizes-guide.html`（选尺寸章节）、
`products/materials.html`（linkband）、
`blog/club-and-team-lapel-pins.html`（linkband）。
不进导航，不进首页 Journal 精选。

**新踩的坑：模板自链接可能不存在**。上一轮的做法是把 `href="旧slug.html"`
替换成新 slug，本篇的模板文章（第十篇）**没有自链接**（Related 列表不含
自己），所以那条替换的锚点不存在。本轮把 `sub()` 改成**找不到锚点就
assert 报错**，一跑就暴露出来，改成容错替换即可。这比静默通过可靠：
以后每次替换都验证命中，模板变了会立刻炸。

**校验结果**：check.py 12 项全绿（33 页、357 张图片引用、0 缺失链接、
ItemList 11、FAQPage 18、feed 23 条、llms.txt 29 URL、sitemap 31 条、
零哑类名）；nav_responsive.py 126 组合通过；1440/1024/768/390 四宽度
横向溢出均为 0px；末尾 CTA 说明文字对比度 8.24、按钮 15.53。
`btn--primary` 金底白字对比度 2.35 是**全站既有问题**（第十篇同样
报 LOW），不是本篇引入。
### 15.19 顺带修掉的历史行尾污染：三个 P1 规格页的双 CR（2026-11-10）

**问题**：`products/backings.html`、`products/materials.html`、
`products/plating-finishes.html` 三个 P1 规格页的行尾是 `\r\r\n`（双 CR），
不是正常的 `\r\n`。来源是 `4c7b2d3`（2026-11-05「Add the three P1
specification pages」）：用文本模式读 CRLF 文件再以 CRLF 写回，换行符被翻倍。
三个文件各有 187 处双 CR。

**为什么一直没被发现**：`check.py` 第 11 项 `check_eol` 的 `style()` 判定逻辑是
`crlf == lf 且 crlf > 0 → CRLF`。对双 CR 文件，`\r\r\n` 里 `\r\n` 的计数与
`\n` 的计数**恰好相等**（每个 `\r\n` 前面多一个孤立 `\r`，不影响两个计数），
于是被判成 CRLF，静默放过。这个盲区存在了 5 天。

**暴露方式**：本轮给 `products/materials.html` 加 linkband 内链，git diff 显示
**375 行变更**（188 增 187 删），而实际内容改动只有 1 行。逐字节比对发现
HEAD 版本第 16 字节起就是 `\r\r\n`。因为 `.gitattributes` 是 `* -text`
（仓库内容 = 工作区字节），双 CR 被原样提交进了 Git 历史。

**处理**：
1. `check.py` 第 11 项增加 `b'\r\r\n'` 检测，命中即 fail 并跳过后续比对；
2. 三个文件用**二进制读、字节级替换**归一化为标准 CRLF；
3. 验证归一化后与 HEAD 归一化版本**逐字节相同**（`backings`、
   `plating-finishes` 完全一致，`materials` 仅多 1 行 linkband），
   确认是纯行尾修复、零内容变化；
4. `audit_page.py products/backings.html` 实测四断点横向溢出 0px，渲染无变化。

**教训**：写脚本改文件一律二进制读写。文本模式的 `newline=''` 加 CRLF 写回，
或在 CRLF 文件上跑 `str.replace` 后再写，都会翻倍换行。排查这类问题时，
`git diff --stat` 的行数量级与实际改动量对不上，就是行尾污染的信号。
### 15.20 第十二篇 blog：电镀表面处理——12 个色名、机理与「镀层色 ≠ Pantone」（2026-11-16）

**新文章**：`blog/lapel-pin-plating-finishes-guide.html`
《How to Choose a Plating Finish for Custom Lapel Pins》。
主词 `how to choose a plating finish for custom lapel pins`。
8 节 + 7 条 FAQ + 3 张图。与前十一篇零撞词。

**选题来源**：`products/plating-finishes.html` 是站内最大的一块未成文素材。
调研结论：三个候选里它独有点最多——

- 12 个电镀色名**逐个列出**（全站 11 篇博客从未做过）；
- 表面处理的**机理**（为什么 antique 只压凹槽、bright/matte 不是两种金属）；
- **镀层色卡 ≠ Pantone 色号**的分工（金属色靠实物参考判定，珐琅色才对齐 Pantone）。

另两个候选被否：打样（sample vs render 六个维度已散在 4 篇文章讲完，净增量
最薄）、基础金属（参数在站内被写烂，只是没人换组织角度）。

**结构**：8 节 + 7 条 FAQ。骨架是「三大族群 → 逐色 → 机理 →  microns →
各工艺可达性 → 怎么下单」。

**数据出处（逐条回查）**：

| 说法 | 出处 |
|---|---|
| 12 个色名（shiny 24K gold / matte 24K gold / antique gold / silver / brushed silver / black nickel / matte black nickel / rose gold / copper / antique brass / antique silver / matte ruthenium） | `products/plating-finishes.html` |
| 镀层 0.2–0.5 micron、铜底打底 | `products/plating-finishes.html` |
| 每挂具 XRF 检测 | `products/plating-finishes.html`、`company/factory.html` |
| 同一套 12 种适用珐琅 / 压铸 / 冲压三条工艺 | `products/plating-finishes.html`、`guides/process-comparison.html` |
| 珐琅色才对齐 Pantone（与镀层色分工） | `products/plating-finishes.html`、`blog/hard-enamel-vs-soft-enamel-pins.html` |
| 冲压件可抛光 / 拉丝 / 喷砂 / 做旧 / 哑光 | `products/plating-finishes.html` |
| CAD 12 小时出 2D/3D 证明 + 逐项报价，确认前不开模不收开模费 | `guides/bulk-order-guide.html` |

**口径纪律**：镀层色名一律用产品页正式名 `Shiny 24K gold`。质检篇的
`bright 24K gold`、价格篇的 `bright gold` 是同一事实的另两种写法，
**本轮按用户决定不动**，新文章只跟产品页走。

**图片**：三张母版在 `raw-images/plating-finishes/masters/`，PNG 1536×1024，
语义化命名 `blog-plating-tank`（电镀线：钛挂具悬在琥珀色镀液槽上方、
水汽、湿地面 —— 头条图，对应「自有产线 + 逐挂具检测」）、
`blog-finish-compare`（三个同款徽章：镜面亮金 / 全哑光 / 做旧，凹槽压深
凸起留亮 —— 对应三大族群对比）、
`blog-xrf-test`（XRF 合金分析仪探头压在徽章背面，旁边卡尺与色卡 ——
对应「实测而非纸面」）。
`scripts/blog_images.py` 新增 `plating-finishes` slug。

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（12 条）+ `Blog.blogPost`
（12 条）。旧头条（图稿那篇）降为网格第一张。**不进导航，不进首页 Journal 精选。**

**Related 列表扩到 11 条**：文章数变 12，规则是「其余全部、按日期倒序」，
11 篇旧文章侧栏全部重排。

**上下文内链**：新增 4 条 —— `products/plating-finishes.html`（linkband）、
`guides/process-comparison.html`（linkband）、
`blog/hard-enamel-vs-soft-enamel-pins.html`（linkband + 正文内链），
另在正文中链到图稿那篇（珐琅色块下限与镀层的分工）。

**机器层**：sitemap 32 条、feed 24 条、llms.txt 30 URL。

**本轮挖出并修掉的两个既有 bug**：

1. **`blog/index.html` 的 `ItemList` position 5 的 `name` 一直是错的** ——
   复制粘贴时没改，url 指向「三类对比」那篇却写着「工厂 vs 贸易商」的标题。
   `check.py` 原来只校验「url 或 name 至少一个出现在可见标记里」，url 命中
   就放过，所以几轮都没抓到。现在把规则改成 **name 必须与可见卡片标题
   逐字一致**，url 与 name 都要对——数据已修正，规则已补严。
2. **`llms.txt` 尾部换行不统一**（插入时用了 LF），已归一化为 CRLF。

**本轮新踩的三个坑**：

1. **块级替换会把起始标记的开括号一起吃掉**。`replace_block(src,
   '  "mainEntity": [\n', '\n  ]\n}', faq_json)` 把 JSON 数组的 `[`
   一起替换掉了，FAQPage 缺左括号。**新块必须自己带上 `[`**。
2. **手工改生成文件会被重跑脚本静默冲掉**。补 XRF 图时直接 Edit 了生成
   的 HTML，重跑构建脚本后那张图没了。**所有对生成文件的改动都要同步
   写回构建脚本**，产物要能复现。
3. **模板文章的绝对 URL 在文件里出现 5 次**（canonical / og:url / hreflang /
   面包屑 item / `@id` + `mainEntityOfPage`）。只替换第一次会留下 4 处指向
   上一篇文章的元数据——这类错误 `check.py` 完全查不出来，页面看起来也
   正常。**绝对 URL 必须全量替换并断言无残留。**

**校验结果**：check.py 12 项全绿（34 页、369 张图片引用、0 缺失链接、
ItemList 8 处集合、FAQPage 19、feed 24 条、llms.txt 30 URL、sitemap 32 条、
零哑类名）；nav_responsive.py 126 组合通过；1440/1024/768/390 四宽度
横向溢出均为 0px；末尾 CTA 说明文字对比度 8.24、按钮 15.53。
`btn--primary` 金底白字对比度 2.35 是**全站既有问题**，不是本篇引入。

**台账**：新建本地文件 `BLOG-LEDGER.md`（已加 `.gitignore`，不入库），
记录 12 篇已写文章的主词、已占用主词清单、候选队列、口径冲突台账、
跨页面遗留项、每加一篇要动的 7 个位置。
### 15.21 第十三篇 blog：付款条件与定金结构（2026-11-18）

**新文章**：`blog/lapel-pin-payment-terms-guide.html`
《Custom Lapel Pin Payment Terms: How Deposits, Balances and Currency Actually Work》。
主词 `custom lapel pin payment terms`。7 节 + 7 条 FAQ + 3 张图。

**选题来源**：2026-11-18 做了一次全站缺口复核。台账里剩下的两个候选
（打样、基础金属）复核后都判定**净增量不足以撑一篇**，且主词分别被
`products/samples.html` 与 `products/materials.html` 硬占，做 blog 等于自竞争。
复核中新挖出两个候选：**付款条件**（主词全站零占用）与 **3D 压铸专题**。
用户拍板选付款条件。

**为什么这个题成立**：12 篇博客里**没有一篇讲付款**。质检篇有一句
「付款结构与质检时序」，贸易术语篇讲的是货权转移，都不是付款本身。
买家最紧张、最少被同行文章写透的一环。

**结构**：7 节 + 7 条 FAQ。骨架是「两节点 → 定金买到什么 → 尾款凭证 →
币种 → 价格与付款是两场谈判 → 样品与首单 → 付款 ≠ 贸易术语」。

**数据出处（逐条回查）**：

| 说法 | 出处 |
|---|---|
| 定金释放开模与生产排期；尾款在质检通过后、发货前 | `guides/bulk-order-guide.html`、`guides/faq.html`、`blog/lapel-pin-quality-inspection-guide.html` |
| 尾款可用装运单据，或用最终质检报告副本 | `guides/faq.html` |
| 条款写在报价单上而非通用条件 | `guides/faq.html`（"We agree the schedule in the quotation rather than imposing one"） |
| USD 为主，EUR/GBP/AUD/CAD 可申请；发票币种 = 报价币种 | `guides/faq.html` |
| 银行电汇为主，成熟客户可另议 | `guides/bulk-order-guide.html` |
| 样品订单全款在发货前结清 | `guides/bulk-order-guide.html` |
| 打样费可抵扣生产订单；运费按实报价 | `products/samples.html` |
| 模具费单列一次性，复单不重复付 | `guides/faq.html`、`products/materials.html`（模具归档三年） |
| 换金属 = 换模，规格在开模时固定 | `products/materials.html` |
| 量价自动套档，没有单独议价环节 | `guides/bulk-order-guide.html` |
| EXW = 在厂门口提货，对首单通常不划算 | `guides/bulk-order-guide.html`（全站唯一 EXW） |

**不写的东西**：定金百分比（站内无出处）、任何价格、退款政策、汇率数字。

**与既有文章的分工**：质检篇讲「怎么检」，本文讲「付款与检验的先后」；
贸易术语篇讲「货权在哪转」，本文讲「钱怎么付」，并顺手补上 EXW。

**图片**：三张母版在 `raw-images/payment-terms/masters/`，PNG 1536×1024，
语义化命名 `blog-payment-desk`（商务桌面：笔记本订单表、文件堆与签名笔、
灰卡上的珐琅徽章、窗边挂样品 —— 头条图，「条款写在报价单上」）、
`blog-mould-rack`（工具间钢架上的模具与冲头 + 液压压机 + 排期卡 ——
「定金买的是开模与排产」）、
`blog-inspection-docs`（深色检验台、无字几何纹铜徽章、放大镜、空白检验单、
纸箱与胶带 —— 「尾款凭证」）。
`blog-inspection-docs` **重生成过一次**：第一版徽章上生成了红白十字图案，
容易让人联想到真实医疗机构标志，不适合放买家站点，换成了无字无标志的几何纹。
`scripts/blog_images.py` 新增 `payment-terms` slug。

**入口**：进 `blog/index.html` 头条大卡 + `ItemList`（13 条）+ `Blog.blogPost`
（13 条）。旧头条（电镀那篇）降为网格第一张。**不进导航，不进首页 Journal 精选。**

**Related 列表扩到 12 条**：文章数变 13，规则是「其余全部、按日期倒序」，
12 篇旧文章侧栏全部重排。

**上下文内链**：新增 5 条 —— `guides/faq.html`（linkband）、
`blog/trade-terms-fob-cif-ddp-guide.html`（linkband）、
`blog/lapel-pin-quality-inspection-guide.html`（linkband）、
`products/samples.html`（linkband）、
`guides/bulk-order-guide.html`（正文，Payment and shipping 一节）。
正文内另有 6 条链到质检篇、基础金属页、bulk guide、成本构成篇、打样页、
贸易术语篇。

**机器层**：sitemap 33 条、feed 25 条、llms.txt 31 URL。

**本轮挖出并修掉的既有 bug**：

1. **`blog/lapel-pin-plating-finishes-guide.html` 的 JSON-LD `description`
   是上一篇文章的内容**（artwork guide 的描述）。上一轮构建脚本只替换了
   `headline`，没替换 `description`。这类错误 JSON 解析查不出来，页面也
   正常显示，只有 Google 读得到。
2. 另有 4 篇文章的 JSON-LD description 与 meta description 措辞不一致
   （语义相同、字面不同），已统一为 meta 的写法。
3. **给 `check.py` 第 3 项加了规则**：文章页的 `BlogPosting.description`
   必须与该页 `meta description` **逐字一致**。规则只作用于 `blog/` 下
   非 index 的页面——`blog/index.html` 的 `Blog.blogPost` 数组里每条自带
   描述，不该与索引页的 meta 一致（第一版规则误伤了它，已收窄）。

**校验结果**：check.py 12 项全绿（35 页、381 张图片引用、0 缺失链接、
FAQPage 20、feed 25 条、llms.txt 31 URL、sitemap 33 条、零哑类名）；
nav_responsive.py 126 组合通过；1440/1024/768/390 四宽度横向溢出均为 0px。
`btn--primary` 金底白字对比度 2.35 是**全站既有问题**，不是本篇引入。

### 15.22 第十四篇 blog：3D 压铸专题（2026-11-23）

**新文章**：`blog/3d-die-cast-lapel-pins.html`
《3D Die Cast Lapel Pins: How Cast Relief, Cutouts and Moving Parts Work》。
主词 `3D die cast lapel pins`。7 节 + 7 条 FAQ + 3 张图。

**选题来源**：台账里的候选 E。13 篇博客里没有一篇展开压铸，
站内却已经把它写进了五工艺对比表和产品页规格块——是典型的
「产品页讲了一半、博客零覆盖」的缺口。候选 F（数量分档）复核后放弃：
五档数量带只在 `guides/bulk-order-guide.html` 出现一次且不带具体数量，
写下去只能靠编数据。

**为什么这个题成立**：压铸是站内五工艺里唯一能做出**贯穿镂空**和
**活动机构**的工艺，这条独有论据在别处一个字都没写过。

**结构**：压铸是什么 → 浮雕与深度 → 镂空与活动件 → 尺寸/金属/交期 →
颜色与表面 → 模具与返单 → 什么时候不该选压铸。

**数据出处（逐条回查）**：

| 说法 | 出处 |
|---|---|
| 锌合金，两片式铸造模具 | `guides/process-comparison.html` 工艺表 |
| 多级浮雕 from 1.5 mm upward | 同上 |
| 浮雕为 raised，最小线宽不适用 | 同上 |
| 铸后喷漆，solid colours，单色一个 Pantone 步长 | 同上 Colour 表 |
| 7 to 10 business days | 同上 Tooling 表 |
| cast metal with no enamel face | 同上 Durability 列 |
| 压铸是五工艺里最复杂的模具 | 同上 Tooling 列 |
| 唯一能做 hinge / spinner / rolling part 的工艺 | 同上「How to choose」一节 |
| 内部镂空 cast into the mould，不带 pierce mark | `index.html` 3D die cast 卡 |
| Spinner, slider, hinge / bobble | `index.html` 3D die cast 卡 |
| 8 台热室锌合金压铸机，housings up to 80 mm | `company/factory.html` |
| 20 mm to 80 mm | `products/custom-enamel-pins.html` 规格块 |
| Plated, with optional painted detail | 同上 |
| 铸件吃满 12 种镀层含 antique/matte，因表面更厚更宽容 | `blog/lapel-pin-plating-finishes-guide.html` |
| 做旧效果需要有浮雕配合 | 同上 |
| relief is formed rather than pierced | `blog/lapel-pin-artwork-guide.html` |
| 模具归档三年，返单不重复付模具费 | `guides/process-comparison.html`、bulk guide |

**明确不写**：任何价格、模具费数额、压铸件的具体重量、
「压铸件质检查什么」（站内质检工序表只有 stamping / polishing /
plating / enamelling / assembly / packing 六道，**没有压铸专属检查点**，
写这个就等于编流程）。活动件一节写的是「图纸上要确认哪四项」，
不是「我们怎么检」——前者有据可依，后者没有。

**接线**：blog/index.html 新文章升头条（原头条降为网格第一张）；
`Blog.blogPost` 与 `ItemList` 同步扩到 14 条；全站 Related 扩为
「其余 13 篇、按日期倒序」；上下文内链进 `guides/process-comparison.html`、
`products/custom-enamel-pins.html`、`blog/lapel-pin-artwork-guide.html`、
`blog/lapel-pin-plating-finishes-guide.html`；机器层 sitemap 34 条 /
feed 26 条 / llms.txt 32 URL。

**本轮挖出并修掉的既有 bug（5 类，都是同一根因）**：

1. **`blog/index.html` 的 `Blog.blogPost` 里有一条挂着别的文章标题**。
   `lapel-pin-vs-challenge-coin-vs-badge.html` 那条的 headline 写成了
   「Factory or Trading Company? How to Tell Before You Order」，
   description 却是自己的。`check.py` 只校验 `ItemList`，`blogPost`
   一直是盲区——上一轮加文章时就漏过。
2. **索引页卡片标题与文章页 `<title>` 有 4 处不一致**。同一篇文章，
   列表页写「A Step-by-Step Sourcing Guide」，文章页写「A Guide」，
   用户点进去标题就变了。已统一到**文章页的 title** 为准
   （文章页 title 同时是 og:title 与社交卡片标题，是权威口径）。
3. **4 篇文章的 `og:title` / `twitter:title` 仍是旧标题**。这正是
   记忆里记过的坑：漏改 og:title 不报错、校验全绿，只是社交分享卡片
   显示上一版标题，肉眼极难发现。
4. **`feed.xml` 里同样有 4 条 title 用旧措辞**。
5. **上一次的批量修标题脚本把 `twitter:title` 的属性名从 `name`
   误写成了 `property`**（Twitter 两种都认，但属于无谓的结构改动）。
   已规范化回 `name="twitter:title"`。

**给 `check.py` 加了第 13 项 `check_titles`**：一篇文章一个标题，
四处引用必须逐字一致 —— 文章页 `<title>` ↔ 同页 `og:title`/`twitter:title`、
索引页 `Blog.blogPost` 的 headline、索引页 `ItemList` 的 name、
索引页可见卡片标题、`feed.xml` 的 item title。这条规则一加上就当场
抓出上面第 2、3、4 类共 12 处不一致。

**校验结果**（转码前）：check.py 只剩 16 项图片引用缺失（等母版去水印
后转码），其余全绿；36 页、393 张图片引用、FAQPage 21、feed 26 条、
llms.txt 32 URL、sitemap 34 条、零哑类名、84 处标题交叉校验通过。

### 15.23 第十五篇：Offset printed 胶印工艺专题（2026-11-26）

**文章**：`blog/offset-printed-lapel-pins.html`
《Offset Printed Lapel Pins: How Full Colour Artwork Changes the Process》
主词 `offset printed lapel pins`。7 节 + 7 条 FAQ + 3 张图。

**选题**：台账候选队列在第十二至十四篇后已清空，重新做了全站缺口复核。
五工艺里 hard/soft enamel 有对比篇、3D die cast 有专题篇，**die struck 与
offset printed 两篇博客零覆盖**。选胶印是因为它的独有论据更厚：产品页有
完整规格表、工艺对比页有四张表、图稿页有三段专门讲「为什么珐琅做不了」。

**独有论据**（全站仅此一篇写过）：

- 珐琅是「实心、匹配 Pantone 的液体」，**不混色**，所以渐变必须切成色带，
  在小尺寸上要么露出台阶要么整段消失 —— 这不是渲染问题，换文件解决不了
- 照片同理：25 mm 的面上人脸和细纹在压印之前就已经失去辨识度
- 颜色数无上限：hard enamel 4 个 Pantone、soft enamel 6 个，胶印是
  CMYK 无限参考，准确性判定标准从「距离 Pantone 一个色阶」变成「对着你
  自己的文件打样」
- **不切钢模**，只按设计做一块印版，因此交期 5 到 7 个工作日，是五个
  工艺里最短的
- 代价写在明处：罩子是透明不黄变环氧，**边缘是印刷面不是金属面**，耐磨
  与 die struck 不同
- 背扣上「轻量印刷件用平针或安全针」这一条

**明确不写**：印刷件的具体质检工序。站内质检工序表只有冲压、抛光、电镀、
珐琅、装配、打包六道，**没有印刷专属检查点**，写这个等于编流程。改写成
「边缘与耐磨的取舍」，讲的是买家该怎么选，不是「我们怎么检」。

**接线**：index.html 新文章升头条（原头条降为网格第一张）；blogPost 与
ItemList 扩到 15 条；全站 Related 扩为「其余 14 篇」；上下文内链进
process-comparison、design-file-specs、artwork-guide、3d-die-cast-guide；
sitemap 35 条 / feed 27 条 / llms.txt 33 URL。

**口径冲突（未合并，留待单独一轮）**：首页胶印卡片写
`non-yellowing polyurethane dome`，产品页规格表写
`Clear epoxy dome, non-yellowing`。本篇按**产品页**口径（环氧），
理由是产品页是规格的唯一来源。

**给 `check.py` 加了第 13 项 `check_tags`**：标签配平检查。

### 15.24 第十六篇《Die Struck Lapel Pins》

`blog/die-struck-lapel-pins.html`，2026-11-30。主词 `die struck lapel pins`。

**为什么是它**：五工艺里 hard/soft enamel 有对比篇、3D die cast 与
offset printed 各有专题篇，**die struck 是最后一个零覆盖的工艺**。
站内五工艺对比表、材料页「金属 × 工艺」表、产品页规格块都写了一半，
博客却没人系统展开。

**独有论据**（别处一个字都没写过）：

- **浮雕是「顶出来」不是「挖出来」**：0.4–1.2 mm 的凸起由 200 吨液压摩擦
  压机成形，图稿上的线变成凸脊，不是被切出的洞。压铸篇说过「die struck
  与 3D die cast 的浮雕是成形的不是镂空的」，本篇把这件事展开成
  「画稿该怎么改」：**没有最小线宽限制**（那是钹平工艺的限制），
  真正受约束的是**留白和图形尺寸**——拥挤的区域压不到 1.2 mm 深
- **没有 pierce mark**：浮雕工艺件的画面上没有孔，所以画面内部没有
  冲切撕裂的边缘
- **对比度全部来自金属本身**：抛光浮雕 vs 喷砂凹陷，抛光/拉丝/喷砂/做旧/
  哑光五种表面处理，且「做旧」这类表面必须靠浮雕才成立
- **没有颜色分离**：整件是同一个金属，颜色这个维度上「零」
- **实心厚度 1.0–1.5 mm**，比钹平工艺的 0.3 mm 铜 / 0.4 mm 不锈钢厚
  得多，所以重量、背扣选择都跟着变
- **模具归档三年**：返单跑原模，无新模具费——这是与胶印篇的分工点

**刻意没写的**：冲压件的质检工序。站内质检工序表只有冲压、抛光、电镀、
珐琅、装配、打包六道，**没有冲压件专属检查点**，写这个等于编流程。

**接线**：index.html 新文章升头条（原头条降为网格第一张）；blogPost 与
ItemList 扩到 16 条；全站 Related 扩为「其余 15 篇」；上下文内链进
process-comparison、custom-enamel-pins 产品页、3d-die-cast-guide、
plating-finishes-guide；sitemap 36 条 / feed 28 条 / llms.txt 34 URL。

### 15.25 金色底上的文字：全站按钮对比度事故（2026-11-30）

**用户反馈**：「文章末尾这里的字看不清啊，是白色的字，背景也是白色的！修改掉！」

**查出来的比反馈说的更大**。`assets/css/styles.css` 里 `.btn--primary` 一直是
`background: var(--accent-600); color: #fff`，金色 `#C8A45C` 配白字，
**对比度 2.35**。这不是文章末尾一个按钮的问题——全站 118 处 `.btn--primary`
（页头询价按钮、每篇正文里的询价按钮、每篇末尾 CTA、移动端底栏）
**全部**是这个组合。末端审计脚本当时只查了 `section--ink` 里的按钮，
所以其余 117 处一直没暴露。

**另一处同类事故**：`.btn--outline` 是给浅色背景设计的（透明底 + `--ink-800`
文字 + 淡墨边框）。放进 `section--ink` 里，ink 文字直接落进 ink 底板，
**对比度 1.00**，完全隐形。四个页面中招：`products/custom-enamel-pins.html`、
`products/custom-metal-swag.html`、`company/factory.html`、
`guides/bulk-order-guide.html`。`products/request-a-quote.html` 等表单页
没有 `section--ink` 收尾，**不是缺陷**，`audit_page.py` 对这种情况报
"no section.section--ink closing CTA found" 属正常。

**修法一：引入语义色 `--on-accent`**，加在 `:root` 与三套皮肤里，
表示「压在 accent 底色上的前景色」：

| 皮肤 | accent-600 | --on-accent | 对比度 |
|---|---|---|---|
| ink（默认，全站在用） | `#C8A45C` | `#06171E` | 7.76 |
| graphite | `#4A7C94` | `#FFFFFF` | 4.56 |
| porcelain | `#B4572F` | `#FFFFFF` | 4.83 |

改成写死的 `#fff` 会在换皮肤时重新塌掉——所以颜色走变量，不走字面量。

用到 `--on-accent` 的位置：`.btn--primary`（含 hover）、`.announce__badge`、
`.mobile-bar a.is-primary`、`.float-cta a:hover`、`::selection`。

**修法二：`.btn--outline` 在深色区块里换浅色描边**，写成上下文规则
`.section--ink .btn--outline`，不影响它在浅色页面上的原有样子。
末尾 CTA 三个按钮因此保持层级分明：金色实心 / 幽灵透明 / 浅色描边。

**修法三：加两道守卫**

1. `scripts/check.py` 第 13 项 `check_accent_foreground`（静态）
   ——凡是用 accent 做背景色的规则，前景不许写死浅色；
   同时检查每套皮肤都定义了 `--on-accent`。
   **注意这条规则只抓「写死的浅色前景」**，`--ink-800` 配 `--accent-500`
   这种合法搭配不报。第一版写得太宽，把 `.card__tag`、`.post-card__flag`
   全误报了，收紧后才可用。
2. `scripts/audit_page.py` 增加 `BUTTONS_JS`（动态）
   ——扫**全页**所有 `.btn`，取 `getComputedStyle` 的实际颜色和背景算对比度，
   不再只看末尾 CTA。这是本次事故能潜伏这么久的直接原因。

**当前状态**：全站 38 页扫描，低对比度按钮 **0**。
两处对比度从 2.35 → 7.76、从 1.00 → 15.53。

**教训**：**审计脚本的检查范围决定了缺陷能潜伏多久**。
原来的检查只覆盖「文章末尾的深色 CTA」，于是页头按钮、移动端底栏、
中间正文的按钮全部在监控之外。缺陷从 CSS 层扩散到 118 个实例，
却只因为审计范围窄而没被发现。改配色时要把「全页扫一遍」当默认动作，
而不是「把审计脚本指到出问题的那一处」。

### 15.25 第十七篇 blog：定制徽章包装专题（2026-12-04）

`blog/lapel-pin-packaging-guide.html`
《Custom Lapel Pin Packaging: Five Formats and How to Choose》。
主词 `custom lapel pin packaging`。7 节 + 7 条 FAQ + 3 张图。

**为什么是它**：五工艺专题全部写完之后，五篇工艺文已经把「做一枚徽章」讲透了，
但**「这枚徽章怎么到达货架」这条线全站散在五处却从没成篇**：
`guides/bulk-order-guide.html` 有一节、`blog/lapel-pin-cost-factors-guide.html`
有一段、`blog/club-and-team-lapel-pins.html` 有一张表、
`blog/how-to-order-custom-lapel-pins-from-china.html` 提了盲投、
`guides/faq.html` 有一个问答条目。买家要读完五处才能拼出全貌。

**主词零占用**：`products/backings.html` 占的是「背扣」，
`guides/bulk-order-guide.html` 占的是「批量下单」，包装这个词全站没被占过。

**独有论据**（别处一个字都没有）：

- **五种包装的完整决策表**：polybag / 吸塑背卡 / 你的印刷吊卡+条码 /
  带内衬礼盒 / 散装出口箱。站内其他地方只列过四种（成本篇说四种，
  漏了 bulk carton），本篇按多数派口径写五种
- **「看最后一双手」的选择规则**：单件零售上架要卡，批量进自己仓库不用卡，
  套装与系列进礼盒。这条规则站内从未被表述过
- **盲投（blind drop-ship）的理由**：箱单、装箱单、文件全印你的品牌，
  不出现工厂名——站内只在两篇博客各提一句，从没解释过这对分销商为什么重要
- **背卡与吊卡的功能差别**：背卡承载徽章，吊卡悬挂徽章
- **包装与数量档位的对应**：小批量吸塑/背卡、中批量吸塑或吊卡或散装、
  大批量散装出口箱
- **包装为什么单独报价**：站内原话「a real cost and a real decision」，
  不是四舍五入的零头，所以不进单价

**刻意没写的**：包装单价、纸板克重、箱型尺寸、条码制式（GS1/EAN）。
站内没有任何依据，写了就是编。

**接线**：blog/index.html 新文章升头条（原头条降为网格第一张）；
blogPost 与 ItemList 扩到 17；全站 Related 扩为「其余 16 篇」；
上下文内链进 bulk-order-guide（包装章节末尾）、
club-and-team-lapel-pins（packing 章节）、lapel-pin-cost-factors-guide；
sitemap 37 条 / feed 29 条 / llms.txt 35 URL。

**口径提示**：成本篇与 FAQ 说的是「四种格式」，bulk guide 与社团篇说的是
「五种」。**本篇用五种**（含 bulk carton），因为 bulk guide 的数量档位表
明确把 bulk carton 列为独立格式，且五种在两处出现、四种在两处出现。
成本篇与 FAQ 的「四种」是漏列，不在本文改动范围内。

**踩坑记录**：

- **模板整页复制时，`<head>` 里还有三段 JSON-LD**。我第一次做 head 替换时
  把 `<title>` 到 `</head>` 整段换掉，**连带把三段 JSON-LD 删了**，
  后面按「找 FAQPage 再往前找 script 标签」的思路就永远找不到锚点。
  正解：**整段重建 head**，三段 JSON-LD 各自手写，不要试图在替换后的
  文档里找位置
- **可见 FAQ 区块在 `article__body` 里面**。第 4 步整块替换 article__body
  时把它一起替换掉了，第 6 步再去找 `<h2 id="questions">` 自然找不到。
  正解：**FAQ 的可见区块跟着 BODY 一起生成**，不要当成独立的补丁步骤
- **`@id` 那行末尾的逗号漏了**，`json.loads` 直接报
  `Expecting ',' delimiter: line 6 column 3`。手写 JSON-LD 时逐行数逗号
- **行尾**：BODY 字符串在脚本里是 LF，写文件前要统一转 CRLF，
  否则 `check.py` 的 `check_eol` 报 mixed line endings
- **内链补丁的匹配串别带尾随换行**。三引号多行串末尾的 `
          `
  之类空白会跟着进匹配，导致 count 为 0。改成**单行锚点**更稳

### 15.26 第十八篇 blog：颜色匹配专题（2026-12-09）

`blog/lapel-pin-colour-matching.html`
《Custom Lapel Pin Colour Matching: How the Colour Is Actually Fixed》。
主词 `custom lapel pin colour matching`。7 节 + 7 条 FAQ + 3 张图。

**为什么是它**：**颜色这条线全站散落在 11 个页面，从来没有成篇**。
图稿篇有一小节、电镀篇有一个 FAQ 和一段、工艺对比页有一行、
质检篇有两段和一张图、club 篇、hard-vs-soft、offset、die-struck、
design-file-specs、factory 页、FAQ 各有几句。买家想知道
「我给了 Pantone 号，凭什么收到的颜色不一样」，得读完六七个地方
才能拼出答案。

**主词零占用**：17 篇博客主词与 12 个产品/规格页主词里，
没有任何一条是颜色。`products/plating-finishes.html` 占的是
「镀层有哪些」，本篇占的是「颜色怎么被定下来、怎么被比、返单为什么还能对上」。

**独有论据**（别处一个字都没有的完整链条）：

- **屏幕色 ≠ 实物色**：屏幕是光源，文件在别的显示器别的房间做过，
  整条链上没有任何一处是测量
- **珐琅色与电镀色走两套判定**：珐琅是液体颜料对 Pantone 参考、
  校准线上容一个 step；电镀色是金属本身的颜色，对**实物参考件**判，
  因为展厅灯下正确的金在日光下发绿、暖光下发橙
- **「上限不是颜色数，是每个色块的尺寸」**：可见边 0.3–0.4 mm，
  两色相接要留 0.3 mm 裸金属，因为研磨时釉料会移动
- **各工艺色数上限的成因**：硬珐琅研磨成薄膜 → 4 个；软珐琅不磨 → 6 个；
  压铸实色喷漆 → 1 个 step；胶印 CMYK 不设限，对的是文件打样
- **参照物整批保留、不在每批开始重新调漆**：这是返单两年后颜色还能对上的原因
- **24 台点胶机器人 + 18 名手工上色**：后者专做针探不到的凹槽，
  机器人与人手必须用同一种材料，否则一件读成两个颜色
- **批量色差靠 rack-to-rack 对标准板**，单件靠对已批样品；
  三道关口各查什么
- **为什么留样**：批次到达时，样品是你手上唯一「你批准过什么」的物证

**刻意没写的**：具体色值/色号表（那是产品页与电镀篇的活）、
Pantone 版权或代工色卡价格、「绝对无色差」这类承诺、
镀层颜色的数值容差（站内只说「实物参考件」，没有量化指标）。

**接线**：blog/index.html 新文章升头条（原头条降为网格第一张）；
blogPost 与 ItemList 扩到 18；全站 Related 扩为「其余 17 篇」；
上下文内链进 lapel-pin-plating-finishes-guide（两套颜色体系段末）、
lapel-pin-artwork-guide（屏幕色图注）、lapel-pin-quality-inspection-guide
（颜色检查图注）；sitemap 38 条 / feed 30 条 / llms.txt 36 URL。

**踩坑记录**：

- **目录（TOC）切片要含闭合标签**。切 `out[start:find('</nav>')]` 会漏掉
  `</nav>`，替换后变成两个连续 `</nav>`，`check.py` 的 `check_tags`
  立刻报「`</nav>` closes `<aside>`」。正解：切片终点用
  `find('</nav>') + len('</nav>')`
- **接线脚本必须自己统一行尾**。`io.open(..., 'w', newline='')` 把脚本里
  的 LF 原样写进 CRLF 文件，`check.py` 第 1 项直接拦下。
  正解：在写入前统一 `s.replace('\r\n', '\n').replace('\n', '\r\n')`，
  写在 save() 里，一次解决所有文件
- **`related_sync.py` 与 `blog_images.py` 是 LF，XML 与 TXT 是 CRLF**。
  改这两个脚本时用 `newline='\n'` 写，别混

### 15.27 第十九篇 blog：工装与模具专题（2026-12-15）

`blog/lapel-pin-tooling-guide.html`
《Custom Lapel Pin Tooling: Who Owns the Mould and What It Costs You》。
主词 `custom lapel pin tooling`。6 节 + 7 条 FAQ + 3 张图，正文约 3000 词。

**为什么是它**：**「模具归谁」这条线在站内散落在 10 个以上页面，从来没有成篇**。
bulk-order-guide 有模具类型与归档政策、factory 页有 22 台 CNC 与 0.01 mm、
design-file-specs 有「开模前改免费、开模后改要重开」、
faq 有样品与交期口径、factory-vs-trading 有「问清楚模具在谁手里」、
cost-factors 把模具列为报价构成之一、3d-die-cast 与 die-struck 各提了模具复杂度、
club-and-team 提了返单不重复付模具费。买家问「模具费算谁的、返单还要再付吗、
改了图模具是不是白做了」，得读完六七个地方才拼得出答案。

**主词零占用**：18 篇博客主词与 12 个产品/规格页主词里，
没有任何一条是模具或工装。`products/samples.html` 占的是「样品」，
`products/materials.html` 占的是「基础金属」，本篇占的是「工具本身的属性与归属」。

**独有论据**（别处一个字都没有的完整链条）：

- **模具是钢制负模，不是描摹的样板也不是橡胶头印模**：
  徽章压进负模，模上的凹陷与凸起变成徽章的凸起与凹陷
- **精度靠机器保证**：22 台 CNC engraving centres、SKD11 硬化钢、0.01 mm 切削公差、
  EDM 处理内角（EDM = electrical discharge machining，旋转刀具到不了的内角只能靠它）
- **三种工具不可互换**：冲压模（硬/软珐琅与冲压件）、压铸模（3D、两片、带活动件与内镂空）、
  印刷版（胶印，完全不涉及钢模）
- **一个设计一个尺寸一个模具**：第二个尺寸要第二副模，因为切深随尺寸变，
  同一副钢模扛不住两个尺寸 —— 这条解释了为什么不同尺寸常常要排两次
- **工具是订单里唯一不随数量缩放的成本**：付一次、按数量摊薄，
  所以同一设计量越大摊得越薄 —— 这是把模具单独列一行而不是并进单价的理由
- **「先看实物再开钢」是流程在保护买家**：CAD 稿免费、12 小时返回、
  proof 阶段的修改属免费服务、**批准 proof 之前不收模具费**、
  之后改图 = 新模 + 新费用 + 新一轮生产
- **档案不只是保管，是复购机制**：模具按设计归档三年，
  复购直接从生产开始（没有 re-tooling 阶段、也不收模具费），
  颜色与尺寸因此能对上首单
- **「模具在谁手里」是对供应商最硬的一问**：工厂答不上模具存在哪、存多久，
  就说明工具不在他手上 —— 这是「谁在替你保管工具」而不是「工具归谁」的区别
- **交期是分阶段的**：CAD 稿 12 小时 → 批准 → 切模 → 样品 3–5 天 →
  量产 7–10 工作日（可做 5 天 rush，视产能窗口）→ 运输
- **胶印没有钢模**：印刷版按图制备，所以跳过整个切模阶段，
  交期最短 5–7 天 —— 这是「哪种工艺省工具」的答案
- **样品与模具的关系**：样品在与量产同一副模具上做，
  所以「批准了什么」就是「会做出什么」；样品费在转量产时抵扣

**刻意没写的**：模具费的具体金额与区间（站内只说「单独一行、按数量摊薄」，
没有公开价目）、EDM 的具体电压/放电参数、SKD11 的热处理温度曲线、
模具的标准寿命次数、归档三年之外的续存政策。

**接线**：blog/index.html 新文章升头条（原头条降为网格第一张）；
blogPost 与 ItemList 扩到 19；全站 Related 扩为「其余 18 篇」；
上下文内链进 guides/bulk-order-guide（模具政策块后）、
blog/factory-vs-trading-company（模具归属段末）、
company/factory.html（Tooling workshop 卡片）；
sitemap 39 条 / feed 31 条 / llms.txt 37 URL。

**踩坑记录**：

- **`.format()` 会被 JSON-LD 里的花括号吃掉**。`"mainEntityOfPage": { "@type": ... }`
  这类字面量放在 `.format()` 的模板串里会直接抛 `KeyError: '\n    "@type"'`。
  正解：模板串里用 `__SLUG__` / `__TITLE__` 这类占位符，
  写完之后 `.replace()` 逐个替换，不让 format 碰花括号
- **`.replace()` 掉 `</title>` 会连带吃掉 meta 的闭合符**。
  把 `content="{title}</title>` 当替换模板，结果 og:title 变成
  `content="标题` —— 引号和尖括号都没了，`check.py` 的 `check_titles` 报
  「og:title differs from the article title」。正解：模板写成 `content="{title}"`，
  不要把 `</title>` 放进替换串
- **接线脚本必须可重入**。上一轮跑到一半失败会留下半成品，
  重跑时 `assert n == 1` 会在已完成的那步直接挂掉。正解：
  写之前先判断目标标记是否已在文件里，已在就跳过那一步
- **站内卡片的正文是 `<li>` / `<p class="card__text">` 结构，
  不是 dt/dd**。批量加链接前先 `grep -n -B2 -A2` 看真实缩进与标签，
  否则 old 串永远匹配不上
- **母版文件名必须与 `blog_images.py` 的映射一致**。脚本按显式映射
  「母版名 → 输出名」一一对应，输入名和输出名是同一个字符串。
  母版叫 `tooling-cnc.png` 而映射写 `blog-tooling-cnc` 时，
  脚本报 `master missing`——它找的是 `blog-tooling-cnc.jpg/png`。
  正解：**在生成母版时就按输出名命名**（`blog-tooling-cnc.png`），
  别等转码时才改名
