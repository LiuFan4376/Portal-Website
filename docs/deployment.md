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
- `DOCKER_PLATFORM`，默认 `linux/amd64`。如果目标服务器是 ARM，改为 `linux/arm64`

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
docker compose up --build -d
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

## 构建 Docker 镜像

在 Linux 服务器上安装 Docker 和 Docker Compose 插件后，进入项目目录执行：

```bash
cd deploy
./build-images.sh
```

会构建：

- `ai-portal-backend:latest`
- `ai-portal-frontend:latest`

MySQL 使用官方镜像 `mysql:8.4`。

默认会按 `deploy/.env` 中的 `DOCKER_PLATFORM=linux/amd64` 构建，适合常见 x86_64 Linux 服务器。ARM 服务器可改为 `linux/arm64` 后再构建。

## 一键启动

先编辑 `deploy/.env` 中的密码和密钥，然后执行：

```bash
cd deploy
./start.sh
```

脚本会启动 MySQL、后端、前端，执行数据库迁移，并创建初始管理员。

## 导出和导入镜像

如果目标 Linux 服务器不能联网，可以在一台能联网且安装 Docker 的机器上执行：

```bash
cd deploy
./save-images.sh
```

得到：

```text
release/ai-portal-docker-images.tar
```

把 tar 文件和项目目录传到目标服务器后执行：

```bash
cd deploy
./load-images.sh ../release/ai-portal-docker-images.tar
./start.sh
```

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
