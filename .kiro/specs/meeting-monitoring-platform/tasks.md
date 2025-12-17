# Implementation Plan

## Phase 0: 环境初始化与启动脚本

- [x] 0. 创建环境初始化和启动脚本
  - [x] 0.1 创建Conda环境初始化脚本 (setup.bat / setup.sh)
    - 检查conda是否安装，提供安装指引
    - 幂等创建conda环境 `meeting-monitor` (Python 3.11)
    - 创建项目目录结构 (backend/, frontend/, logs/, scripts/)
    - 创建 `backend/requirements.txt` 包含所有Python依赖
    - 安装Python依赖 (fastapi, uvicorn, supabase, ultralytics, opencv-python, hypothesis等)
    - 下载YOLOv8模型到 `backend/yolo/models/`
    - 检查Node.js环境，提供安装指引
    - 创建 `.env` 配置文件模板 (backend/.env, frontend/.env)
    - 脚本需保证幂等性：重复执行不产生副作用
    - _Requirements: 5.2, 4.1_
  - [x] 0.2 创建一键启动脚本 (start.bat / start.sh)
    - 检查conda环境是否存在，不存在则提示运行setup脚本
    - 激活conda环境
    - 检查 `.env` 配置文件是否已填写
    - 启动后端FastAPI服务 (uvicorn)
    - 启动前端Vue开发服务器 (npm run dev)
    - 支持同时启动前后端服务
    - 提供服务状态检查和日志输出
    - 脚本需保证幂等性：已运行的服务不重复启动
    - _Requirements: 17.1_
  - [x] 0.3 创建停止脚本 (stop.bat / stop.sh)
    - 停止后端FastAPI服务
    - 停止前端Vue开发服务器
    - 清理相关进程
    - _Requirements: 17.1_

## Phase 1: 项目初始化与基础架构

- [x] 1. 初始化后端项目结构
  - [x] 1.1 创建FastAPI项目骨架
    - 创建 `backend/` 目录结构
    - 配置 `requirements.txt` 依赖（fastapi, uvicorn, supabase, pydantic, python-jose, hypothesis等）
    - 创建 `app/main.py` FastAPI入口文件
    - 创建 `app/config.py` 配置管理
    - _Requirements: 17.1, 17.2_
  - [x] 1.2 配置Supabase连接
    - 创建 `app/core/supabase.py` Supabase客户端
    - 配置环境变量管理
    - _Requirements: 2.1_
  - [x] 1.3 实现统一响应格式和异常处理
    - 创建 `app/schemas/response.py` 响应模型
    - 创建 `app/core/exceptions.py` 异常类
    - 实现全局异常处理中间件
    - _Requirements: 17.2, 17.4, 17.5_
  - [x]* 1.4 编写属性测试：API响应格式一致性
    - **Property 12: API响应格式一致性**
    - **Validates: Requirements 17.2, 17.4, 17.5**

- [x] 2. 初始化前端项目结构
  - [x] 2.1 创建Vue 3项目
    - 使用Vite创建Vue 3 + TypeScript项目
    - 安装Element Plus、Pinia、Vue Router、Axios
    - 配置项目结构
    - _Requirements: 13.1_
  - [x] 2.2 配置API客户端和路由
    - 创建 `src/api/index.ts` Axios配置
    - 创建 `src/router/index.ts` 路由配置
    - 创建 `src/stores/` Pinia状态管理
    - _Requirements: 17.1_

- [ ] 3. Checkpoint - 确保项目结构正确
  - Ensure all tests pass, ask the user if questions arise.

## Phase 2: 用户认证与权限管理

- [x] 4. 实现用户认证模块
  - [x] 4.1 创建用户数据模型和Schema
    - 创建 `app/models/user.py` 用户模型
    - 创建 `app/schemas/user.py` Pydantic Schema
    - _Requirements: 1.1, 1.3_
  - [x] 4.2 实现认证服务
    - 创建 `app/services/auth_service.py`
    - 实现登录、登出、token刷新功能
    - 集成Supabase Auth
    - _Requirements: 1.1, 1.2, 1.4_
  - [x]* 4.3 编写属性测试：认证令牌有效性
    - **Property 5: 认证令牌有效性**
    - **Validates: Requirements 1.1, 1.2, 1.4**
  - [x] 4.4 实现认证API端点
    - 创建 `app/api/v1/auth.py`
    - 实现 POST /auth/login, POST /auth/logout, POST /auth/refresh
    - _Requirements: 1.1, 1.4_
  - [x] 4.5 实现认证中间件
    - 创建 `app/api/deps.py` 依赖注入
    - 实现JWT验证中间件
    - _Requirements: 1.2_

