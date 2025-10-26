产品需求文档（PRD）

产品名称：AI 脑图生成器网站（MVP）
版本：v1.0（MVP）

一、项目背景

用户在学习、科研、写作和项目管理中经常需要快速整理复杂的信息结构。传统脑图软件大多需要手动编辑，效率低下，不适合信息量大、动态变化快的场景。
本项目旨在开发一个基于 AI 的在线脑图生成器网站，用户可通过输入文本或上传 PDF，即可快速生成可视化的脑图，从而提升信息整理与知识管理的效率。

二、项目目标

提供简洁的在线脑图生成工具，降低用户整理信息的门槛。

支持文本与 PDF 两种输入方式，快速生成可交互的脑图。

提供基础用户系统，支持游客体验和注册用户使用。

保留广告位以支持后续商业化。

为后续功能扩展（脑图编辑、导出、历史保存等）奠定技术架构基础。

三、MVP 范围

输入方式

文本输入 → 生成脑图
  - 游客：最多 2000 字符
  - 注册用户：最多 10000 字符

PDF 上传（≤10MB） → 解析并生成脑图
  - 仅注册用户可用
  - 支持文本型 PDF（扫描版/图片型 PDF 在 MVP 不支持，提示用户转换）
  - 自动提取前 20000 字符用于生成

脑图展示

前端渲染可交互脑图（缩放、拖拽、节点展开/折叠）

节点 hover 显示完整文本

用户系统

游客模式：
  - 文本输入最多 2000 字符
  - 生成脑图最多 20 个节点，最多 3 层深度
  - 每小时最多生成 3 次（IP 限制）
  - 不支持 PDF 上传

注册用户：
  - 文本输入最多 10000 字符
  - 生成脑图最多 100 个节点，最多 5 层深度
  - 每小时最多生成 20 次
  - 支持 PDF 上传

注册/登录方式：邮箱注册/登录（Google OAuth 后续加入）

广告位

首页、生成页预留广告容器（空）
  - 不影响核心功能交互
  - 为接入 Google AdSense 预留位置

非功能需求

文本生成 ≤5s，PDF 生成 ≤10s（P95）

错误处理：
  - 文件大小/格式错误：明确提示用户
  - PDF 解析失败：提示"无法解析，请上传文本型 PDF"
  - AI 生成失败：提示"生成失败，请简化输入或重试"
  - 速率限制：提示"超过使用次数，请稍后再试"

响应式设计（PC + 移动端）

数据隐私：
  - 游客生成的脑图不存储原始输入
  - 注册用户输入数据仅用于生成，生成后立即删除
  - 不保存 PDF 文件内容
  - MVP 不保存历史脑图

四、非MVP功能（后续迭代）

脑图编辑（节点增删改、拖拽结构调整）

脑图导出（PNG / PDF）

历史脑图保存与管理

第三方登录（Google OAuth）

广告投放（接入 Google AdSense）

多格式文件输入（Word、Markdown）

五、用户场景

学生：快速整理课程笔记为脑图。

研究人员：上传论文 PDF，自动生成知识结构图。

上班族：输入会议纪要文本，生成可视化任务结构。

创作者：用脑图快速构思文章、视频脚本。

六、核心功能流程
1. 文本输入生成脑图

用户 → 输入文本 → 点击生成 → 后端调用 AI 模型解析 → 输出 JSON 结构 → 前端渲染脑图

2. PDF 上传生成脑图

用户 → 上传 PDF → 后端解析 PDF → AI 模型生成 JSON → 前端渲染脑图

3. 用户登录注册

游客：直接进入生成页，但功能有限制

注册用户：邮箱注册/登录，解锁完整功能

七、技术架构
前端

框架：Next.js 14 + React 18 + TypeScript

UI：Tailwind CSS + shadcn/ui

脑图渲染：react-flow（优先）或 d3.js

状态管理：Zustand（轻量级）

后端

框架：FastAPI + Python 3.11+

AI 模型：
  - 主选：OpenAI GPT-4-turbo（稳定性高，结构化输出好）
  - 备选：Anthropic Claude 3.5 Sonnet（降低成本）
  - 返回格式：JSON Schema 严格模式

PDF 解析：PyMuPDF (fitz) - 速度快，支持文本提取

鉴权：JWT (access token 15min, refresh token 7天)

速率限制：Redis + Sliding Window 算法

数据库

Supabase (PostgreSQL)
  - 用户表：id, email, password_hash, created_at, usage_count
  - 会话表：session_id, user_id, expires_at
  - MVP 不存储脑图数据

部署

