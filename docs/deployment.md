# AI 门户部署说明

## 环境变量

复制 `deploy/.env.example` 为 `deploy/.env`，至少修改：

- `MYSQL_PASSWORD`
- `MYSQL_ROOT_PASSWORD`
- `DATABASE_URL`
- `JWT_SECRET_KEY`
- `ADMIN_INITIAL_USERNAME`
- `ADMIN_INITIAL_PASSWORD`
- `UPLOAD_DIR`

## 本地后端初始化

```bash
cd backend
.venv/bin/alembic upgrade head
ADMIN_INITIAL_PASSWORD=change-admin-password .venv/bin/python -m app.scripts.create_admin
```

## 本地运行

后端：

```bash
cd backend
.venv/bin/uvicorn app.main:app --reload --port 8000
```

前端：

```bash
cd frontend
npm run dev
```

## Docker Compose

```bash
cd deploy
cp .env.example .env
docker compose up --build
```

首次启动后执行迁移和管理员初始化：

```bash
docker compose exec backend alembic upgrade head
docker compose exec backend python -m app.scripts.create_admin
```

访问：

- 前台门户：`http://localhost:8080/`
- 后台管理：`http://localhost:8080/admin/login`
- API 健康检查：`http://localhost:8080/api/health`

## Nginx 路由

- `/` 服务 Vue 静态资源。
- `/api/` 反向代理到 FastAPI。
- `/uploads/` 反向代理到 FastAPI 上传目录。
- 其他前端路由回退到 `index.html`。

## 桌面端验收清单

- 管理员可以登录。
- 门户 Logo、名称和背景配置能显示在前台。
- 已上架应用显示在前台。
- 草稿或下线应用不会显示在前台。
- 搜索可以按名称、简介、标签或场景找到应用。
- 收藏刷新后仍保留。
- 详情抽屉能打开，并包含应用入口 URL。

## E2E 冒烟测试

Playwright 配置使用本机 Microsoft Edge：

```bash
cd frontend
npm run test:e2e
```

运行前需要确保后端、前端和数据库已启动，并已完成迁移与管理员初始化。
