这份文档旨在确保当你（或你的合作者）在任何一台新电脑上拉取代码后，能在 5分钟内 跑通整个项目。

你可以将以下内容保存为 QUICK_START.md 放在项目根目录。

🚀 项目快速启动指南 (Quick Start Guide)
本文档用于在新环境下快速配置 医院智能助手 (Backend) 与 Base-Admin (Frontend) 的开发环境。

1. 前置准备 (Prerequisites)
在开始之前，请确保你的电脑已安装以下基础软件：

Git: 用于拉取代码。

Python (3.10+): 后端运行环境。

Node.js (18+): 前端 Vue 运行环境。

MySQL / PostgreSQL: 数据库服务（确保服务已启动）。

2. 获取代码
Bash

git clone https://github.com/你的用户名/项目名称.git
cd 项目名称
3. 后端配置 (Backend Setup)
3.1 创建并激活虚拟环境
为了防止依赖冲突，严禁直接安装在全局 Python 环境中。

Windows:

Bash

python -m venv venv
.\venv\Scripts\activate
Mac / Linux:

Bash

python3 -m venv venv
source venv/bin/activate
3.2 安装依赖
Bash

# 升级 pip 以避免安装报错
pip install --upgrade pip

# 安装项目依赖
pip install -r requirements.txt
3.3 配置环境变量 (关键!)
项目依赖敏感配置（如数据库密码、OpenAI Key）。这些通常不在 git 中。 请检查根目录是否有 .env.example，如果没有，请手动创建 .env 文件。

新建 .env 文件并填入：

Ini, TOML

# Database Config
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=你的数据库密码
DB_NAME=his_database

# Security
SECRET_KEY=你的开发用密钥
ALGORITHM=HS256

# AI / LLM
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
3.4 启动后端服务
Bash

uvicorn app.main:app --reload
成功标志：终端显示 Uvicorn running on http://127.0.0.1:8000

API 文档：访问 http://127.0.0.1:8000/docs

4. 前端配置 (Frontend Setup)
打开一个新的终端窗口（保持后端终端运行）。

4.1 进入前端目录
Bash

cd frontend
4.2 安装依赖
建议使用 npm 或 pnpm。

Bash

npm install
4.3 启动前端开发服务器
Bash

npm run dev
成功标志：终端显示 Local: http://localhost:5173/ (端口可能不同)

5. 常见问题排查 (Troubleshooting)
Q: pip install 报错？

A: 检查 Python 版本是否过低，尝试更新 pip。如果是 Windows，遇到权限问题请用管理员身份打开终端。

Q: 数据库连接失败？

A: 1. 确保 MySQL/PG 服务已启动。 2. 确保 .env 中的密码正确。 3. 确保数据库 his_database 已经创建。

Q: 前端样式混乱？

A: 检查 Tailwind 是否正确生成，尝试删除 node_modules 并重新 npm install。

6. 开发习惯 (Workflow)
修改了后端依赖？ -> 运行 pip freeze > requirements.txt 并提交。

拉取了最新代码？ -> 即使代码跑得通，也建议运行一次 pip install -r requirements.txt 和 npm install。

💡 这里的关键点 (给你的提示)
为了让这份文档真正有效，你需要做一件事：创建一个 .env.example 文件。 这个文件包含所有变量名，但不包含真实值，并将其提交到 Git。

.env.example 内容示例：

Ini, TOML

DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=his_test
OPENAI_API_KEY=
这样你在新电脑上只需复制一份 .env.example 改名为 .env 并填空即可，不用凭空回忆需要哪些变量。