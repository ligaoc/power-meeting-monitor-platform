# Design Document: Frontend Mock Demo

## Overview

本设计实现一个纯静态的前端演示版本，通过在 API 层条件拦截请求并返回本地 Mock 数据，使前端可以完全脱离后端服务独立运行。构建产物为纯静态文件，可直接复制分发给他人演示。

### 核心设计原则

1. **零依赖**：不引入 MSW 等额外 Mock 框架，使用纯 TypeScript 实现
2. **最小侵入**：仅修改 API 层，业务组件代码无需任何改动
3. **条件编译**：通过环境变量控制，非 Mock 模式下 Mock 代码不会被打包
4. **静态可分发**：构建产物可直接双击打开或放到任意静态服务器

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Vue Components                          │
│  (Dashboard, Login, MeetingRooms, Employees, Violations...)  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    API Layer (api/index.ts)                  │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  if (VITE_MOCK_ENABLED) {                           │    │
│  │    return mockRequest(config)  ──► Mock Handler     │    │
│  │  } else {                                           │    │
│  │    return axios(config)        ──► Real Backend     │    │
│  │  }                                                  │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│     Mock Handler        │     │     Real Backend        │
│  (mock/index.ts)        │     │   (axios request)       │
│  ┌───────────────────┐  │     └─────────────────────────┘
│  │ Route Matching    │  │
│  │ /auth/login ──────┼──┼──► mockAuth.login()
│  │ /employees ───────┼──┼──► mockEmployees.list()
│  │ /meeting-rooms ───┼──┼──► mockMeetingRooms.list()
│  │ /violations ──────┼──┼──► mockViolations.list()
│  │ ...               │  │
│  └───────────────────┘  │
└─────────────────────────┘
              │
              ▼
