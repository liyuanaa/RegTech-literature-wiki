# 部署到 GitHub Pages（Browse + Search，静态托管）

本文记录将 RegTech Literature Wiki 部署为**公开可访问网页**的完整流程与踩坑修复。
最终成果：一个纯静态站点，托管在 GitHub Pages 上，任何人都能通过链接访问
**Browse（浏览）** 和 **Search（搜索）**，无需后端、零成本。

- **仓库**：`https://github.com/liyuanaa/RegTech-literature-wiki`（私有）
- **网站**：`https://liyuanaa.github.io/RegTech-literature-wiki/`
- **上线功能**：📖 Browse · 🔎 Search
- **暂未上线**：💬 Chat（需持续运行的 AI 后端，GitHub Pages 无法托管；已用开关隐藏，日后可一键恢复）

---

## 一、为什么这样部署

| 方案 | Browse | Search | Chat | 成本 | 说明 |
|---|---|---|---|---|---|
| **GitHub Pages（本文）** | ✅ | ✅ | ❌ | 免费 | 纯静态，最省事 |
| Vercel + Render | ✅ | ✅ | ✅ | 免费额度 | 需额外挂 AI 后端 |
| VPS + Docker | ✅ | ✅ | ✅ | 有成本 | 完全自控 |

**核心约束**：GitHub Pages 只能托管静态文件（HTML/CSS/JS），跑不了 Node/Python 服务进程。
所以：

- Browse / Search 是纯客户端逻辑 → 可静态导出，完美适配。
- Chat 依赖持续运行的 agentic 后端 → 无法在 Pages 上运行，故隐藏。

---

## 二、关键设计：一个开关，不破坏其他部署方式

所有改动都由环境变量控制，**只在 GitHub Pages 构建时生效**，本地 `pnpm dev`、
Vercel、Docker 等带后端的部署完全不受影响、行为不变。

| 环境变量 | 作用 | Pages 构建时的值 |
|---|---|---|
| `STATIC_EXPORT` | 开启 Next.js 静态导出（`output: "export"`） | `true` |
| `NEXT_PUBLIC_BASE_PATH` | 项目仓库的 `/<repo>` 路径前缀 | 由 `configure-pages` 自动解析 |
| `NEXT_PUBLIC_ENABLE_CHAT` | 是否显示 Chat 界面 | `false` |
| `WIKI_DIR` | wiki 源目录（供 `wiki-fs` 读取） | `../wiki` |

> 日后要上线 Chat：部署一个 RAG 后端，把 `NEXT_PUBLIC_ENABLE_CHAT` 设为 `true`、
> `NEXT_PUBLIC_API_URL` 指向后端地址即可，前端代码无需再改。

---

## 三、代码改动清单

### 1. `web/next.config.ts` — 条件式静态导出

```ts
const isStaticExport = process.env.STATIC_EXPORT === "true";
const basePath = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.join(__dirname),
  ...(isStaticExport
    ? {
        output: "export",           // 导出为纯静态 out/ 目录
        trailingSlash: true,        // /path/ → /path/index.html，深链不 404
        images: { unoptimized: true }, // Pages 无图片优化器
        ...(basePath ? { basePath, assetPrefix: basePath } : {}),
      }
    : {}),
};
```

### 2. `web/src/lib/base-path.ts` — 新增，修复静态资源路径

项目仓库的网址带 `/<repo>/` 前缀，`fetch("/wiki-index.json")` 这种绝对路径会 404。
`<Link>` 会自动加前缀，但裸 `fetch` 不会，故需要这个辅助函数：

```ts
export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH ?? "";
export function withBasePath(path: string): string {
  const clean = path.startsWith("/") ? path : `/${path}`;
  return `${BASE_PATH}${clean}`;
}
```

### 3. `web/src/app/search/page.tsx` — 搜索索引加前缀

```ts
import { withBasePath } from "@/lib/base-path";
// ...
fetch(withBasePath("/wiki-index.json"), { cache: "no-store" })
```

### 4. `web/src/lib/site-config.ts` — Chat 开关

```ts
// 默认开启；Pages 构建设 NEXT_PUBLIC_ENABLE_CHAT=false 时隐藏 Chat
chatEnabled: process.env.NEXT_PUBLIC_ENABLE_CHAT !== "false",
```

### 5. `web/src/components/nav.tsx` — 隐藏 Chat 入口

```ts
const LINKS = [
  { href: "/search", label: "Search", icon: Search },
  { href: "/wiki", label: "Browse", icon: Library },
  ...(siteConfig.chatEnabled
    ? [{ href: "/", label: "Chat", icon: MessageSquare }]
    : []),
];
// Logo 链接：Chat 关闭时指向 /wiki 而非 /
```

