# Requirements Document

## Introduction

本系统是一个基于YOLO的电力公司会议监控一体化平台，旨在实现会议室管理、培训管理、AI实时监测等功能的数字化管理。系统采用前后端分离架构，后端使用Python + Supabase，前端使用Vue框架，通过YOLO模型实现会议现场的人体检测、行为识别和违规抓拍功能。

## Glossary

- **Meeting_Monitoring_System**: 会议监控一体化平台系统
- **YOLO_Detection_Module**: 基于YOLO的AI检测模块，负责人体检测、行为识别
- **Meeting_Room_Module**: 会议室管理模块
- **Training_Module**: 培训管理模块
- **User_Management_Module**: 用户管理模块
- **Supabase**: 后端即服务平台，提供数据库、认证、存储等功能
- **RTSP/RTMP**: 实时流媒体传输协议
- **Violation_Event**: 违规事件，包括玩手机、睡觉等行为

## Requirements

### Requirement 1: 用户认证与权限管理

**User Story:** As a 系统管理员, I want to 管理用户账户和角色权限, so that 不同角色的用户可以访问相应的功能模块。

#### Acceptance Criteria

1. WHEN a user submits valid credentials THEN the Meeting_Monitoring_System SHALL authenticate the user and return a JWT token within 3 seconds
2. WHEN a user attempts to access a protected resource without valid authentication THEN the Meeting_Monitoring_System SHALL reject the request and return a 401 status code
3. WHEN an administrator assigns a role to a user THEN the Meeting_Monitoring_System SHALL update the user's permissions immediately
4. WHEN a user's session expires THEN the Meeting_Monitoring_System SHALL require re-authentication before allowing further access
5. WHILE a user is logged in THEN the Meeting_Monitoring_System SHALL track the user's online status and last activity time

### Requirement 2: 会议室信息管理

**User Story:** As a 监控管理员, I want to 管理会议室基本信息和关联摄像头配置, so that 会议室可以被正确监控和预定。

#### Acceptance Criteria

1. WHEN an administrator creates a new meeting room THEN the Meeting_Room_Module SHALL store the room information including name, location, capacity, and associated camera configuration
2. WHEN an administrator updates meeting room information THEN the Meeting_Room_Module SHALL validate the data and persist the changes
3. WHEN an administrator associates a camera with a meeting room THEN the Meeting_Room_Module SHALL establish the relationship and enable monitoring for that room
4. WHEN a meeting room is deleted THEN the Meeting_Room_Module SHALL remove all associated reservations and camera associations
5. WHEN querying meeting rooms THEN the Meeting_Room_Module SHALL return results within 2 seconds for up to 1000 rooms

### Requirement 3: 会议室预定管理

**User Story:** As a 普通员工, I want to 预定会议室并管理我的预定, so that 我可以安排和参加会议。

#### Acceptance Criteria

1. WHEN a user submits a meeting room reservation request THEN the Meeting_Room_Module SHALL check availability and create the reservation if the time slot is available
2. WHEN a user attempts to reserve an already booked time slot THEN the Meeting_Room_Module SHALL reject the request and display the conflict information
3. WHEN a reservation is created THEN the Meeting_Room_Module SHALL notify all invited participants via the system
4. WHEN a user cancels a reservation THEN the Meeting_Room_Module SHALL release the time slot and notify all participants
5. WHEN displaying the meeting calendar THEN the Meeting_Room_Module SHALL show all reservations in month, week, and day views with color-coded status indicators

### Requirement 4: 摄像头配置管理

**User Story:** As a 监控管理员, I want to 配置和管理摄像头设备, so that AI监控系统可以获取视频流进行分析。

#### Acceptance Criteria

1. WHEN an administrator adds a new camera THEN the Meeting_Monitoring_System SHALL store the camera configuration including RTSP/RTMP stream URL, resolution, and frame rate
2. WHEN an administrator tests camera connection THEN the Meeting_Monitoring_System SHALL attempt to connect and return the connection status within 10 seconds
3. WHEN a camera goes offline THEN the Meeting_Monitoring_System SHALL update the camera status and log the event
4. WHEN querying camera status THEN the Meeting_Monitoring_System SHALL return the current online/offline status for all configured cameras
5. IF a camera configuration contains invalid stream URL THEN the Meeting_Monitoring_System SHALL reject the configuration and display a validation error

### Requirement 5: AI实时监控与人体检测

**User Story:** As a 监控管理员, I want to 实时监控会议室并检测人员, so that 我可以了解会议室的使用情况。

#### Acceptance Criteria

1. WHEN the monitoring view is opened THEN the YOLO_Detection_Module SHALL display real-time video streams from configured cameras
2. WHEN processing video frames THEN the YOLO_Detection_Module SHALL detect human presence with at least 85% accuracy
3. WHEN a person is detected THEN the YOLO_Detection_Module SHALL draw bounding boxes around detected individuals in the video stream
4. WHEN multiple cameras are configured THEN the Meeting_Monitoring_System SHALL support displaying up to 9 video streams simultaneously
5. WHILE monitoring is active THEN the YOLO_Detection_Module SHALL process video frames at a minimum rate of 15 frames per second