- [x] 5. 实现角色权限管理
  - [x] 5.1 创建角色和权限数据模型
    - 创建 `app/models/role.py` 角色模型
    - 创建 `app/models/permission.py` 权限模型
    - _Requirements: 1.3_
  - [x] 5.2 实现角色权限服务
    - 创建 `app/services/role_service.py`
    - 实现角色分配、权限检查功能
    - _Requirements: 1.3_
  - [x]* 5.3 编写属性测试：角色权限即时生效
    - **Property 6: 角色权限即时生效**
    - **Validates: Requirements 1.3**
  - [x] 5.4 实现用户管理API
    - 创建 `app/api/v1/users.py`
    - 实现用户CRUD和角色分配接口
    - _Requirements: 1.3, 1.5_

- [x] 6. 实现前端认证模块
  - [x] 6.1 创建登录页面和认证Store
    - 创建 `src/views/login/index.vue`
    - 创建 `src/stores/user.ts`
    - 实现登录、登出、token管理
    - _Requirements: 1.1_
  - [x] 6.2 实现路由守卫
    - 配置路由权限控制
    - 实现token过期处理
    - _Requirements: 1.2, 1.4_

- [ ] 7. Checkpoint - 确保认证模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 3: 会议室管理模块

- [x] 8. 实现会议室基础管理
  - [x] 8.1 创建会议室数据模型和Schema
    - 创建 `app/models/meeting_room.py`
    - 创建 `app/schemas/meeting_room.py`
    - _Requirements: 2.1, 2.2_
  - [x] 8.2 实现会议室服务
    - 创建 `app/services/meeting_room_service.py`
    - 实现会议室CRUD功能
    - _Requirements: 2.1, 2.2, 2.3, 2.4_
  - [x]* 8.3 编写属性测试：数据持久化往返一致性（会议室）
    - **Property 1: 数据持久化往返一致性**
    - **Validates: Requirements 2.1**
  - [x]* 8.4 编写属性测试：级联删除完整性
    - **Property 4: 级联删除完整性**
    - **Validates: Requirements 2.4**
  - [x] 8.5 实现会议室API端点
    - 创建 `app/api/v1/meeting_rooms.py`
    - 实现会议室CRUD接口
    - _Requirements: 2.1, 2.2, 2.5_

- [x] 9. 实现会议室预定功能
  - [x] 9.1 创建预定数据模型和Schema
    - 创建 `app/models/reservation.py`
    - 创建 `app/schemas/reservation.py`
    - _Requirements: 3.1_
  - [x] 9.2 实现预定服务（含冲突检测）
    - 创建 `app/services/reservation_service.py`
    - 实现预定创建、冲突检测、取消功能
    - _Requirements: 3.1, 3.2, 3.4_
  - [x]* 9.3 编写属性测试：会议室预定冲突检测
    - **Property 2: 会议室预定冲突检测**
    - **Validates: Requirements 3.1, 3.2**
  - [x]* 9.4 编写属性测试：预定取消后时间段释放
    - **Property 3: 预定取消后时间段释放**
    - **Validates: Requirements 3.4**
  - [x] 9.5 实现预定API端点
    - 创建 `app/api/v1/reservations.py`
    - 实现预定CRUD和日历查询接口
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [x] 10. 实现前端会议室管理
  - [x] 10.1 创建会议室管理页面
    - 创建 `src/views/meeting/rooms/index.vue`
    - 创建 `src/views/meeting/rooms/form.vue`
    - _Requirements: 2.1, 2.2_
  - [x] 10.2 创建会议预定页面
    - 创建 `src/views/meeting/reservations/index.vue`
    - 创建 `src/views/meeting/calendar/index.vue`
    - _Requirements: 3.1, 3.5_

