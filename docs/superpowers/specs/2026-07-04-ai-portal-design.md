# AI 应用门户 MVP 设计

## 背景

公司内部已经自建了多个 AI 相关 Web 应用。当前需要建设一个统一门户，对这些应用进行集中展示和维护，让员工能快速找到合适的 AI 工具，也让管理员能持续运营应用清单、分类、标签、推荐位和门户品牌外观。

第一版定位为运营型轻量门户，不做权限治理平台。前台面向内网用户开放访问；后台由管理员账号登录后维护数据。

## 目标

- 为 30-100 个内部 AI 应用提供统一入口。
- 支持分类浏览、关键词搜索、本地收藏、应用详情抽屉和应用跳转。
- 支持管理员维护应用、分类、标签、推荐位、排序和门户外观。
- 支持管理员自定义统一的门户 Logo、名称和背景。
- 使用 Vue、FastAPI、MySQL 构建标准前后端分离服务。

## 非目标

- 不做前台用户登录。
- 不做个人账号体系、角色权限、应用可见范围控制。
- 不做审批流、状态监控、访问统计、治理看板。
- 不做智能语义搜索或大模型推荐。
- 不保证移动端访问体验，第一版只验收桌面端内网使用。

## 用户与权限

### 前台访问用户

- 访问内网门户无需登录。
- 可以浏览、搜索、筛选、收藏和打开应用。
- 收藏数据保存在浏览器 `localStorage`，不进入后端。

### 管理员

- 通过后台登录页使用内置管理员账号密码登录。
- 可以维护应用、分类、标签、推荐配置和门户外观配置。
- 后台接口全部要求管理员认证。

## 产品范围

### 前台门户

前台首页采用分类工作台结构：

- 顶部展示门户 Logo、门户名称和关键词搜索框。
- 页面背景读取后台配置，可使用背景图、纯色或渐变。
- 左侧常驻分类导航，包含全部、推荐、收藏和后台维护的分类。
- 主区域展示应用卡片网格。
- 点击应用卡片打开右侧详情抽屉。
- 从详情抽屉中打开应用入口链接。

应用卡片以用途判断为核心，展示：

- 应用名称。
- 简短介绍。
- 分类。
- 标签。
- 适用场景摘要。
- 收藏按钮。

应用详情抽屉展示：

- 应用名称、简介和入口 URL。
- 分类、标签、适用场景。
- 使用说明。
- 打开应用按钮。

### 后台管理

后台包含以下页面：

- 登录页。
- 应用管理。
- 分类管理。
- 标签管理。
- 推荐配置。
- 门户设置。

应用管理支持：

- 新增、编辑、查看、上下线应用。
- 配置应用名称、简介、入口 URL、图标、分类、标签、适用场景、使用说明。
- 配置是否推荐、排序权重和上架状态。

分类和标签管理支持：

- 新增、编辑、启用、停用。
- 排序。
- 标签颜色或展示样式配置。

推荐配置支持：

- 选择推荐应用。
- 调整推荐应用顺序。
- 前台按后端返回顺序展示推荐内容。

门户设置支持：

- 配置门户名称。
- 上传或替换门户 Logo。
- 配置首页背景类型。
- 上传背景图或配置背景颜色。
- 预览当前门户外观。

## 技术架构

整体采用前后端分离：

- 前端：Vue 应用，包含前台门户和后台管理两个路由区。
- 后端：FastAPI 提供 REST API。
- 数据库：MySQL 存储业务数据。
- 部署：前端构建为静态资源，后端作为 API 服务运行。可由 Nginx 将 `/` 转发到前端静态资源，将 `/api` 转发到 FastAPI。

建议目录结构：

```text
frontend/
backend/
docs/
deploy/
```

前端模块：

- `portal`：前台首页、分类、搜索、卡片网格、详情抽屉。
- `admin`：后台布局、登录、应用管理、分类管理、标签管理、推荐配置、门户设置。
- `api`：请求封装和接口类型。
- `stores`：全局状态、后台登录态、门户配置、本地收藏。

后端模块：

- `auth`：管理员登录、密码哈希、JWT、认证依赖。
- `catalog`：公开应用列表、详情、分类、标签、搜索。
- `admin`：后台 CRUD、推荐和排序配置。
- `settings`：门户外观配置。
- `uploads`：Logo 和背景图上传。
- `database`：MySQL 连接、模型、迁移。

## 数据模型

### `admin_users`

存储后台管理员：

- `id`
- `username`
- `password_hash`
- `is_active`
- `last_login_at`
- `created_at`
- `updated_at`

### `applications`

存储 AI 应用：

- `id`
- `name`
- `description`
- `entry_url`
- `icon_url`
- `category_id`
- `scenario`
- `usage_guide`
- `status`
- `sort_order`
- `is_featured`
- `featured_order`
- `created_at`
- `updated_at`

`status` 至少包含 draft、published、offline。前台公开接口只返回 published 应用。

### `categories`

存储分类：

