# Design Document: 电力公司会议监控一体化平台

## Overview

本系统是一个基于YOLO的会议室监控管理平台，采用前后端分离架构：
- **后端**: Python (FastAPI) + Supabase (PostgreSQL + Auth + Storage)
- **前端**: Vue 3 + TypeScript + Element Plus
- **AI模块**: YOLOv8 + OpenCV 用于实时视频分析

系统核心功能包括会议室管理、培训管理、AI实时监测（人体检测、行为识别、违规抓拍）、员工档案管理等。

## Architecture

### 系统架构图

```mermaid
graph TB
    subgraph Frontend["前端 (Vue 3)"]
        UI[Vue 3 + Element Plus]
        Router[Vue Router]
        Store[Pinia Store]
        API_Client[Axios API Client]
    end

    subgraph Backend["后端 (Python FastAPI)"]
        FastAPI[FastAPI Server]
        Auth[认证中间件]
        Controllers[API Controllers]
        Services[Business Services]
        YOLO[YOLO Detection Service]
    end

    subgraph Supabase["Supabase"]
        SupaAuth[Supabase Auth]
        SupaDB[(PostgreSQL)]
        SupaStorage[Supabase Storage]
        SupaRealtime[Realtime]
    end

    subgraph External["外部系统"]
        Cameras[摄像头 RTSP/RTMP]
        MediaServer[流媒体服务器]
    end

    UI --> Router
    UI --> Store
    Store --> API_Client
    API_Client --> FastAPI
    
    FastAPI --> Auth
    Auth --> SupaAuth
    FastAPI --> Controllers
    Controllers --> Services
    Services --> SupaDB
    Services --> SupaStorage
    
    YOLO --> Cameras
    YOLO --> MediaServer
    Services --> YOLO
    
    SupaRealtime --> Store
```

### 技术栈详情

| 层级 | 技术选型 | 说明 |
|------|----------|------|
| 前端框架 | Vue 3 + TypeScript | 响应式UI框架 |
| UI组件库 | Element Plus | 企业级UI组件 |
| 状态管理 | Pinia | Vue 3官方状态管理 |
| HTTP客户端 | Axios | API请求 |
| 后端框架 | FastAPI | 高性能Python Web框架 |
| 数据库 | Supabase PostgreSQL | 托管PostgreSQL |
| 认证 | Supabase Auth | JWT认证 |
| 文件存储 | Supabase Storage | 对象存储 |
| AI检测 | YOLOv8 + OpenCV | 目标检测与行为识别 |
| 视频流 | OpenCV + FFmpeg | 视频流处理 |

## Components and Interfaces

### 后端模块结构

```
backend/
├── app/
│   ├── main.py                 # FastAPI入口
│   ├── config.py               # 配置管理
│   ├── dependencies.py         # 依赖注入
│   ├── api/
│   │   ├── v1/
│   │   │   ├── auth.py         # 认证API
│   │   │   ├── users.py        # 用户管理API
│   │   │   ├── meeting_rooms.py # 会议室API
│   │   │   ├── reservations.py # 预定API
│   │   │   ├── training.py     # 培训API
│   │   │   ├── certificates.py # 证书API
│   │   │   ├── monitoring.py   # 监控API
│   │   │   ├── cameras.py      # 摄像头API
│   │   │   ├── violations.py   # 违规事件API
│   │   │   ├── employees.py    # 员工档案API
│   │   │   ├── third_party.py  # 第三方管理API
│   │   │   ├── statistics.py   # 统计API
│   │   │   └── system.py       # 系统管理API
│   │   └── deps.py             # API依赖
│   ├── models/
│   │   ├── user.py
│   │   ├── meeting_room.py
│   │   ├── reservation.py
│   │   ├── training.py
│   │   ├── certificate.py
│   │   ├── camera.py
│   │   ├── violation.py
│   │   ├── employee.py
│   │   └── third_party.py
│   ├── schemas/
│   │   ├── user.py
│   │   ├── meeting_room.py
│   │   ├── reservation.py
│   │   └── ...
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── user_service.py
│   │   ├── meeting_service.py
│   │   ├── training_service.py
│   │   ├── monitoring_service.py
│   │   └── yolo_service.py
│   └── core/
│       ├── security.py
│       ├── supabase.py
│       └── exceptions.py
├── yolo/
│   ├── detector.py             # YOLO检测器
│   ├── behavior_analyzer.py    # 行为分析
│   ├── stream_processor.py     # 视频流处理
│   └── models/                 # YOLO模型文件
└── requirements.txt
```

