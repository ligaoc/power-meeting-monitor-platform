# Implementation Plan

**目标目录**: `D:\学习\mock` - 独立的演示项目，不修改原项目

- [x] 1. 初始化独立演示项目




  - [ ] 1.1 复制前端项目到目标目录
    - 复制 `frontend/` 目录结构到 `D:\学习\mock\`


    - 包含 src、public、配置文件等（排除 node_modules）
    - _Requirements: 4.3, 4.4_
  - [x] 1.2 创建 Mock 入口和路由匹配器


    - 创建 `src/mock/index.ts` 作为 Mock 模块入口
    - 创建 `src/mock/handlers.ts` 实现路由匹配逻辑




    - 支持 GET/POST/PUT/DELETE 方法和 URL 参数匹配
    - _Requirements: 2.3_
  - [x] 1.3 修改 API 层启用 Mock 模式




    - 修改 `src/api/index.ts`，默认启用 Mock 模式
    - 直接调用 mockRequest 返回本地数据




    - _Requirements: 2.1, 2.2, 2.4_

- [x] 2. 实现认证相关 Mock




  - [ ] 2.1 创建认证 Mock 数据和处理器
    - 创建 `src/mock/data/auth.ts`
    - 实现 login、logout、getCurrentUser 的 Mock 响应




    - 支持任意邮箱密码登录（演示模式）
    - _Requirements: 1.2_




- [-] 3. 实现统计仪表盘 Mock

  - [ ] 3.1 创建统计数据 Mock
    - 创建 `src/mock/data/statistics.ts`

    - 提供仪表盘所需的统计数据（员工数、会议室数、今日会议、待处理违规）


    - _Requirements: 3.1_






- [ ] 4. 实现会议室管理 Mock
  - [x] 4.1 创建会议室 Mock 数据和 CRUD 处理器


    - 创建 `src/mock/data/meetingRooms.ts`



    - 提供至少 5 条会议室记录
    - 实现 list、get、create、update、delete 的 Mock 响应
    - _Requirements: 3.2, 1.4_

- [ ] 5. 实现员工管理 Mock
  - [ ] 5.1 创建员工 Mock 数据和 CRUD 处理器
    - 创建 `src/mock/data/employees.ts`
    - 提供至少 10 条员工记录
    - 实现 list、get、create、update、delete 的 Mock 响应
    - _Requirements: 3.3, 1.4_

- [ ] 6. 实现违规记录 Mock
  - [ ] 6.1 创建违规记录 Mock 数据和处理器
    - 创建 `src/mock/data/violations.ts`
    - 提供多种类型的违规数据（玩手机、睡觉、其他）
    - 实现 list、process 的 Mock 响应
    - _Requirements: 3.4, 1.4_

- [ ] 7. 实现摄像头管理 Mock
  - [ ] 7.1 创建摄像头 Mock 数据和 CRUD 处理器
    - 创建 `src/mock/data/cameras.ts`
    - 提供多个摄像头记录（在线/离线状态）
    - 实现 list、create、update、delete、test 的 Mock 响应
    - _Requirements: 3.5, 1.4_

- [ ] 8. 实现预定管理 Mock
  - [ ] 8.1 创建预定 Mock 数据和 CRUD 处理器
    - 创建 `src/mock/data/reservations.ts`
    - 提供多条预定记录
    - 实现 list、create、update、cancel 的 Mock 响应
    - _Requirements: 1.4_

- [ ] 9. 配置构建和脚本
  - [ ] 9.1 配置 Vite 支持静态部署
    - 修改 `vite.config.ts`，设置 `base: './'` 支持相对路径
    - 确保构建产物可直接打开
    - _Requirements: 4.2, 4.3_
  - [ ] 9.2 更新 package.json 脚本
    - 添加 `build:demo` 脚本用于构建演示版本
    - _Requirements: 4.1, 4.4_

- [ ] 10. Checkpoint - 验证 Mock 功能
  - 运行 `npm install` 安装依赖
  - 运行 `npm run dev` 验证开发模式
  - 运行 `npm run build` 构建静态文件
  - 验证 `dist/` 目录可直接打开使用
  - 如有问题请询问用户。