### Requirement 6: 行为识别与违规检测

**User Story:** As a 监控管理员, I want to 自动识别会议中的违规行为, so that 可以维护会议纪律。

#### Acceptance Criteria

1. WHEN analyzing video frames THEN the YOLO_Detection_Module SHALL identify phone usage behavior with at least 80% accuracy
2. WHEN analyzing video frames THEN the YOLO_Detection_Module SHALL identify sleeping behavior with at least 80% accuracy
3. WHEN a violation is detected THEN the YOLO_Detection_Module SHALL automatically capture a screenshot and record the event details
4. WHEN a violation event is created THEN the Meeting_Monitoring_System SHALL store the event with timestamp, location, violation type, and captured image
5. WHEN querying violation events THEN the Meeting_Monitoring_System SHALL support filtering by date range, violation type, and meeting room

### Requirement 7: 违规事件报告

**User Story:** As a 管理层, I want to 查看违规事件报告和统计, so that 我可以了解会议纪律执行情况。

#### Acceptance Criteria

1. WHEN a violation event is recorded THEN the Meeting_Monitoring_System SHALL generate an event report containing time, location, violation type, and captured image
2. WHEN an administrator queries violation statistics THEN the Meeting_Monitoring_System SHALL return aggregated data by violation type, time period, and meeting room
3. WHEN exporting violation reports THEN the Meeting_Monitoring_System SHALL generate reports in PDF or Excel format
4. WHEN displaying violation trends THEN the Meeting_Monitoring_System SHALL show trend charts for the selected time period
5. WHEN a violation report is processed THEN the Meeting_Monitoring_System SHALL update the report status and record the processing details

### Requirement 8: 培训计划管理

**User Story:** As a 培训管理员, I want to 创建和管理培训计划, so that 员工可以参加培训提升技能。

#### Acceptance Criteria

1. WHEN a training administrator creates a training plan THEN the Training_Module SHALL store the plan with name, category, time, location, content, and target participants
2. WHEN a training plan is published THEN the Training_Module SHALL notify all target participants
3. WHEN querying training plans THEN the Training_Module SHALL support filtering by category, status, and date range
4. WHEN a training plan is executed THEN the Training_Module SHALL track attendance and completion status
5. WHEN calculating training statistics THEN the Training_Module SHALL compute completion rate, attendance rate, and effectiveness metrics

### Requirement 9: 培训记录与素材管理

**User Story:** As a 培训管理员, I want to 记录培训执行情况并管理培训素材, so that 培训过程可以被追溯和复用。

#### Acceptance Criteria

1. WHEN a training session is completed THEN the Training_Module SHALL create a training record with attendance list, content summary, and effectiveness evaluation
2. WHEN uploading training materials THEN the Training_Module SHALL accept PDF files and store them with category and tag information
3. WHEN querying training materials THEN the Training_Module SHALL support search by name, category, and tags
4. WHEN a training material is associated with a plan THEN the Training_Module SHALL track the usage statistics
5. WHEN exporting training records THEN the Training_Module SHALL generate reports containing all relevant training information

### Requirement 10: 证书管理

**User Story:** As a 培训管理员, I want to 管理员工和企业证书, so that 证书信息可以被有效追踪和管理。

#### Acceptance Criteria

1. WHEN an administrator creates a certificate record THEN the Meeting_Monitoring_System SHALL store the certificate with name, number, category, issuing authority, and validity period
2. WHEN a certificate approaches expiration (30 days before) THEN the Meeting_Monitoring_System SHALL generate an expiration reminder notification
3. WHEN querying certificates THEN the Meeting_Monitoring_System SHALL support filtering by person, category, and validity status
4. WHEN exporting certificate data THEN the Meeting_Monitoring_System SHALL generate reports in Excel format
5. WHEN a certificate expires THEN the Meeting_Monitoring_System SHALL update the certificate status and notify the certificate holder

### Requirement 11: 员工档案管理

**User Story:** As a 系统管理员, I want to 管理员工档案信息, so that 员工信息可以被准确记录和查询。

#### Acceptance Criteria

1. WHEN an administrator creates an employee record THEN the User_Management_Module SHALL store basic information, organization information, and education information
2. WHEN querying employees THEN the User_Management_Module SHALL support search by name, department, and position
3. WHEN displaying the organization directory THEN the User_Management_Module SHALL show employees in a tree structure by department
4. WHEN an employee's information is updated THEN the User_Management_Module SHALL maintain an audit trail of changes
5. WHEN importing employee data in batch THEN the User_Management_Module SHALL validate data format and report any errors

### Requirement 12: 第三方企业与人员管理