### 前端模块结构

```
frontend/
├── src/
│   ├── main.ts
│   ├── App.vue
│   ├── api/
│   │   ├── index.ts            # API客户端配置
│   │   ├── auth.ts
│   │   ├── users.ts
│   │   ├── meeting-rooms.ts
│   │   ├── reservations.ts
│   │   ├── training.ts
│   │   ├── monitoring.ts
│   │   └── ...
│   ├── views/
│   │   ├── dashboard/          # 首页仪表板
│   │   ├── workspace/          # 个人工作台
│   │   ├── meeting/            # 会议室管理
│   │   ├── training/           # 培训管理
│   │   ├── monitoring/         # AI监控
│   │   ├── employee/           # 员工档案
│   │   ├── certificate/        # 证书管理
│   │   ├── third-party/        # 第三方管理
│   │   └── system/             # 系统管理
│   ├── components/
│   │   ├── common/
│   │   ├── charts/
│   │   ├── video/
│   │   └── ...
│   ├── stores/
│   │   ├── user.ts
│   │   ├── meeting.ts
│   │   └── ...
│   ├── router/
│   │   └── index.ts
│   ├── utils/
│   └── types/
├── package.json
└── vite.config.ts
```

### 核心接口定义

#### 认证服务接口

```python
class AuthService:
    async def login(self, email: str, password: str) -> TokenResponse:
        """用户登录，返回JWT token"""
        pass
    
    async def logout(self, token: str) -> bool:
        """用户登出"""
        pass
    
    async def refresh_token(self, refresh_token: str) -> TokenResponse:
        """刷新token"""
        pass
    
    async def get_current_user(self, token: str) -> User:
        """获取当前用户信息"""
        pass
```

#### 会议室服务接口

```python
class MeetingRoomService:
    async def create_room(self, room: MeetingRoomCreate) -> MeetingRoom:
        """创建会议室"""
        pass
    
    async def get_rooms(self, filters: RoomFilters) -> List[MeetingRoom]:
        """获取会议室列表"""
        pass
    
    async def update_room(self, room_id: str, room: MeetingRoomUpdate) -> MeetingRoom:
        """更新会议室信息"""
        pass
    
    async def delete_room(self, room_id: str) -> bool:
        """删除会议室"""
        pass
    
    async def associate_camera(self, room_id: str, camera_id: str) -> bool:
        """关联摄像头"""
        pass
```

#### YOLO检测服务接口

```python
class YOLODetectionService:
    def __init__(self, model_path: str):
        """初始化YOLO模型"""
        pass
    
    async def detect_persons(self, frame: np.ndarray) -> List[Detection]:
        """人体检测"""
        pass
    
    async def analyze_behavior(self, frame: np.ndarray, detections: List[Detection]) -> List[BehaviorResult]:
        """行为分析（玩手机、睡觉等）"""
        pass
    
    async def process_stream(self, stream_url: str, callback: Callable) -> None:
        """处理视频流"""
        pass
    
    async def capture_violation(self, frame: np.ndarray, violation: ViolationType) -> ViolationCapture:
        """违规抓拍"""
        pass
```

## Data Models

### 数据库ER图

