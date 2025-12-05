医院智能数据助手与后台管理系统 (Project Summary)

1. 项目概况 (Project Overview)
   本项目是一个集成了 AI 自然语言交互 与 现代化后台管理 的综合性医疗信息系统解决方案。 项目旨在解决两大核心问题：

数据查询门槛高：通过 AI 将自然语言转换为 SQL，使非技术人员（如医生、管理层）能直接与数据库交互。

开发效率：构建一套基于 FastAPI + Vue 的 Base-Admin 可复用单人开发框架，用于快速迭代。

2. 技术栈 (Tech Stack)
   后端 (Backend)
   核心框架: Python (FastAPI) - 高性能异步框架

AI/LLM: Langchain - 用于构建 Text-to-SQL 逻辑链及意图识别

数据处理: Pandas / SQL - 处理医院信息系统 (HIS) 复杂数据

依赖管理: requirements.txt (标准 Python 依赖清单)

前端 (Frontend)
管理后台: Vue 3 + Tailwind CSS - 构建 Base-Admin 现代化仪表盘

移动端: H5 - 用于患者端的 AI 导诊与科室推荐

数据库 & 基础设施
数据库: MySQL / PostgreSQL (适配医院现有 HIS 结构)

部署: Docker / Nginx

3. 核心功能模块 (Key Features)
   3.1 🧠 AI 智能数据分析 (AI SQL Agent)
   自然语言转 SQL (Text-to-SQL): 用户输入“查询上个月心内科的门诊量”，系统自动生成并执行 SQL。

安全校验: 在执行 SQL 前进行只读权限检查，防止数据篡改。

智能导诊 (H5): 基于患者描述的症状，AI 推荐挂号科室及相关专家。

3.2 🛠️ Base-Admin 开发框架
模块化设计: 包含用户鉴权、角色管理、日志记录等通用后端模板。

快速开发: 旨在为“一人公司”模式提供开箱即用的全栈基础。

4. 环境搭建与安装 (Setup & Installation)
   ⚠️ 注意：拉取代码或修改依赖后，必须重新执行依赖安装。

4.1 后端环境
Bash

# 1. 创建并激活虚拟环境

python -m venv venv

# Windows: venv\Scripts\activate

# Mac/Linux: source venv/bin/activate

# 2. 安装依赖 (关键步骤)

# 即使 requirements.txt 文件已存在，也需执行此命令以同步环境

pip install -r requirements.txt

# 3. 启动服务

uvicorn main:app --reload
4.2 前端环境
Bash

cd frontend
npm install
npm run dev 5. 项目目录结构 (Project Structure)
Plaintext

Project-Root/
├── app/
│ ├── api/ # FastAPI 路由接口
│ ├── core/ # 核心配置 (Config, Security)
│ ├── chains/ # Langchain 逻辑 (Text-to-SQL, 导诊)
│ └── services/ # 业务逻辑层
├── frontend/ # Vue 3 + Tailwind 项目
├── data/ # 临时的 SQL 脚本或数据样例
├── requirements.txt # 后端依赖清单
├── Dockerfile # 容器化构建文件
└── README.md # 项目说明文档 6. 待办事项与路线图 (Roadmap)
[x] 完成 Base-Admin 基础框架搭建

[x] 实现基本的 Text-to-SQL 转换逻辑

[x] Tailwind CSS UI 界面优化

[ ] 正在进行: 完善 HIS 复杂查询场景的 AI 准确率优化

[ ] 计划中: 集成 Web3 智能合约相关功能（探索中）

[ ] 计划中: 完善 H5 移动端的语音输入交互

7. 维护与贡献 (Maintenance)
   作者: [Your Name/One-Person Company]

日常维护: 每次更新依赖库后，请务必运行 pip freeze > requirements.txt 更新清单。