**User Story:** As a 系统管理员, I want to 管理第三方合作企业和人员信息, so that 外部合作单位可以被有效管理。

#### Acceptance Criteria

1. WHEN an administrator creates a third-party company record THEN the Meeting_Monitoring_System SHALL store company information including name, credit code, and contact details
2. WHEN an administrator creates a third-party personnel record THEN the Meeting_Monitoring_System SHALL associate the person with their company and position
3. WHEN querying third-party information THEN the Meeting_Monitoring_System SHALL support filtering by company, position, and name
4. WHEN importing third-party data in batch THEN the Meeting_Monitoring_System SHALL validate data format and report any errors
5. WHEN exporting third-party data THEN the Meeting_Monitoring_System SHALL generate reports in Excel format

### Requirement 13: 首页统计仪表板

**User Story:** As a 管理层, I want to 在首页查看企业运营统计数据, so that 我可以快速了解整体运营情况。

#### Acceptance Criteria

1. WHEN the dashboard is loaded THEN the Meeting_Monitoring_System SHALL display personnel statistics including total count, department distribution, and trends
2. WHEN the dashboard is loaded THEN the Meeting_Monitoring_System SHALL display meeting room usage statistics including utilization rate and booking frequency
3. WHEN the dashboard is loaded THEN the Meeting_Monitoring_System SHALL display training execution statistics including completion rate and attendance
4. WHEN a user selects a time dimension (year/month/day) THEN the Meeting_Monitoring_System SHALL refresh all statistics for the selected period within 3 seconds
5. WHEN displaying charts THEN the Meeting_Monitoring_System SHALL render bar charts, pie charts, and line charts based on data type

### Requirement 14: 系统配置管理

**User Story:** As a 系统管理员, I want to 配置系统基础数据, so that 系统可以按照企业需求运行。

#### Acceptance Criteria

1. WHEN an administrator manages organization structure THEN the User_Management_Module SHALL support creating, updating, and deleting departments in a tree structure
2. WHEN an administrator manages dictionary data THEN the Meeting_Monitoring_System SHALL support creating dictionary types and dictionary items
3. WHEN an administrator manages menus THEN the Meeting_Monitoring_System SHALL support configuring menu structure, icons, and access permissions
4. WHEN an administrator manages regions THEN the Meeting_Monitoring_System SHALL support province/city/district hierarchy management
5. WHEN system configuration is changed THEN the Meeting_Monitoring_System SHALL log the change with operator and timestamp

### Requirement 15: 日志与系统监控

**User Story:** As a 系统管理员, I want to 查看系统日志和监控系统状态, so that 我可以进行问题排查和系统维护。

#### Acceptance Criteria

1. WHEN a user performs an operation THEN the Meeting_Monitoring_System SHALL log the operation with operator, time, module, action type, and result
2. WHEN querying operation logs THEN the Meeting_Monitoring_System SHALL support filtering by operator, time range, module, and action type
3. WHEN the system encounters an error THEN the Meeting_Monitoring_System SHALL log the error with level, module, message, and stack trace
4. WHEN an administrator views online users THEN the Meeting_Monitoring_System SHALL display user list with login time, last activity, and IP address
5. WHEN an administrator monitors cache status THEN the Meeting_Monitoring_System SHALL display cache type, key count, memory usage, and hit rate

### Requirement 16: 文件管理

**User Story:** As a 普通员工, I want to 上传和管理文件, so that 会议资料和培训素材可以被存储和共享。

#### Acceptance Criteria

1. WHEN a user uploads a file THEN the Meeting_Monitoring_System SHALL store the file in Supabase Storage with metadata including name, type, size, and upload time
2. WHEN a user previews a file THEN the Meeting_Monitoring_System SHALL render the file content for supported formats (PDF, images)
3. WHEN a user downloads a file THEN the Meeting_Monitoring_System SHALL generate a secure download URL with expiration
4. WHEN querying files THEN the Meeting_Monitoring_System SHALL support filtering by category, type, and upload date
5. IF a file exceeds the size limit (50MB) THEN the Meeting_Monitoring_System SHALL reject the upload and display an error message

### Requirement 17: 数据序列化与API响应

**User Story:** As a 开发者, I want to 通过RESTful API与系统交互, so that 前端应用可以获取和提交数据。

#### Acceptance Criteria

1. WHEN the API receives a request THEN the Meeting_Monitoring_System SHALL validate the request parameters and return appropriate error messages for invalid inputs
2. WHEN the API returns data THEN the Meeting_Monitoring_System SHALL serialize the response in JSON format with consistent structure
3. WHEN parsing API request body THEN the Meeting_Monitoring_System SHALL deserialize JSON data and validate against the expected schema
4. WHEN an API error occurs THEN the Meeting_Monitoring_System SHALL return a standardized error response with error code and message
5. WHEN the API processes a request THEN the Meeting_Monitoring_System SHALL include request ID in the response for traceability