```mermaid
erDiagram
    users ||--o{ user_roles : has
    users ||--o{ employees : links
    users ||--o{ reservations : creates
    users ||--o{ operation_logs : generates
    
    roles ||--o{ user_roles : assigned
    roles ||--o{ role_permissions : has
    permissions ||--o{ role_permissions : granted
    
    departments ||--o{ employees : contains
    departments ||--o{ departments : parent
    
    meeting_rooms ||--o{ reservations : booked
    meeting_rooms ||--o{ cameras : has
    meeting_rooms ||--o{ violations : occurs
    
    reservations ||--o{ meeting_minutes : has
    reservations ||--o{ reservation_participants : includes
    
    cameras ||--o{ violations : captures
    
    training_categories ||--o{ training_plans : categorizes
    training_plans ||--o{ training_records : executes
    training_plans ||--o{ training_participants : includes
    training_materials ||--o{ training_plan_materials : used
    
    certificate_categories ||--o{ certificates : categorizes
    employees ||--o{ certificates : holds
    
    third_party_companies ||--o{ third_party_personnel : employs
    third_party_positions ||--o{ third_party_personnel : assigned

    users {
        uuid id PK
        string email
        string password_hash
        string username
        boolean is_active
        timestamp created_at
        timestamp last_login
    }
    
    roles {
        uuid id PK
        string name
        string code
        string description
        boolean is_active
    }
    
    permissions {
        uuid id PK
        string name
        string code
        string resource
        string action
    }
    
    departments {
        uuid id PK
        string name
        string code
        uuid parent_id FK
        integer sort_order
        uuid leader_id FK
    }
    
    employees {
        uuid id PK
        uuid user_id FK
        string name
        string gender
        date birth_date
        string id_card
        string phone
        string email
        string photo_url
        string employee_no
        uuid department_id FK
        string position
        string level
        date hire_date
        string education
        string degree
        string school
        string major
    }
    
    meeting_rooms {
        uuid id PK
        string name
        string code
        uuid department_id FK
        string location
        string floor
        integer capacity
        boolean is_active
        jsonb ai_rules
    }
    
    cameras {
        uuid id PK
        string name
        string code
        uuid meeting_room_id FK
        string position_desc
        string model
        string ip_address
        string stream_url
        string resolution
        integer frame_rate
        string status
    }
    
    reservations {
        uuid id PK
        uuid meeting_room_id FK
        uuid creator_id FK
        string title
        text description
        timestamp start_time
        timestamp end_time
        string status
        timestamp created_at
    }
    
    violations {
        uuid id PK
        uuid camera_id FK
        uuid meeting_room_id FK
        uuid reservation_id FK
        string violation_type
        string image_url
        timestamp captured_at
        string status
        text notes
        uuid processed_by FK
        timestamp processed_at
    }
    
    training_plans {
        uuid id PK
        string name
        uuid category_id FK
        timestamp start_time
        timestamp end_time
        string location
        text content
        text objectives
        string trainer_type
        string trainer_name
        string status
    }
    
    certificates {
        uuid id PK
        uuid employee_id FK
        uuid category_id FK
        string name
        string cert_number
        string issuing_authority
        date issue_date
        date expiry_date
        string status
    }
    
    third_party_companies {
        uuid id PK
        string name
        string credit_code
        string company_type
        string contact_person
        string contact_phone
        text projects
    }
    
    third_party_personnel {
        uuid id PK
        uuid company_id FK
        uuid position_id FK
        string name
        string gender
        string phone
        string id_card
    }
```

### 核心Schema定义

