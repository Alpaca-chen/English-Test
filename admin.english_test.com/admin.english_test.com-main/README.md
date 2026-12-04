# 后台管理平台

基于 Vue 3 + Element Plus 开发的后台管理系统，包含登录、用户管理、词库管理和数据统计等功能。

## 功能特性

- 🔐 用户登录认证
- 📊 数据统计看板
- 👥 用户管理
- 📚 词库管理
- 📱 响应式设计
- 🎨 现代化 UI 界面

## 技术栈

- Vue 3 - 渐进式 JavaScript 框架
- Element Plus - Vue 3 组件库
- Vue Router - 路由管理
- ECharts - 数据可视化
- Vite - 构建工具

## 快速开始

### 安装依赖

```bash
npm install
```

### 启动开发服务器

```bash
npm run dev
```

### 构建生产版本

```bash
npm run build
```

## 项目结构

```
src/
├── components/          # 公共组件
│   └── Layout.vue      # 布局组件
├── views/              # 页面组件
│   ├── Login.vue       # 登录页
│   ├── Dashboard.vue   # 首页
│   ├── UserManagement.vue    # 用户管理
│   └── WordManagement.vue    # 词库管理
├── router/             # 路由配置
│   └── index.js
├── App.vue            # 根组件
└── main.js            # 入口文件
```

## 页面说明

### 登录页面
- 用户名密码登录
- 验证码验证
- 响应式设计

### 首页
- 数据统计卡片
- 用户活跃度图表
- 词库使用热度排名

### 用户管理
- 用户列表展示
- 搜索和筛选
- 用户删除操作

### 词库管理
- 词库列表管理
- 词汇编辑功能
- 分类筛选

## 开发说明

项目使用 Vue 3 Composition API 开发，采用 Element Plus 组件库构建 UI 界面。所有页面都支持响应式设计，适配不同屏幕尺寸。

数据目前使用模拟数据，实际项目中需要对接后端 API 接口。