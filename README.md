# 珠宝通 · 珠宝零售连锁门店主动式管理系统

全栈Web应用，为珠宝零售连锁企业提供主动式门店管理解决方案。

## 技术栈

| 层 | 技术 |
|---|------|
| 前端 | Vue 3 + Vite + TypeScript + Pinia + Chart.js |
| 后端 | Python FastAPI + SQLAlchemy + JWT |
| 数据库 | SQLite (开发) / PostgreSQL (生产) |
| AI | DeepSeek API (可选，不配置则使用规则引擎) |

## 快速启动

### 方式一：本地开发

**1. 启动后端**

```bash
cd backend
pip install -r requirements.txt
python seed_data.py        # 初始化数据库
uvicorn main:app --reload  # 启动API服务 → http://localhost:8000
```

**2. 启动前端**

```bash
cd frontend
npm install
npm run dev                # 启动前端 → http://localhost:5173
```

**3. 登录**

| 角色 | 用户名 | 密码 |
|------|--------|------|
| 管理员 | dai | 123456 |
| 店长 | manager1 | 123456 |

### 方式二：Docker部署

```bash
docker-compose up -d
# 前端 → http://localhost:3000
# 后端API → http://localhost:8000/docs
```

## 项目结构

```
├── demo/index.html         # 原始静态Demo（保留）
├── backend/                # FastAPI 后端
│   ├── main.py             # 应用入口
│   ├── models/             # 数据模型
│   ├── routers/            # API路由（8个模块）
│   ├── services/           # 业务逻辑 + AI服务
│   └── seed_data.py        # 种子数据
├── frontend/               # Vue 3 前端
│   └── src/
│       ├── views/          # 7个页面视图
│       ├── components/     # 通用组件 + 图表
│       ├── api/            # API请求层
│       └── stores/         # Pinia状态管理
└── docker-compose.yml      # 一键部署
```

## API文档

启动后端后访问 http://localhost:8000/docs 查看完整Swagger文档。

## AI功能

配置DeepSeek API Key后可启用真实AI分析：

```bash
# .env 文件
DEEPSEEK_API_KEY=your-api-key
```

未配置时系统使用内置规则引擎作为备选。
