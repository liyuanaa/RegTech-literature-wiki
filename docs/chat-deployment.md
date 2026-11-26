# Chat 功能部署指南

GitHub Pages 是纯静态托管，无法运行 Python 进程。Chat 功能需要一个独立的 FastAPI 后端（`rag/`），部署在 Render.com，GitHub Pages 前端通过公网 URL 调用它。

---

## 架构

```
用户浏览器
  │
  ├─ Search / Browse → GitHub Pages 静态文件（无需后端）
  │
  └─ Chat → GitHub Pages 前端 → Render.com 后端（rag/）→ DeepSeek API
```

---

## 一次性配置步骤

### 步骤 1：提交配置文件到 GitHub

```bash
cd "E:\科研积累\RegTech-literature-wiki"
git add render.yaml .github/workflows/deploy.yml docs/chat-deployment.md
git commit -m "feat: enable Chat deployment via Render backend"
git push origin main
```

### 步骤 2：在 Render 部署后端

1. 打开 [render.com](https://render.com)，用 GitHub 账号登录
2. **New → Web Service** → 选择 `RegTech-literature-wiki` 仓库
3. Render 自动读取 `render.yaml`，服务名为 `regtech-wiki-rag`
4. 在 **Environment** 页面手动添加以下 3 个环境变量（敏感信息，不写入代码）：

   | 变量名 | 值 |
   |---|---|
   | `RAG_OPENAI_BASE_URL` | `https://api.deepseek.com/v1` |
   | `RAG_OPENAI_API_KEY` | `sk-9cd995b0b1d0458d9a04dfaf18a1d439` |
   | `RAG_GEN_MODEL` | `deepseek-flash` |

   > ⚠️ 模型名必须是 `deepseek-flash`（全小写）

5. 点 **Create Web Service**，等待部署完成（约 2-3 分钟）
6. 记下服务 URL，格式：`https://regtech-wiki-rag.onrender.com`

验证后端正常：
```bash
curl https://regtech-wiki-rag.onrender.com/health
# 应返回：{"ok":true,"mode":"agentic","gen_model":"deepseek-flash",...}
```

### 步骤 3：添加 GitHub Secret

1. GitHub 仓库 → **Settings → Secrets and variables → Actions**
2. **New repository secret**：
   - Name：`BACKEND_URL`
   - Value：Render 服务 URL（如 `https://regtech-wiki-rag.onrender.com`）
3. 保存

### 步骤 4：触发 GitHub Pages 重新部署

修改 `web/` 下任意文件（或手动触发 workflow）：

```bash
cd "E:\科研积累\RegTech-literature-wiki"
touch web/public/robots.txt
git add web/public/robots.txt
git commit -m "trigger: enable Chat on GitHub Pages"
git push origin main
```

> 💡 或者直接在 GitHub → Actions → "Deploy Wiki to GitHub Pages" → Run workflow 手动触发

---

## 验证部署

等待 GitHub Actions 完成（约 2-3 分钟），然后访问你的 GitHub Pages 网址：

```
https://<你的GitHub用户名>.github.io/RegTech-literature-wiki/
```

应该能看到三个功能：
- 🔍 **Search** (`/search`) - 搜索 wiki 内容
- 📖 **Browse** (`/wiki`) - 浏览 wiki 页面
- 💬 **Chat** (`/`) - 对话界面（使用 DeepSeek）

---

## 日常维护

### Render 免费套餐限制

- 15 分钟无请求后自动休眠，首次唤醒需 10-30 秒
- 每次重启后对话历史（`rag/threads.db`）丢失（磁盘是临时的）
- 这对研究用途完全可接受

### 更新 wiki 内容后

wiki 内容（`wiki/`、`raw_markdown/`）在 git 仓库中，Render 部署时已 clone，**无需额外操作**。若要让 Render 获取最新 wiki，在 Render dashboard 手动触发 redeploy（它会重新 clone 最新 commit）。

### 更换 DeepSeek API Key

若 API Key 变更：
1. 在 Render dashboard → Environment 修改 `RAG_OPENAI_API_KEY`
2. Save Changes，服务自动重启

### 重置 GitHub Secret（Render URL 变了）

若 Render 服务 URL 变化：
1. GitHub → Settings → Secrets → 更新 `BACKEND_URL`
2. 触发一次 GitHub Pages 重新部署（让新 URL 编译进前端 JS）

---

## 关键文件

| 文件 | 作用 |
|---|---|
| `render.yaml` | Render 部署配置（build/start 命令，非敏感环境变量） |
| `.github/workflows/deploy.yml` | GitHub Pages CI，`NEXT_PUBLIC_API_URL` 从 Secret 注入 |
| `rag/config.py` | 后端配置，读取 `RAG_*` 环境变量 |
| `web/src/lib/api.ts` | 前端 API URL 解析，`NEXT_PUBLIC_API_URL` 优先 |
| `.env` | 本地开发配置，**不提交到 git** |

---

## 本地测试（开发用）

```bash
cd "E:\科研积累\RegTech-literature-wiki"
python scripts/build_and_serve.py
```

访问 http://localhost:3000 测试完整功能。
