"""
API v1 路由汇总
"""
from fastapi import APIRouter

from app.api.v1 import auth, users, meeting_rooms, reservations, cameras
from app.api.v1 import monitoring, violations, training, certificates
from app.api.v1 import employees, third_party, statistics, system, files

api_router = APIRouter()

# 认证相关
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(users.router, prefix="/users", tags=["用户管理"])

# 会议室相关
api_router.include_router(meeting_rooms.router, prefix="/meeting-rooms", tags=["会议室管理"])
api_router.include_router(reservations.router, prefix="/reservations", tags=["会议预定"])

# 监控相关
api_router.include_router(cameras.router, prefix="/cameras", tags=["摄像头管理"])
api_router.include_router(monitoring.router, prefix="/monitoring", tags=["实时监控"])
api_router.include_router(violations.router, prefix="/violations", tags=["违规事件"])

# 培训相关
api_router.include_router(training.router, prefix="/training", tags=["培训管理"])

# 人员相关
api_router.include_router(employees.router, prefix="/employees", tags=["员工档案"])
api_router.include_router(certificates.router, prefix="/certificates", tags=["证书管理"])
api_router.include_router(third_party.router, prefix="/third-party", tags=["第三方管理"])

# 系统相关
api_router.include_router(statistics.router, prefix="/statistics", tags=["统计分析"])
api_router.include_router(system.router, prefix="/system", tags=["系统管理"])
api_router.include_router(files.router, prefix="/files", tags=["文件管理"])