- `id`
- `name`
- `code`
- `sort_order`
- `is_active`
- `created_at`
- `updated_at`

### `tags`

存储标签：

- `id`
- `name`
- `code`
- `color`
- `is_active`
- `created_at`
- `updated_at`

### `application_tags`

存储应用和标签的多对多关系：

- `application_id`
- `tag_id`

### `portal_settings`

存储全局门户外观：

- `id`
- `portal_name`
- `logo_url`
- `background_type`
- `background_image_url`
- `background_color`
- `updated_at`

`background_type` 可包含 color、gradient、image。MVP 可先实现 color 和 image，渐变作为同字段扩展。

## API 设计

### 公开接口

- `GET /api/public/settings`：获取门户名称、Logo 和背景配置。
- `GET /api/public/categories`：获取启用分类。
- `GET /api/public/tags`：获取启用标签。
- `GET /api/public/applications`：获取已上架应用列表，支持关键词和分类过滤。
- `GET /api/public/applications/{id}`：获取已上架应用详情。

应用列表参数：

- `keyword`：匹配名称、简介、标签、适用场景。
- `category_id`：按分类过滤。
- `featured`：只返回推荐应用。

### 后台认证接口

- `POST /api/admin/auth/login`：管理员登录。
- `GET /api/admin/auth/me`：获取当前管理员。
- `POST /api/admin/auth/logout`：退出登录或前端清理登录态。

### 后台管理接口

- `GET /api/admin/applications`
- `POST /api/admin/applications`
- `GET /api/admin/applications/{id}`
- `PUT /api/admin/applications/{id}`
- `DELETE /api/admin/applications/{id}`
- `PATCH /api/admin/applications/{id}/status`
- `PATCH /api/admin/applications/{id}/sort`
- `PATCH /api/admin/applications/{id}/featured`

- `GET /api/admin/categories`
- `POST /api/admin/categories`
- `PUT /api/admin/categories/{id}`
- `DELETE /api/admin/categories/{id}`

- `GET /api/admin/tags`
- `POST /api/admin/tags`
- `PUT /api/admin/tags/{id}`
- `DELETE /api/admin/tags/{id}`

- `GET /api/admin/settings`
- `PUT /api/admin/settings`
- `POST /api/admin/uploads/branding`

## 搜索

第一版做基础关键词搜索：

- 后端基于 MySQL 查询过滤。
- 匹配字段包括应用名称、简介、适用场景、分类名称和标签名称。
- 前端负责传入 `keyword` 和 `category_id`，展示后端返回结果。
- 搜索无结果时显示空状态。

语义搜索和智能推荐不进入 MVP，但 API 参数和前端结构不应阻碍后续扩展。

## 文件上传

Logo 和背景图由后台上传：

- 上传文件保存到后端本地静态目录，例如 `/uploads/branding/`。
- 数据库保存可访问 URL。
- 后端限制文件大小、MIME 类型和扩展名。
- 后端生成文件名，避免使用用户上传的原始文件名。
- 后续可替换为对象存储，前端和业务 API 不需要变更。

## 安全

- 管理员密码只保存哈希，不保存明文。
- 后台接口全部通过认证依赖保护。
- 登录失败提示保持模糊，不暴露账号是否存在。
- JWT 设置过期时间。
- 上传接口校验文件类型、大小和扩展名。
- 后台表单字段前后端双重校验。
- 应用入口链接在新窗口打开。
- 前台公开接口不返回未上架应用。

## 错误处理

- 公开接口失败时，前台显示加载失败和重试入口。
- 搜索无结果显示空状态。
- 后台表单提交失败时保留用户输入。
- 上传失败区分文件过大、格式不支持和服务端异常。
- 后端统一返回结构化错误，前端据此展示提示。

## 测试策略

后端测试覆盖：

- 管理员登录、登录失败、认证保护。
- 公开应用列表只返回已上架应用。
- 应用 CRUD、上下线、推荐和排序。
- 分类、标签 CRUD。
- 门户设置读取与更新。
- Logo 和背景图上传校验。

前端测试覆盖：

- 分类切换和关键词搜索。
- 本地收藏读写。
- 应用详情抽屉打开和关闭。
- 后台登录态拦截。
- 后台应用表单校验。
- 门户设置预览。

端到端验收路径：

1. 管理员登录后台。
2. 配置门户名称、Logo 和背景。
3. 新增分类和标签。
4. 新增并上架应用。
5. 配置推荐和排序。
6. 前台查看门户外观。
7. 前台搜索应用。
8. 收藏应用。
9. 打开应用详情抽屉。
10. 从抽屉跳转到应用。

验收只覆盖桌面端主流浏览器，不以移动端适配作为第一版阻塞项。

## 后续扩展

后续可以逐步增加：

- 公司统一登录。
- 前台个人账号和服务端收藏。
- 应用权限和可见范围。
- 访问统计和热门应用。
- 应用健康状态监控。
- 使用反馈和问题上报。
- 智能语义搜索。
- 审批流和治理报表。