前端：Vercel（自动 HTTPS + CDN）

后端：Docker + 云服务器（阿里云/AWS Lightsail）

Redis：云端 Redis（用于速率限制）

数据格式定义

脑图 JSON 结构：
```json
{
  "root": {
    "id": "root",
    "label": "中心主题",
    "children": [
      {
        "id": "node-1",
        "label": "一级节点",
        "children": [
          {
            "id": "node-1-1",
            "label": "二级节点",
            "children": []
          }
        ]
      }
    ]
  }
}
```

AI Prompt 模板：
```
请将以下内容转换为脑图结构，输出 JSON 格式：
- 最多 {max_nodes} 个节点，最多 {max_depth} 层
- 使用层级关系表达逻辑结构
- 每个节点 label 不超过 50 字

内容：
{user_input}
```

八、验收标准（MVP）

功能验收：

游客可输入文本（≤2000字符）并生成脑图（≤20节点，≤3层）

注册用户可输入文本（≤10000字符）、上传 PDF（≤10MB）并生成脑图（≤100节点，≤5层）

脑图可缩放、拖拽、展开/折叠节点

PDF 上传验证：大小超限/格式错误/扫描版 PDF 时明确提示

速率限制生效：游客 3次/小时，注册用户 20次/小时

首页、生成页有广告容器，不影响核心交互

移动端与 PC 端均可正常使用

性能验收：

文本生成 P95 ≤ 5s，P99 ≤ 8s

PDF 生成 P95 ≤ 10s，P99 ≤ 15s

API 成功率 ≥ 95%

前端首屏加载 ≤ 2s（LCP）

安全验收：

JWT token 正确过期和刷新

速率限制无法绕过（IP + 用户双重验证）

密码使用 bcrypt 加密存储

输入内容经过 XSS 过滤

九、成本预估

AI 调用成本（OpenAI GPT-4-turbo）：

游客：平均 2000 字符输入 ≈ 1500 tokens，输出 ≈ 500 tokens → $0.02/次

注册用户：平均 5000 字符输入 ≈ 3500 tokens，输出 ≈ 1000 tokens → $0.055/次

PDF 用户：平均 10000 字符提取 ≈ 7000 tokens，输出 ≈ 1500 tokens → $0.09/次

月成本预估（假设 1000 注册用户，3000 游客使用）：

游客：3000 次 × $0.02 = $60

注册用户文本：5000 次 × $0.055 = $275

注册用户 PDF：1000 次 × $0.09 = $90

AI 总成本：$425/月

服务器成本：

后端云服务器（2核4G）：$20/月

Redis 云服务（256MB）：$10/月

Supabase 免费版（MVP 足够）：$0

Vercel 免费版（MVP 足够）：$0

服务器总成本：$30/月

月总成本：$455

变现路径（后续）：

广告收入：预计 $100-300/月（接入 Google AdSense 后）

付费订阅（未来）：$9.9/月 无限次数 + 历史保存

十、风险与限制

技术风险：

AI 生成质量不稳定：复杂内容可能生成结构混乱
  - 缓解：提供"重新生成"按钮，限制输入复杂度

PDF 解析准确率有限：扫描版、表格、图表无法处理
  - 缓解：明确提示仅支持文本型 PDF，提供转换工具推荐

API 调用超时：大文件可能超过 10s
  - 缓解：前端显示进度条，后端设置 30s 超时

产品风险：

用户留存低：免费用户可能用完即走
  - 缓解：引导注册，提供"保存脑图"等增值功能（后续迭代）

成本过高：AI 调用成本随用户增长线性上升
  - 缓解：限制使用次数，引导付费订阅

竞品压力：类似产品（Xmind AI、ChatMind）已有市场份额
  - 缓解：专注简洁体验，快速迭代差异化功能

合规风险：

用户上传敏感内容（隐私、版权）
  - 缓解：服务条款明确禁止，不存储上传内容

十一、实施计划

第 1 周：环境搭建 + 用户系统开发
  - 搭建 Next.js + FastAPI 基础架构
  - 实现邮箱注册/登录 + JWT 鉴权
  - 配置 Supabase 数据库

第 2 周：文本输入 → 脑图生成
  - 接入 OpenAI API，调试 Prompt
  - 实现前端脑图渲染（react-flow）
  - 添加速率限制（Redis）

第 3 周：PDF 上传 → 脑图生成
  - 集成 PyMuPDF 解析 PDF
  - 实现文件上传、格式验证
  - 完善错误处理

第 4 周：前端界面优化 + 广告位预留
  - UI/UX 优化，响应式设计
  - 预留广告容器
  - 移动端适配