```python
# schemas/user.py
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from uuid import UUID

class UserBase(BaseModel):
    email: EmailStr
    username: str

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: UUID
    is_active: bool
    created_at: datetime
    last_login: Optional[datetime]
    roles: List[str] = []

    class Config:
        from_attributes = True

# schemas/meeting_room.py
class MeetingRoomBase(BaseModel):
    name: str
    code: str
    location: str
    floor: Optional[str] = None
    capacity: int
    department_id: Optional[UUID] = None

class MeetingRoomCreate(MeetingRoomBase):
    pass

class MeetingRoomUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = None
    is_active: Optional[bool] = None

class MeetingRoomResponse(MeetingRoomBase):
    id: UUID
    is_active: bool
    cameras: List["CameraResponse"] = []

    class Config:
        from_attributes = True

# schemas/violation.py
class ViolationBase(BaseModel):
    camera_id: UUID
    meeting_room_id: UUID
    reservation_id: Optional[UUID] = None
    violation_type: str  # phone_usage, sleeping, entry, exit
    image_url: str

class ViolationCreate(ViolationBase):
    pass

class ViolationResponse(ViolationBase):
    id: UUID
    captured_at: datetime
    status: str  # pending, processed, dismissed
    notes: Optional[str] = None
    processed_by: Optional[UUID] = None
    processed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
```



## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

基于需求分析，以下是系统需要满足的核心正确性属性：

### Property 1: 数据持久化往返一致性 (Data Persistence Round-Trip)

*For any* valid entity data (meeting room, employee, training plan, certificate, etc.), serializing to JSON, storing in database, retrieving, and deserializing SHALL produce an equivalent object.

**Validates: Requirements 2.1, 4.1, 6.4, 8.1, 10.1, 11.1, 12.1, 17.3**

### Property 2: 会议室预定冲突检测 (Reservation Conflict Detection)

*For any* two reservations for the same meeting room, if their time ranges overlap, the system SHALL reject the second reservation and return conflict information.

**Validates: Requirements 3.1, 3.2**

### Property 3: 预定取消后时间段释放 (Time Slot Release After Cancellation)

*For any* cancelled reservation, the previously occupied time slot SHALL become available for new reservations immediately.

**Validates: Requirements 3.4**

### Property 4: 级联删除完整性 (Cascade Deletion Integrity)

*For any* deleted meeting room, all associated reservations and camera associations SHALL be removed, leaving no orphaned records.

**Validates: Requirements 2.4**

### Property 5: 认证令牌有效性 (Authentication Token Validity)

*For any* valid user credentials, authentication SHALL produce a valid JWT token; *for any* invalid or expired token, protected resource access SHALL be rejected with 401 status.

**Validates: Requirements 1.1, 1.2, 1.4**

### Property 6: 角色权限即时生效 (Role Permission Immediate Effect)

*For any* role assignment operation, the user's effective permissions SHALL reflect the change immediately in subsequent authorization checks.

**Validates: Requirements 1.3**

### Property 7: 违规事件记录完整性 (Violation Event Record Completeness)

*For any* detected violation, the created event record SHALL contain all required fields: timestamp, location, violation type, and captured image URL.

**Validates: Requirements 6.3, 6.4, 7.1**

### Property 8: 查询过滤准确性 (Query Filter Accuracy)

*For any* query with filters (date range, type, category, etc.), all returned results SHALL match the specified filter criteria, and no matching records SHALL be excluded.

**Validates: Requirements 6.5, 8.3, 9.3, 10.3, 11.2, 12.3, 16.4**

### Property 9: 统计数据聚合正确性 (Statistics Aggregation Correctness)

*For any* statistics query, the aggregated values (counts, rates, sums) SHALL correctly reflect the underlying data records.

**Validates: Requirements 7.2, 8.5**

### Property 10: 证书到期提醒准确性 (Certificate Expiration Reminder Accuracy)

*For any* certificate with expiry date within 30 days from current date, the system SHALL generate an expiration reminder.

**Validates: Requirements 10.2, 10.5**

### Property 11: 文件大小限制验证 (File Size Limit Validation)

*For any* file upload request where file size exceeds 50MB, the system SHALL reject the upload and return an appropriate error message.

**Validates: Requirements 16.5**

### Property 12: API响应格式一致性 (API Response Format Consistency)

*For any* API response, the response body SHALL be valid JSON with consistent structure including status code, message, data, and request ID.

**Validates: Requirements 17.2, 17.4, 17.5**