┌─────────────────────────┐
│     Mock Data           │
│  (mock/data/*.ts)       │
│  - employees.ts         │
│  - meetingRooms.ts      │
│  - violations.ts        │
│  - cameras.ts           │
│  - statistics.ts        │
└─────────────────────────┘
```

## Components and Interfaces

### 1. Mock 入口 (mock/index.ts)

```typescript
interface MockConfig {
  method: string
  url: string
  params?: Record<string, any>
  data?: any
}

interface MockResponse<T = any> {
  success: boolean
  data: T
  message?: string
}

// 主要导出函数
export function mockRequest(config: MockConfig): Promise<MockResponse>
```

### 2. Mock 路由处理器 (mock/handlers.ts)

```typescript
type MockHandler = (config: MockConfig) => MockResponse | Promise<MockResponse>

interface MockRoute {
  method: 'GET' | 'POST' | 'PUT' | 'DELETE'
  pattern: RegExp | string
  handler: MockHandler
}

// 路由匹配和分发
export function matchRoute(config: MockConfig): MockHandler | null
```

### 3. Mock 数据模块

每个数据模块提供 CRUD 操作的 Mock 实现：

```typescript
// mock/data/employees.ts
export const mockEmployees = {
  list(params: { page?: number; keyword?: string }): MockResponse
  get(id: string): MockResponse
  create(data: any): MockResponse
  update(id: string, data: any): MockResponse
  delete(id: string): MockResponse
}
```

### 4. API 层修改 (api/index.ts)

```typescript
// 条件导入 Mock 模块
const mockEnabled = import.meta.env.VITE_MOCK_ENABLED === 'true'

// 请求拦截器中判断
if (mockEnabled) {
  return mockRequest(config)
}
```

## Data Models

### Mock 数据结构

所有 Mock 数据遵循后端 API 的响应格式：

```typescript
// 分页响应
interface PaginatedResponse<T> {
  items: T[]
  total: number
  page: number
  page_size: number
}

// 员工
interface Employee {
  id: string
  employee_no: string
  name: string
  gender: 'male' | 'female'
  department_id: string
  position: string
  phone: string
  email: string
}

// 会议室
interface MeetingRoom {
  id: string
  name: string
  code: string
  location: string
  floor?: string
  capacity: number
  is_active: boolean
}

// 违规记录
interface Violation {
  id: string
  violation_type: 'phone_usage' | 'sleeping' | 'other'
  meeting_room_id: string
  captured_at: string
  image_url: string
  status: 'pending' | 'processed' | 'dismissed'
}

// 摄像头
interface Camera {
  id: string
  name: string
  code: string
  stream_url: string
  resolution: string
  status: 'online' | 'offline'
}

// 预定
interface Reservation {
  id: string
  title: string
  meeting_room_id: string
  start_time: string
  end_time: string
  status: 'pending' | 'confirmed' | 'cancelled'
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

由于本功能主要是 UI 展示和静态构建，大部分验收标准是具体示例而非通用属性。以下是可测试的属性：

**Property 1: Mock 路由匹配一致性**
*For any* API 请求配置，如果 Mock 模式启用，路由匹配器应返回与请求 URL 和方法对应的处理器，或在无匹配时返回 null
**Validates: Requirements 2.3**

**Property 2: Mock 响应格式一致性**
*For any* Mock 处理器返回的响应，其结构应包含 success 布尔值和 data 字段，与真实 API 响应格式一致
**Validates: Requirements 1.3, 1.4**

## Error Handling

### Mock 模式下的错误处理

1. **未匹配路由**：返回 404 响应，包含友好错误信息
2. **模拟业务错误**：如登录失败、数据验证失败等，返回对应错误响应
3. **控制台警告**：开发模式下，未匹配的请求会在控制台输出警告

```typescript
// 未匹配路由的默认响应
{
  success: false,
  message: `Mock: 未找到匹配的路由 ${method} ${url}`,
  data: null
}
```

## Testing Strategy

### 手动测试

由于本功能主要是 UI 展示，采用手动测试验证：

1. **启动测试**：`npm run dev:mock` 启动 Mock 模式开发服务器
2. **页面遍历**：访问所有页面，验证数据正确显示
3. **CRUD 测试**：在各页面执行增删改查操作，验证响应正确
4. **构建测试**：`npm run build:mock` 构建后，验证静态文件可独立运行

### 属性测试

使用 Vitest 进行属性测试：

```typescript
// 测试路由匹配一致性
describe('Mock Router', () => {
  it.prop([fc.string(), fc.constantFrom('GET', 'POST', 'PUT', 'DELETE')])(
    'should return handler or null for any request',
    (url, method) => {
      const result = matchRoute({ url, method, params: {}, data: {} })
      expect(result === null || typeof result === 'function').toBe(true)
    }
  )
})
```

## File Structure

```
frontend/
├── src/
│   ├── api/
│   │   └── index.ts          # 修改：添加 Mock 条件判断
│   ├── mock/
│   │   ├── index.ts          # Mock 入口
│   │   ├── handlers.ts       # 路由处理器
│   │   └── data/
│   │       ├── auth.ts       # 认证 Mock 数据
│   │       ├── employees.ts  # 员工 Mock 数据
│   │       ├── meetingRooms.ts # 会议室 Mock 数据
│   │       ├── violations.ts # 违规 Mock 数据
│   │       ├── cameras.ts    # 摄像头 Mock 数据
│   │       ├── reservations.ts # 预定 Mock 数据
│   │       └── statistics.ts # 统计 Mock 数据
│   └── ...
├── .env.mock                 # Mock 模式环境变量
├── vite.config.ts            # 修改：添加 Mock 构建配置
└── package.json              # 修改：添加 Mock 相关脚本
```

## Build Configuration

### 环境变量文件 (.env.mock)

```env
VITE_MOCK_ENABLED=true
VITE_API_BASE_URL=/api/v1
```

### Vite 配置修改

```typescript
// vite.config.ts
export default defineConfig({
  base: './',  // 相对路径，支持直接打开
  build: {
    outDir: 'dist',
    assetsDir: 'assets'
  }
})
```

### NPM Scripts

```json
{
  "scripts": {
    "dev": "vite",
    "dev:mock": "vite --mode mock",
    "build": "vue-tsc && vite build",
    "build:mock": "vue-tsc && vite build --mode mock"
  }
}
```