第 5 周：测试、Bug 修复、上线 MVP
  - 性能测试（压测、P95/P99 延迟）
  - 安全测试（SQL 注入、XSS、速率限制绕过）
  - 上线部署、监控配置


十二、API 合约（MVP）

后端基准 URL：`/api`

### 脑图生成

**`POST /api/generate-mindmap-text`**
- 功能：根据纯文本生成脑图 JSON
- 请求头：
  - `Content-Type: application/json`
  - `Authorization: Bearer <access_token>`（游客可不带）
- 请求体：
  ```json
  {
    "text": "string (必填，游客≤2000字符，注册用户≤10000字符)",
    "maxNodes": "number (可选，默认：游客20/注册用户100，最大：200)",
    "maxDepth": "number (可选，默认：游客3/注册用户5，最大：10)"
  }
  ```
- 响应体（成功）：
  ```json
  {
    "data": {
      "root": {
        "id": "root",
        "label": "中心主题",
        "children": [...]
      }
    },
    "error": null
  }
  ```
- 速率限制：游客 3 次/小时，注册用户 20 次/小时

**`POST /api/generate-mindmap-pdf`**
- 功能：上传 PDF，解析后生成脑图 JSON（仅注册用户）
- 请求头：
  - `Content-Type: multipart/form-data`
  - `Authorization: Bearer <access_token>` (必填)
- 表单字段：
  - `file`: PDF文件（≤10MB，仅文本型 PDF）
  - `maxNodes`: number（可选，默认100，最大200）
  - `maxDepth`: number（可选，默认5，最大10）
- 响应体：同 `generate-mindmap-text`
- 速率限制：注册用户 20 次/小时

### 用户认证

**`POST /api/auth/register`**
- 请求体：
  ```json
  {
    "email": "string (必填，符合 RFC 5322 格式)",
    "password": "string (必填，8-64字符，至少包含数字+字母)"
  }
  ```
- 响应体：
  ```json
  {
    "data": { "userId": "uuid" },
    "error": null
  }
  ```
- 注：MVP不发送邮箱验证邮件，注册即可登录

**`POST /api/auth/login`**
- 请求体：`{ "email": string, "password": string }`
- 响应体：
  ```json
  {
    "data": {
      "accessToken": "string (15分钟有效)",
      "refreshToken": "string (7天有效)"
    },
    "error": null
  }
  ```

**`POST /api/auth/refresh`**
- 请求体：`{ "refreshToken": string }`
- 响应体：
  ```json
  {
    "data": { "accessToken": "string" },
    "error": null
  }
  ```

### 脑图数据结构（Mindmap Schema）

```json
{
  "root": {
    "id": "string (唯一标识)",
    "label": "string (节点文本，≤200字符)",
    "children": [
      {
        "id": "string",
        "label": "string",
        "children": []
      }
    ]
  }
}
```

统一响应封装：

```json
{
  "data": "any (成功时非null)",
  "error": {
    "code": "string (业务错误码，如 INVALID_ARGUMENT)",
    "message": "string (用户友好提示)",
    "details": "object (可选，额外信息)"
  } | null
}
```

十三、错误码与约定

### HTTP 状态码

| 状态码 | 业务错误码 | 说明 | 示例场景 |
|--------|-----------|------|----------|
| 200 | - | 成功 | 正常生成脑图 |
| 400 | `INVALID_ARGUMENT` | 参数不合法 | 文本超长、email格式错误 |
| 400 | `INVALID_PASSWORD` | 密码不符合要求 | 少于8字符、无数字 |
| 401 | `UNAUTHORIZED` | 未登录或 token 失效 | token 过期 |
| 403 | `FORBIDDEN` | 权限不足 | 游客上传 PDF |
| 413 | `PAYLOAD_TOO_LARGE` | 文件过大 | PDF > 10MB |
| 415 | `UNSUPPORTED_MEDIA_TYPE` | 文件类型不支持 | 上传扫描版/图片型 PDF |
| 422 | `GENERATION_FAILED` | AI 生成失败 | 内容违规、结构复杂 |
| 429 | `TOO_MANY_REQUESTS` | 触发速率限制 | 超过3次/小时 |
| 500 | `INTERNAL_ERROR` | 服务内部错误 | 代码异常 |
| 503 | `SERVICE_UNAVAILABLE` | 服务不可用 | 队列已满 |
| 504 | `UPSTREAM_TIMEOUT` | 上游超时 | LLM调用超时 |

### 错误响应格式