### Property 13: 输入验证完整性 (Input Validation Completeness)

*For any* API request with invalid parameters (missing required fields, wrong types, invalid formats), the system SHALL reject the request and return descriptive validation errors.

**Validates: Requirements 4.5, 11.5, 12.4, 17.1**

### Property 14: 组织架构层级正确性 (Organization Hierarchy Correctness)

*For any* department tree query, the returned structure SHALL correctly represent parent-child relationships with no circular references.

**Validates: Requirements 11.3, 14.1**

### Property 15: 审计日志完整性 (Audit Log Completeness)

*For any* data modification operation (create, update, delete), an audit log entry SHALL be created with operator, timestamp, module, action type, and result.

**Validates: Requirements 11.4, 15.1**

### Property 16: YOLO检测边界框生成 (YOLO Detection Bounding Box Generation)

*For any* person detection result from YOLO model, the system SHALL generate valid bounding box coordinates within the frame dimensions.

**Validates: Requirements 5.3**

### Property 17: 摄像头状态同步 (Camera Status Synchronization)

*For any* camera status change (online/offline), the system SHALL update the stored status and the status query SHALL return the current state.

**Validates: Requirements 4.3, 4.4**

## Error Handling

### 错误处理策略

#### 1. API层错误处理

```python
# core/exceptions.py
from fastapi import HTTPException, status

class AppException(Exception):
    """应用基础异常"""
    def __init__(self, code: str, message: str, status_code: int = 400):
        self.code = code
        self.message = message
        self.status_code = status_code

class ValidationError(AppException):
    """验证错误"""
    def __init__(self, message: str, field: str = None):
        super().__init__("VALIDATION_ERROR", message, 400)
        self.field = field

class NotFoundError(AppException):
    """资源不存在"""
    def __init__(self, resource: str, id: str):
        super().__init__("NOT_FOUND", f"{resource} with id {id} not found", 404)

class ConflictError(AppException):
    """资源冲突"""
    def __init__(self, message: str):
        super().__init__("CONFLICT", message, 409)

class AuthenticationError(AppException):
    """认证错误"""
    def __init__(self, message: str = "Authentication failed"):
        super().__init__("AUTH_ERROR", message, 401)

class AuthorizationError(AppException):
    """授权错误"""
    def __init__(self, message: str = "Permission denied"):
        super().__init__("FORBIDDEN", message, 403)
```

#### 2. 统一错误响应格式

```python
# schemas/response.py
from pydantic import BaseModel
from typing import Optional, Any, List

class ErrorDetail(BaseModel):
    field: Optional[str] = None
    message: str

class ErrorResponse(BaseModel):
    success: bool = False
    code: str
    message: str
    errors: Optional[List[ErrorDetail]] = None
    request_id: str

class SuccessResponse(BaseModel):
    success: bool = True
    message: str = "Success"
    data: Optional[Any] = None
    request_id: str
```

#### 3. 全局异常处理器

```python
# main.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uuid

app = FastAPI()

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = str(uuid.uuid4())
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response

@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "code": exc.code,
            "message": exc.message,
            "request_id": request.state.request_id
        }
    )
```

### YOLO检测错误处理

```python
class YOLODetectionError(AppException):
    """YOLO检测错误"""
    pass

class StreamConnectionError(YOLODetectionError):
    """视频流连接错误"""
    def __init__(self, stream_url: str):
        super().__init__("STREAM_ERROR", f"Failed to connect to stream: {stream_url}", 503)

class ModelLoadError(YOLODetectionError):
    """模型加载错误"""
    def __init__(self, model_path: str):
        super().__init__("MODEL_ERROR", f"Failed to load YOLO model: {model_path}", 500)
```

## Testing Strategy

### 测试框架选择

- **单元测试**: pytest
- **属性测试**: hypothesis (Python Property-Based Testing库)
- **API测试**: pytest + httpx
- **前端测试**: Vitest + Vue Test Utils