### 6. `web/src/app/page.tsx` — 首页重定向

首页原本是 Chat。Chat 关闭时，访客进来会看到死界面，故重定向到 Browse：

```ts
useEffect(() => {
  if (!siteConfig.chatEnabled) router.replace("/wiki");
}, [router]);
```

> ⚠️ **Rules of Hooks**：两个 `useEffect` 都要放在 `if (!chatEnabled) return null;`
> **之前**，否则提前 return 会破坏 Hook 调用顺序、导致运行时报错。

### 7. `web/public/.nojekyll` — 新增空文件

GitHub Pages 默认用 Jekyll 处理站点，会**忽略 `_next/` 这类下划线开头的目录**，
导致 CSS/JS 全部 404、页面无样式。`.nojekyll` 关掉 Jekyll。
（放 `public/` 下会被复制进 `out/`。）

---

## 四、自动部署工作流

`.github/workflows/deploy.yml`：push 到 main 自动构建并发布。核心步骤：

```yaml
name: Deploy Wiki to GitHub Pages
on:
  push:
    branches: [main]
    paths: ["web/**", "wiki/**", "scripts/export_wiki.py", ".github/workflows/deploy.yml"]
  workflow_dispatch:            # 支持手动触发

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - uses: pnpm/action-setup@v4
        with: { version: 11.10.0 }    # ← 关键：pin 到本地验证通过的版本
      - uses: actions/setup-node@v4
        with: { node-version: "22", cache: pnpm, cache-dependency-path: web/pnpm-lock.yaml }
      - id: pages
        uses: actions/configure-pages@v5
      - name: Build search index
        run: python scripts/export_wiki.py
      - name: Install web dependencies
        run: pnpm install --frozen-lockfile
        working-directory: web
      - name: Build static site
        working-directory: web
        env:
          STATIC_EXPORT: "true"
          NEXT_PUBLIC_BASE_PATH: ${{ steps.pages.outputs.base_path }}
          NEXT_PUBLIC_ENABLE_CHAT: "false"
          WIKI_DIR: ../wiki
          NEXT_PUBLIC_SITE_TITLE: RegTech Literature Wiki
          NEXT_PUBLIC_SITE_DESCRIPTION: A Wikipedia-style synthesis of the RegTech research literature.
        run: pnpm build
      - uses: actions/upload-pages-artifact@v3
        with: { path: web/out }
  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

---

## 五、踩坑记录（重要）

这次部署 CI 连续失败两次，根因都在 `pnpm install` 步骤。完整诊断过程如下。

### 坑 1：`packages field missing or empty`

- **现象**：CI 的 `Install web dependencies` 步骤报 `ERROR packages field missing or empty`。
- **根因**：`web/pnpm-workspace.yaml` 是坏的——含半成品占位符文本
  （`allowBuilds: sharp: set this to true or false`），且缺 `packages:` 字段。
  只要存在 `pnpm-workspace.yaml`，pnpm 就强制要求非空的 `packages:` 字段。
- **修复**：重写该文件，声明 `web/` 自身为唯一包：

  ```yaml
  packages:
    - .
  ```

### 坑 2：`ERR_PNPM_IGNORED_BUILDS`（退出码 1）

- **现象**：`packages` 错误修好后，install 仍以退出码 1 失败，报
  `Ignored build scripts: sharp, unrs-resolver`。
- **根因**：pnpm 10+ 引入安全机制——遇到被忽略的**原生构建脚本**会强制以退出码 1 结束。
  `sharp` / `unrs-resolver` 带原生构建脚本，而我们用 `images: { unoptimized: true }`
  关掉了图片优化、根本用不到 sharp，所以要**明确忽略**它们并**关掉这个硬失败**。
- **修复**：在 `pnpm-workspace.yaml` 里加两项（`strictDepBuilds` 用 camelCase）：

  ```yaml
  strictDepBuilds: false          # 关掉“忽略构建脚本即失败”的硬报错
  ignoredBuiltDependencies:       # 明确跳过这两个原生依赖的构建
    - sharp
    - unrs-resolver
  ```

### 坑 3：本地 pnpm 11 通过，CI pnpm 10 仍失败

- **现象**：本地用 pnpm 11.10.0 验证 `--frozen-lockfile` 退出码为 0，但 CI（pnpm 10）
  依旧失败。
- **根因**：`strictDepBuilds` 等配置在 pnpm 不同大版本间行为不一致；且 **pnpm 11 已
  不再读取 `package.json` 的 `pnpm` 字段**（会警告 `The "pnpm" field ... is no longer
  read`），所有相关配置必须写在 `pnpm-workspace.yaml` 里。
- **最终修复**：把 CI 的 pnpm 版本 **pin 到与本地验证通过的完全相同的 `11.10.0`**，
  消除版本行为差异。即 `pnpm/action-setup@v4` 的 `version: 11.10.0`。

### 最终生效的 `web/pnpm-workspace.yaml`

```yaml
packages:
  - .