- [ ] 11. Checkpoint - 确保会议室模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 4: 摄像头配置与AI监控基础

- [x] 12. 实现摄像头配置管理
  - [x] 12.1 创建摄像头数据模型和Schema
    - 创建 `app/models/camera.py`
    - 创建 `app/schemas/camera.py`
    - _Requirements: 4.1_
  - [x] 12.2 实现摄像头服务
    - 创建 `app/services/camera_service.py`
    - 实现摄像头CRUD、状态管理、连接测试
    - _Requirements: 4.1, 4.2, 4.3, 4.4_
  - [x]* 12.3 编写属性测试：输入验证完整性（摄像头URL）
    - **Property 13: 输入验证完整性**
    - **Validates: Requirements 4.5**
  - [x]* 12.4 编写属性测试：摄像头状态同步
    - **Property 17: 摄像头状态同步**
    - **Validates: Requirements 4.3, 4.4**
  - [x] 12.5 实现摄像头API端点
    - 创建 `app/api/v1/cameras.py`
    - 实现摄像头CRUD和状态查询接口
    - _Requirements: 4.1, 4.4, 4.5_

- [x] 13. 实现YOLO检测服务
  - [x] 13.1 创建YOLO检测器
    - 创建 `yolo/detector.py`
    - 加载YOLOv8模型
    - 实现人体检测功能
    - _Requirements: 5.2, 5.3_
  - [x] 13.2 实现视频流处理
    - 创建 `yolo/stream_processor.py`
    - 实现RTSP/RTMP流读取
    - 实现帧处理管道
    - _Requirements: 5.1, 5.5_
  - [x]* 13.3 编写属性测试：YOLO检测边界框生成
    - **Property 16: YOLO检测边界框生成**
    - **Validates: Requirements 5.3**
  - [x] 13.4 实现行为分析器
    - 创建 `yolo/behavior_analyzer.py`
    - 实现玩手机、睡觉行为识别
    - _Requirements: 6.1, 6.2_

- [x] 14. 实现违规事件管理
  - [x] 14.1 创建违规事件数据模型和Schema
    - 创建 `app/models/violation.py`
    - 创建 `app/schemas/violation.py`
    - _Requirements: 6.4_
  - [x] 14.2 实现违规事件服务
    - 创建 `app/services/violation_service.py`
    - 实现违规记录、抓拍、查询功能
    - _Requirements: 6.3, 6.4, 6.5_
  - [x]* 14.3 编写属性测试：违规事件记录完整性
    - **Property 7: 违规事件记录完整性**
    - **Validates: Requirements 6.3, 6.4, 7.1**
  - [x]* 14.4 编写属性测试：查询过滤准确性（违规事件）
    - **Property 8: 查询过滤准确性**
    - **Validates: Requirements 6.5**
  - [x] 14.5 实现违规事件API端点
    - 创建 `app/api/v1/violations.py`
    - 实现违规事件CRUD和统计接口
    - _Requirements: 6.5, 7.1, 7.2_

- [x] 15. 实现监控API端点
  - [x] 15.1 创建监控服务
    - 创建 `app/services/monitoring_service.py`
    - 整合YOLO检测和违规事件服务
    - _Requirements: 5.1, 6.3_
  - [x] 15.2 实现监控API
    - 创建 `app/api/v1/monitoring.py`
    - 实现实时监控流、检测结果推送接口
    - _Requirements: 5.1, 5.4_

- [x] 16. 实现前端监控模块
  - [x] 16.1 创建摄像头配置页面
    - 创建 `src/views/monitoring/cameras/index.vue`
    - _Requirements: 4.1_
  - [x] 16.2 创建实时监控页面
    - 创建 `src/views/monitoring/live/index.vue`
    - 实现多路视频显示
    - _Requirements: 5.1, 5.4_
  - [x] 16.3 创建违规事件页面
    - 创建 `src/views/monitoring/violations/index.vue`
    - _Requirements: 6.5, 7.1_

- [ ] 17. Checkpoint - 确保AI监控模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 5: 培训管理模块

