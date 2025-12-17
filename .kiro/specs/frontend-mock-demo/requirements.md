# Requirements Document

## Introduction

本功能为电力公司会议监控一体化平台创建一个**纯静态的前端演示版本**。构建产物是一组静态 HTML/JS/CSS 文件，可以直接复制给他人，用任意方式打开（双击 index.html 或放到任意静态服务器），无需任何后端服务即可完整演示系统功能。

**核心目标**：生成可独立分发的静态文件包，接收方无需安装任何环境，直接打开即可演示。

## Glossary

- **Mock Service**: 模拟后端 API 响应的本地服务层，拦截 HTTP 请求并返回预设数据
- **Demo Mode**: 演示模式，通过环境变量控制是否启用 Mock 数据
- **MSW (Mock Service Worker)**: 一个用于浏览器和 Node.js 的 API 模拟库，可在网络层拦截请求
- **Static Mock**: 静态 Mock 方案，直接在 API 层返回预设数据，无需额外依赖

## Requirements

### Requirement 1

**User Story:** As a 产品演示人员, I want 前端能够独立运行并展示完整功能, so that 我可以在没有后端服务的情况下向客户展示系统。

#### Acceptance Criteria

1. WHEN 用户以演示模式启动前端应用 THEN the system SHALL 加载所有页面并显示 Mock 数据
2. WHEN 用户执行登录操作 THEN the system SHALL 使用 Mock 认证并成功跳转到首页
3. WHEN 用户访问任意功能页面 THEN the system SHALL 显示预设的演示数据
4. WHEN 用户执行 CRUD 操作 THEN the system SHALL 模拟成功响应并更新本地状态

### Requirement 2

**User Story:** As a 开发人员, I want Mock 方案对现有代码侵入性最小, so that 我可以轻松切换真实 API 和 Mock 模式。

#### Acceptance Criteria

1. WHEN 开发人员设置环境变量 VITE_MOCK_ENABLED=true THEN the system SHALL 启用 Mock 模式
2. WHEN 开发人员设置环境变量 VITE_MOCK_ENABLED=false 或不设置 THEN the system SHALL 使用真实 API
3. WHEN Mock 模式启用时 THEN the system SHALL 在 API 层自动拦截请求并返回 Mock 数据
4. WHEN 切换 Mock 模式 THEN the system SHALL 无需修改业务组件代码

### Requirement 3

**User Story:** As a 演示人员, I want Mock 数据真实且丰富, so that 演示效果接近真实系统。

#### Acceptance Criteria

1. WHEN 显示仪表盘页面 THEN the system SHALL 展示员工数、会议室数、今日会议数、待处理违规数等统计数据
2. WHEN 显示会议室列表 THEN the system SHALL 展示至少 5 条会议室记录，包含名称、编码、位置、容量等信息
3. WHEN 显示员工列表 THEN the system SHALL 展示至少 10 条员工记录，包含姓名、工号、部门等信息
4. WHEN 显示违规记录 THEN the system SHALL 展示多种类型的违规数据，包含时间、类型、状态等信息
5. WHEN 显示摄像头列表 THEN the system SHALL 展示多个摄像头记录，包含名称、位置、状态等信息

### Requirement 4

**User Story:** As a 演示人员, I want 能够打包出一个可直接分发的静态文件包, so that 我可以把文件复制给任何人直接演示。

#### Acceptance Criteria

1. WHEN 执行 Mock 模式构建命令 THEN the system SHALL 生成包含 Mock 数据的纯静态文件（HTML/JS/CSS）
2. WHEN 用户双击 index.html 或使用任意静态服务器打开 THEN the system SHALL 正常运行所有功能
3. WHEN 将构建产物复制到其他电脑 THEN the system SHALL 无需安装任何环境即可运行
4. WHEN 构建完成 THEN the system SHALL 生成一个可直接压缩分发的 dist 目录

### Requirement 5

**User Story:** As a 开发人员, I want Mock 方案简单轻量, so that 不增加项目复杂度和构建体积。

#### Acceptance Criteria

1. WHEN 实现 Mock 功能 THEN the system SHALL 使用纯 TypeScript 实现，不引入额外的 Mock 框架
2. WHEN 构建生产版本 THEN the system SHALL 仅在 Mock 模式下包含 Mock 数据
3. WHEN Mock 模式禁用时 THEN the system SHALL 不加载任何 Mock 相关代码（通过 tree-shaking）
