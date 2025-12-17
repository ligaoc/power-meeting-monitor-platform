"""
Pytest配置和fixtures
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock

from app.main import app
from app.config import settings


@pytest.fixture
def client():
    """测试客户端"""
    return TestClient(app)


@pytest.fixture
def mock_db():
    """模拟数据库"""
    db = MagicMock()
    db.table.return_value.select.return_value.execute.return_value.data = []
    db.table.return_value.insert.return_value.execute.return_value.data = [{"id": "test-id"}]
    return db


@pytest.fixture
def auth_headers():
    """认证头"""
    return {"Authorization": "Bearer test-token"}


@pytest.fixture
def sample_meeting_room():
    """示例会议室数据"""
    return {
        "name": "会议室A",
        "code": "ROOM-A",
        "location": "1号楼3层",
        "capacity": 20
    }


@pytest.fixture
def sample_user():
    """示例用户数据"""
    return {
        "id": "user-123",
        "email": "test@example.com",
        "username": "testuser",
        "is_active": True,
        "roles": ["user"]
    }