- [x] 18. 实现培训计划管理
  - [x] 18.1 创建培训数据模型和Schema
    - 创建 `app/models/training.py`
    - 创建 `app/schemas/training.py`
    - _Requirements: 8.1_
  - [x] 18.2 实现培训服务
    - 创建 `app/services/training_service.py`
    - 实现培训计划CRUD、执行跟踪功能
    - _Requirements: 8.1, 8.3, 8.4, 8.5_
  - [x]* 18.3 编写属性测试：数据持久化往返一致性（培训计划）
    - **Property 1: 数据持久化往返一致性**
    - **Validates: Requirements 8.1**
  - [x]* 18.4 编写属性测试：统计数据聚合正确性
    - **Property 9: 统计数据聚合正确性**
    - **Validates: Requirements 8.5**
  - [x] 18.5 实现培训API端点
    - 创建 `app/api/v1/training.py`
    - 实现培训计划CRUD和统计接口
    - _Requirements: 8.1, 8.3, 8.4, 8.5_

- [x] 19. 实现培训记录和素材管理
  - [x] 19.1 实现培训记录功能
    - 扩展培训服务，添加记录管理
    - _Requirements: 9.1, 9.5_
  - [x] 19.2 实现培训素材管理
    - 实现文件上传到Supabase Storage
    - 实现素材分类和标签管理
    - _Requirements: 9.2, 9.3, 9.4_
  - [x]* 19.3 编写属性测试：查询过滤准确性（培训素材）
    - **Property 8: 查询过滤准确性**
    - **Validates: Requirements 9.3**

- [x] 20. 实现前端培训模块
  - [x] 20.1 创建培训计划页面
    - 创建 `src/views/training/plans/index.vue`
    - _Requirements: 8.1, 8.3_
  - [x] 20.2 创建培训记录和素材页面
    - 创建 `src/views/training/records/index.vue`
    - 创建 `src/views/training/materials/index.vue`
    - _Requirements: 9.1, 9.2_

- [ ] 21. Checkpoint - 确保培训模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 6: 证书与员工档案管理

- [x] 22. 实现证书管理
  - [x] 22.1 创建证书数据模型和Schema
    - 创建 `app/models/certificate.py`
    - 创建 `app/schemas/certificate.py`
    - _Requirements: 10.1_
  - [x] 22.2 实现证书服务
    - 创建 `app/services/certificate_service.py`
    - 实现证书CRUD、到期提醒功能
    - _Requirements: 10.1, 10.2, 10.3, 10.5_
  - [x]* 22.3 编写属性测试：证书到期提醒准确性
    - **Property 10: 证书到期提醒准确性**
    - **Validates: Requirements 10.2, 10.5**
  - [x] 22.4 实现证书API端点
    - 创建 `app/api/v1/certificates.py`
    - _Requirements: 10.1, 10.3, 10.4_

- [x] 23. 实现员工档案管理
  - [x] 23.1 创建员工数据模型和Schema
    - 创建 `app/models/employee.py`
    - 创建 `app/schemas/employee.py`
    - _Requirements: 11.1_
  - [x] 23.2 实现员工服务
    - 创建 `app/services/employee_service.py`
    - 实现员工CRUD、组织架构查询功能
    - _Requirements: 11.1, 11.2, 11.3, 11.4, 11.5_
  - [x]* 23.3 编写属性测试：组织架构层级正确性
    - **Property 14: 组织架构层级正确性**
    - **Validates: Requirements 11.3**
  - [x]* 23.4 编写属性测试：审计日志完整性
    - **Property 15: 审计日志完整性**
    - **Validates: Requirements 11.4**
  - [x] 23.5 实现员工API端点
    - 创建 `app/api/v1/employees.py`
    - _Requirements: 11.1, 11.2, 11.5_

- [x] 24. 实现前端证书和员工模块
  - [x] 24.1 创建证书管理页面
    - 创建 `src/views/certificate/index.vue`
    - _Requirements: 10.1, 10.3_
  - [x] 24.2 创建员工档案页面
    - 创建 `src/views/employee/index.vue`
    - 创建 `src/views/employee/directory.vue`
    - _Requirements: 11.1, 11.3_

