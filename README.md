# 项目管理系统二次开发底座（纯 RBAC）

这是一个用于二次开发的 **最小化后台底座**，只保留：

- **用户（User）**
- **角色（Role）**
- **菜单/按钮权限（Menu + Button Permission）**

后端：FastAPI + Tortoise ORM + Aerich  
前端：Vue3 + Vite + Element Plus  

> 目标：你能在任何电脑上“拉代码 → 配 MySQL → 改 .env → 一键启动”，然后在此基础上继续开发业务模块（文件夹/项目/节点/附件/提醒等）。

---

## 目录结构

```text
project-manage/
├── backend/                 # 后端（FastAPI）
│   ├── app/
│   ├── requirements.txt
│   ├── init_db.py           # 初始化 admin 用户 + 基础菜单/权限
│   └── env.example          # 后端环境变量示例（复制为 .env）
├── frontend/                # 前端（Vue3）
└── docker-compose.yml       # 可选：用 Docker 启动 MySQL
```

---

## 0. 你需要先安装什么（小白版）

请先在电脑上安装这些软件：

- **Git**：用于拉取代码
- **Python 3.10+（建议 3.11/3.12）**
- **Node.js 18+（建议 20 LTS）**
- **MySQL 8.0**（二选一：本机安装 或 Docker 启动）

> 如果你不想本机安装 MySQL，推荐装 Docker Desktop，直接用本项目自带的 `docker-compose.yml` 启动数据库。

---

## 1. 获取代码

```bash
git clone <你的仓库地址>
cd project-manage
```

---

## 2. 安装并启动 MySQL（两种方式二选一）

### 方式 A：Docker 启动 MySQL（推荐）

1. （可选）把 MySQL 数据落到 Windows 盘符/网络盘  
编辑根目录 `docker-compose.yml`，把 volume 改成 bind mount：

- Windows 盘符示例：

```yaml
- "D:/data/base-admin-mysql:/var/lib/mysql"
```

- 网络盘示例（先把 SMB 映射为 Z: 盘符）：

```yaml
- "Z:/base-admin-mysql:/var/lib/mysql"
```

1. 启动 MySQL：

```bash
docker compose up -d mysql
```

默认会创建：

- 数据库：`base_admin`
- 用户/密码：`base_admin / base_admin`
- 端口：`3306`

### 方式 B：本机安装 MySQL（不使用 Docker）

请先确保 MySQL 正常启动，然后用任意客户端（Workbench/命令行）执行：

```sql
CREATE DATABASE base_admin DEFAULT CHARACTER SET utf8mb4;
CREATE USER 'base_admin'@'%' IDENTIFIED BY 'base_admin';
GRANT ALL PRIVILEGES ON base_admin.* TO 'base_admin'@'%';
FLUSH PRIVILEGES;
```

---

## 3. 启动后端（FastAPI）

### 3.1 创建虚拟环境并安装依赖

进入后端目录：

```bash
cd backend
```

创建虚拟环境：

```bash
python3 -m venv venv
```

激活虚拟环境：

- macOS / Linux：

```bash
source venv/bin/activate
```

- Windows PowerShell：

```powershell
.\venv\Scripts\Activate.ps1
```

安装依赖：

```bash
pip install -r requirements.txt
```

### 3.2 配置后端 .env

复制示例配置：

- macOS/Linux：

```bash
cp env.example .env
```

- Windows（PowerShell）：

```powershell
Copy-Item env.example .env
```

打开 `backend/.env`，重点修改这两项：

- **DB_URL**（MySQL 连接串）
- **SECRET_KEY**（JWT 密钥，建议改成长随机字符串）

例如（Docker 默认配置）：

```dotenv
DB_URL=mysql://base_admin:base_admin@127.0.0.1:3306/base_admin
SECRET_KEY=change_me_to_a_long_random_string
```

### 3.3 初始化数据库表结构（首次必做）

在 `backend/` 目录执行：

```bash
aerich init-db
```

### 3.4 初始化默认账号与菜单权限（首次必做）

```bash
python init_db.py
```

默认管理员账号：

- 用户名：`admin`
- 密码：`123456`

### 3.5 启动后端服务

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

打开接口文档：

- `http://127.0.0.1:8000/docs`

---

## 4. 启动前端（Vue3）

新开一个终端，进入前端目录：

```bash
cd frontend
npm install
npm run dev
```

前端默认地址（以终端输出为准）：

- `http://127.0.0.1:5173/`（若端口占用会自动变成 5174/5175…）

> 开发环境已在 `frontend/vite.config.js` 配置了 `/api` 代理到 `http://127.0.0.1:8000`，避免 CORS。

---

## 5. 常见问题（排障）

### 5.1 aerich init-db 连接 MySQL 失败

重点检查：

- MySQL 是否启动
- `backend/.env` 里的 `DB_URL` 是否正确
- 用户权限是否授权到 `base_admin.*`
- 端口是否是 3306

### 5.2 前端登录失败 / CORS 报错

开发环境请确保：

- 前端通过 `npm run dev` 启动（Vite 代理 `/api`）
- 后端在 `127.0.0.1:8000` 运行

如果你手动配置了 `VITE_API_URL` 指向 `http://127.0.0.1:8000`，可能会绕过代理导致 CORS。建议开发环境不要配置它。

### 5.3 端口被占用

- 前端：5173 被占用会自动切换到 5174/5175…
- 后端：8000 被占用可换端口：

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

---

## 6. 下一步二次开发建议（你要做的项目管理系统）

推荐在此底座上新增模块：

- Folder（文件夹 ≤5级）
- Project（项目）
- Node（节点：计划 + 维护）
- Attachment（附件：图片/PDF，落盘到用户指定路径）
- Notification（站内提醒：后端定时任务生成）
- Settings（系统配置：存储路径、上传大小限制、提醒默认值等）