strictDepBuilds: false

ignoredBuiltDependencies:
  - sharp
  - unrs-resolver
```

### 经验教训

1. **CI 环境要和本地验证环境一致**。版本差异（尤其包管理器大版本）是最隐蔽的失败源，
   pin 死版本比赌“恰好兼容”可靠得多。
2. **打补丁失败两次就停下做根本诊断**。这次是查清了“pnpm 11 不读 package.json 的
   pnpm 字段”“配置只认 pnpm-workspace.yaml”这两个事实后，才一次调好。
3. **本地用 CI 的确切命令验证**（`pnpm install --frozen-lockfile`），并检查**退出码**，
   而非只看输出有没有 error 字样。

---

## 六、GitHub 网页端操作（一次性）

代码推送后，在 GitHub 上完成三步：

1. **设为私有仓库**（保护 `raw_markdown/papers/` 下的论文全文版权内容）
   Settings → Danger Zone → Change repository visibility → Make private。
   > 静态站点 `out/` 不含论文全文，只发布 wiki 综述页 + 搜索索引；风险仅在仓库本身是否公开。
   > GitHub 免费账户支持“私有仓库 + 公开 Pages”。

2. **启用 Pages**：Settings → Pages → **Source** 选 **GitHub Actions**
   （⚠️ 不是 "Deploy from a branch"）。选中即自动生效，无需保存按钮。

3. **触发部署**：Actions 标签 → 若未自动运行，点 "Deploy Wiki to GitHub Pages" →
   Run workflow → 选 `main` → 运行。约 3–5 分钟变绿。

---

## 七、日常更新流程

每次 `/wiki-build` 或手动改了 `wiki/` 内容后：

```bash
python scripts/export_wiki.py          # 重建搜索索引 web/public/wiki-index.json
git add wiki/ web/public/wiki-index.json
git commit -m "wiki update: $(date +%Y-%m-%d)"
git push                               # push 到 main → 工作流自动重新构建并发布
```

无需任何手动构建或重启——GitHub Actions 全自动完成。

---

## 八、本地复现 CI 构建（调试用）

用与 CI 完全一致的环境本地验证（Windows Git Bash 下需 `MSYS_NO_PATHCONV=1` 关掉路径转换）：

```bash
# 1. 重建搜索索引
python scripts/export_wiki.py

# 2. 安装（CI 确切命令）
cd web && pnpm install --frozen-lockfile

# 3. 静态导出构建（模拟 CI 环境变量）
MSYS_NO_PATHCONV=1 \
STATIC_EXPORT=true \
NEXT_PUBLIC_BASE_PATH=/RegTech-literature-wiki \
NEXT_PUBLIC_ENABLE_CHAT=false \
WIKI_DIR=../wiki \
  ./node_modules/.bin/next build

# 4. 检查产物
ls out/                    # 应含 index.html、_next/、.nojekyll、wiki-index.json、wiki/、search/
```

产物在 `web/out/`，可用任意静态服务器预览（如 `npx serve out`）。

---

## 附：改动文件一览

| 文件 | 类型 | 作用 |
|---|---|---|
| `web/next.config.ts` | 改 | 条件式静态导出 + basePath |
| `web/src/lib/base-path.ts` | 新增 | 静态资源路径前缀辅助 |
| `web/src/app/search/page.tsx` | 改 | 搜索索引 fetch 加前缀 |
| `web/src/lib/site-config.ts` | 改 | Chat 开关 |
| `web/src/components/nav.tsx` | 改 | 隐藏 Chat 入口、Logo 改指向 |
| `web/src/app/page.tsx` | 改 | Chat 关闭时首页重定向到 Browse |
| `web/public/.nojekyll` | 新增 | 关闭 Jekyll，保住 `_next/` 目录 |
| `web/pnpm-workspace.yaml` | 修复 | packages 字段 + 关掉构建脚本硬失败 |
| `.github/workflows/deploy.yml` | 新增 | 自动构建并发布到 Pages，pnpm pin 11.10.0 |