### 单元测试策略

单元测试覆盖以下场景：
- 服务层业务逻辑
- 数据验证函数
- 工具函数
- API端点基本功能

### 属性测试策略

使用 **Hypothesis** 库进行属性测试，每个属性测试运行至少100次迭代。

#### 属性测试示例

```python
# tests/properties/test_reservation_properties.py
from hypothesis import given, strategies as st, settings
from datetime import datetime, timedelta

# Property 2: 会议室预定冲突检测
@settings(max_examples=100)
@given(
    room_id=st.uuids(),
    start1=st.datetimes(min_value=datetime(2024, 1, 1)),
    duration1=st.integers(min_value=30, max_value=480),
    start2=st.datetimes(min_value=datetime(2024, 1, 1)),
    duration2=st.integers(min_value=30, max_value=480)
)
def test_reservation_conflict_detection(room_id, start1, duration1, start2, duration2):
    """
    **Feature: meeting-monitoring-platform, Property 2: 会议室预定冲突检测**
    For any two reservations for the same meeting room, if their time ranges overlap,
    the system SHALL reject the second reservation.
    """
    end1 = start1 + timedelta(minutes=duration1)
    end2 = start2 + timedelta(minutes=duration2)
    
    # Check if time ranges overlap
    overlaps = start1 < end2 and start2 < end1
    
    # Create first reservation
    reservation1 = create_reservation(room_id, start1, end1)
    assert reservation1 is not None
    
    # Attempt second reservation
    result = create_reservation(room_id, start2, end2)
    
    if overlaps:
        assert result is None or result.error == "CONFLICT"
    else:
        assert result is not None and result.error is None


# Property 3: 预定取消后时间段释放
@settings(max_examples=100)
@given(
    room_id=st.uuids(),
    start=st.datetimes(min_value=datetime(2024, 1, 1)),
    duration=st.integers(min_value=30, max_value=480)
)
def test_time_slot_release_after_cancellation(room_id, start, duration):
    """
    **Feature: meeting-monitoring-platform, Property 3: 预定取消后时间段释放**
    For any cancelled reservation, the time slot SHALL become available.
    """
    end = start + timedelta(minutes=duration)
    
    # Create and cancel reservation
    reservation = create_reservation(room_id, start, end)
    cancel_reservation(reservation.id)
    
    # Same time slot should now be available
    new_reservation = create_reservation(room_id, start, end)
    assert new_reservation is not None
    assert new_reservation.error is None
```

```python
# tests/properties/test_data_persistence_properties.py
from hypothesis import given, strategies as st, settings
from app.schemas.meeting_room import MeetingRoomCreate

# Property 1: 数据持久化往返一致性
@settings(max_examples=100)
@given(
    name=st.text(min_size=1, max_size=100),
    code=st.text(min_size=1, max_size=50, alphabet=st.characters(whitelist_categories=('L', 'N'))),
    location=st.text(min_size=1, max_size=200),
    capacity=st.integers(min_value=1, max_value=1000)
)
def test_meeting_room_round_trip(name, code, location, capacity):
    """
    **Feature: meeting-monitoring-platform, Property 1: 数据持久化往返一致性**
    For any valid meeting room data, storing and retrieving SHALL produce equivalent data.
    """
    room_data = MeetingRoomCreate(
        name=name,
        code=code,
        location=location,
        capacity=capacity
    )
    
    # Store
    created = meeting_room_service.create_room(room_data)
    
    # Retrieve
    retrieved = meeting_room_service.get_room(created.id)
    
    # Verify round-trip
    assert retrieved.name == name
    assert retrieved.code == code
    assert retrieved.location == location
    assert retrieved.capacity == capacity
```