**速率限制（429）：**
```json
{
  "data": null,
  "error": {
    "code": "TOO_MANY_REQUESTS",
    "message": "超过使用次数，请稍后再试或注册解锁更多次数",
    "details": {
      "limit": 3,
      "window": "1h",
      "retryAfter": 3456
    }
  }
}
```
响应头：`Retry-After: 3456`（秒）

**参数验证（400）：**
```json
{
  "data": null,
  "error": {
    "code": "INVALID_ARGUMENT",
    "message": "输入文本过长",
    "details": {
      "field": "text",
      "maxLength": 2000,
      "actualLength": 3500
    }
  }
}
```

**AI生成失败（422）：**
```json
{
  "data": null,
  "error": {
    "code": "GENERATION_FAILED",
    "message": "内容过于复杂，请简化输入或分段处理",
    "details": {
      "reason": "complexity_exceeded"
    }
  }
}
```

**文件类型错误（415）：**
```json
{
  "data": null,
  "error": {
    "code": "UNSUPPORTED_MEDIA_TYPE",
    "message": "仅支持文本型 PDF，请勿上传扫描版或图片",
    "details": {
      "uploadedType": "application/pdf",
      "detectedType": "image_based_pdf"
    }
  }
}
```

十四、并发与队列策略

### 并发控制
- 单实例最大并发：
  - 文本生成：64 并发（轻量级）
  - PDF 生成：16 并发（CPU密集型）
- 实现方式：Semaphore（内存）+ Redis 分布式锁（多实例）

### 队列策略
- 队列类型：Redis List（持久化，重启不丢失）
- 队列长度上限：200
- 超出队列：立即返回 503 `SERVICE_UNAVAILABLE`，提示"服务繁忙，请稍后重试"
- 队列位置：响应头 `X-Queue-Position: 15`（前面还有15个请求）

### 重试与超时
- LLM 调用重试：指数退避（3 次：200ms、800ms、2s）
- 单次生成超时：
  - 文本：20s（超时返回 504）
  - PDF：30s（超时返回 504）
- 前端超时：35s（略大于后端，避免双重超时）

### 与速率限制的关系
- 速率限制（3次/小时）在**请求入口**检查，拒绝后不进队列
- 并发/队列控制在**执行层**，限制同时处理的请求数
- 两者独立工作，共同保障系统稳定性

十五、安全与合规

### 账户安全（MVP范围）
- 密码存储：bcrypt（cost=12）
- JWT：
  - 算法：HS256（MVP）/ RS256（生产环境）
  - Access Token：15分钟有效
  - Refresh Token：7天有效，存储在数据库可撤销
- 输入验证：
  - Email：RFC 5322 格式 + 长度≤254字符
  - 密码：8-64字符，必须包含数字+字母
  - XSS 过滤：前端使用 DOMPurify，后端对输出转义

### 账户安全（非MVP，后续迭代）
- 邮箱验证（发送验证链接）
- 密码重置（邮件服务：Resend/AWS SES）
- 多因素认证（MFA）

### 文件上传安全
- 大小限制：前端预检 + 后端强制 ≤10MB
- 类型校验：
  - MIME 类型：`application/pdf`
  - 文件头魔数：`%PDF-`（二进制验证）
  - 扩展名白名单：`.pdf`
- 存储策略：
  - 不落盘原始 PDF（直接流式解析）
  - 临时文件（如需要）放在 `/tmp`，生成后立即删除
  - 文件名随机 UUID，避免路径遍历

### CORS 与网络安全
- CORS：仅允许前端域名（生产：`https://yourdomain.com`）
- 预检缓存：10 分钟
- 真实 IP 获取：
  - 开发环境：直接使用 `request.client.host`
  - 生产环境：信任 Nginx/CloudFlare 的 `X-Forwarded-For` 首个IP
- HTTPS：强制使用（Vercel自动，后端用Let's Encrypt）

### 数据隐私与合规
- 不存储用户输入内容（文本/PDF）
- 日志脱敏：不记录原始输入，仅记录字符数、生成结果节点数
- 服务条款与隐私政策页面（MVP需包含）：
  - 明确说明不存储上传内容
  - 声明使用第三方 AI 服务（OpenAI）
  - Cookie 使用说明（仅 JWT token）

十六、观测与运维

- 指标：请求成功率、P95/P99、错误码分布、队列长度、上游失败率
- 日志：结构化 JSON 日志，关联 requestId；脱敏输入
- 跟踪：OpenTelemetry trace，贯穿前后端关键链路
- 告警：成功率 <95% 或 P95 超阈值触发告警
- 健康检查：`/health`（liveness）与 `/ready`（readiness）