- [ ] 25. Checkpoint - 确保证书和员工模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 7: 第三方管理与系统配置

- [x] 26. 实现第三方管理
  - [x] 26.1 创建第三方数据模型和Schema
    - 创建 `app/models/third_party.py`
    - 创建 `app/schemas/third_party.py`
    - _Requirements: 12.1, 12.2_
  - [x] 26.2 实现第三方服务
    - 创建 `app/services/third_party_service.py`
    - _Requirements: 12.1, 12.2, 12.3, 12.4_
  - [x]* 26.3 编写属性测试：查询过滤准确性（第三方）
    - **Property 8: 查询过滤准确性**
    - **Validates: Requirements 12.3**
  - [x] 26.4 实现第三方API端点
    - 创建 `app/api/v1/third_party.py`
    - _Requirements: 12.1, 12.3, 12.5_

- [x] 27. 实现系统配置管理
  - [x] 27.1 创建系统配置数据模型
    - 创建组织架构、字典、菜单等模型
    - _Requirements: 14.1, 14.2, 14.3_
  - [x] 27.2 实现系统配置服务
    - 创建 `app/services/system_service.py`
    - _Requirements: 14.1, 14.2, 14.3, 14.4, 14.5_
  - [x] 27.3 实现系统配置API端点
    - 创建 `app/api/v1/system.py`
    - _Requirements: 14.1, 14.2, 14.3_

- [x] 28. 实现前端第三方和系统配置模块
  - [x] 28.1 创建第三方管理页面
    - 创建 `src/views/third-party/` 相关页面
    - _Requirements: 12.1, 12.3_
  - [x] 28.2 创建系统配置页面
    - 创建 `src/views/system/` 相关页面
    - _Requirements: 14.1, 14.2, 14.3_

- [ ] 29. Checkpoint - 确保第三方和系统配置模块正常工作
  - Ensure all tests pass, ask the user if questions arise.

## Phase 8: 首页仪表板与日志监控

- [x] 30. 实现统计服务
  - [x] 30.1 创建统计服务
    - 创建 `app/services/statistics_service.py`
    - 实现人员、会议室、培训统计功能
    - _Requirements: 13.1, 13.2, 13.3, 13.4_
  - [x] 30.2 实现统计API端点
    - 创建 `app/api/v1/statistics.py`
    - _Requirements: 13.1, 13.2, 13.3, 13.5_

- [x] 31. 实现日志管理
  - [x] 31.1 创建日志数据模型
    - 创建操作日志、系统日志模型
    - _Requirements: 15.1, 15.3_
  - [x] 31.2 实现日志服务
    - 创建 `app/services/log_service.py`
    - 实现日志记录、查询功能
    - _Requirements: 15.1, 15.2, 15.3_
  - [x] 31.3 实现日志API端点
    - 创建 `app/api/v1/logs.py`
    - _Requirements: 15.2_

- [x] 32. 实现文件管理
  - [x] 32.1 创建文件服务
    - 创建 `app/services/file_service.py`
    - 集成Supabase Storage
    - _Requirements: 16.1, 16.3, 16.4_
  - [x]* 32.2 编写属性测试：文件大小限制验证
    - **Property 11: 文件大小限制验证**
    - **Validates: Requirements 16.5**
  - [x] 32.3 实现文件API端点
    - 创建 `app/api/v1/files.py`
    - _Requirements: 16.1, 16.3, 16.4, 16.5_

- [x] 33. 实现前端仪表板和日志模块
  - [x] 33.1 创建首页仪表板
    - 创建 `src/views/dashboard/index.vue`
    - 集成ECharts图表
    - _Requirements: 13.1, 13.2, 13.3, 13.5_
  - [x] 33.2 创建日志管理页面
    - 创建 `src/views/system/logs/index.vue`
    - _Requirements: 15.2_
  - [x] 33.3 创建个人工作台
    - 创建 `src/views/workspace/index.vue`
    - _Requirements: 2.2.2, 2.2.3_

- [ ] 34. Final Checkpoint - 确保所有模块正常工作
  - Ensure all tests pass, ask the user if questions arise.