```python
# tests/properties/test_api_properties.py
from hypothesis import given, strategies as st, settings
import json

# Property 12: API响应格式一致性
@settings(max_examples=100)
@given(
    endpoint=st.sampled_from(['/api/v1/rooms', '/api/v1/users', '/api/v1/training']),
    method=st.sampled_from(['GET', 'POST'])
)
def test_api_response_format_consistency(client, endpoint, method):
    """
    **Feature: meeting-monitoring-platform, Property 12: API响应格式一致性**
    For any API response, the body SHALL be valid JSON with consistent structure.
    """
    if method == 'GET':
        response = client.get(endpoint)
    else:
        response = client.post(endpoint, json={})
    
    # Response should be valid JSON
    data = response.json()
    
    # Should have consistent structure
    assert 'success' in data
    assert 'request_id' in data
    assert isinstance(data['request_id'], str)
    
    if not data['success']:
        assert 'code' in data
        assert 'message' in data


# Property 13: 输入验证完整性
@settings(max_examples=100)
@given(
    invalid_data=st.fixed_dictionaries({
        'name': st.one_of(st.none(), st.just('')),
        'capacity': st.one_of(st.none(), st.integers(max_value=0), st.text())
    })
)
def test_input_validation_completeness(client, invalid_data):
    """
    **Feature: meeting-monitoring-platform, Property 13: 输入验证完整性**
    For any invalid input, the system SHALL reject and return validation errors.
    """
    response = client.post('/api/v1/rooms', json=invalid_data)
    
    assert response.status_code in [400, 422]
    data = response.json()
    assert data['success'] == False
    assert 'code' in data
```

```python
# tests/properties/test_filter_properties.py
from hypothesis import given, strategies as st, settings
from datetime import datetime, timedelta

# Property 8: 查询过滤准确性
@settings(max_examples=100)
@given(
    violation_type=st.sampled_from(['phone_usage', 'sleeping', 'entry', 'exit']),
    days_ago=st.integers(min_value=0, max_value=365)
)
def test_query_filter_accuracy(violation_type, days_ago):
    """
    **Feature: meeting-monitoring-platform, Property 8: 查询过滤准确性**
    For any query with filters, all returned results SHALL match the filter criteria.
    """
    start_date = datetime.now() - timedelta(days=days_ago)
    end_date = datetime.now()
    
    results = violation_service.query(
        violation_type=violation_type,
        start_date=start_date,
        end_date=end_date
    )
    
    for violation in results:
        assert violation.violation_type == violation_type
        assert start_date <= violation.captured_at <= end_date
```

### 测试目录结构

```
tests/
├── conftest.py                 # pytest配置和fixtures
├── unit/
│   ├── test_auth_service.py
│   ├── test_meeting_service.py
│   ├── test_training_service.py
│   └── test_yolo_service.py
├── properties/
│   ├── test_reservation_properties.py
│   ├── test_data_persistence_properties.py
│   ├── test_api_properties.py
│   ├── test_filter_properties.py
│   └── test_validation_properties.py
├── integration/
│   ├── test_api_endpoints.py
│   └── test_supabase_integration.py
└── fixtures/
    ├── sample_data.py
    └── mock_yolo_results.py
```

### 测试运行配置

```ini
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = -v --tb=short
markers =
    unit: Unit tests
    property: Property-based tests
    integration: Integration tests
```

### 前端测试策略

```typescript
// tests/unit/components/MeetingRoomForm.spec.ts
import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import MeetingRoomForm from '@/components/MeetingRoomForm.vue'

describe('MeetingRoomForm', () => {
  it('validates required fields', async () => {
    const wrapper = mount(MeetingRoomForm)
    await wrapper.find('form').trigger('submit')
    expect(wrapper.find('.error-message').exists()).toBe(true)
  })

  it('submits valid data', async () => {
    const wrapper = mount(MeetingRoomForm)
    await wrapper.find('input[name="name"]').setValue('会议室A')
    await wrapper.find('input[name="capacity"]').setValue(20)
    await wrapper.find('form').trigger('submit')
    expect(wrapper.emitted('submit')).toBeTruthy()
  })
})
```
