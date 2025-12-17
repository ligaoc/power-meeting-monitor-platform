"""
API属性测试
Property 12: API响应格式一致性
Property 13: 输入验证完整性
"""
import pytest
from hypothesis import given, strategies as st, settings as hyp_settings
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@hyp_settings(max_examples=50)
@given(
    endpoint=st.sampled_from(['/health', '/api/v1/meeting-rooms', '/api/v1/users'])
)
def test_api_response_format_consistency(endpoint):
    """
    Property 12: API响应格式一致性
    For any API response, the body SHALL be valid JSON with consistent structure.
    """
    response = client.get(endpoint)
    
    # 响应应该是有效的JSON
    data = response.json()
    
    # 检查响应结构
    if response.status_code == 200:
        # 成功响应或健康检查
        if endpoint == '/health':
            assert 'status' in data
        else:
            # API响应应有一致结构
            assert isinstance(data, dict)
    else:
        # 错误响应应有code和message
        if 'success' in data:
            assert data['success'] == False
            assert 'code' in data or 'message' in data


@hyp_settings(max_examples=30)
@given(
    invalid_name=st.one_of(st.none(), st.just(''), st.text(max_size=0)),
    invalid_capacity=st.one_of(st.none(), st.integers(max_value=0), st.just(-1))
)
def test_input_validation_completeness(invalid_name, invalid_capacity):
    """
    Property 13: 输入验证完整性
    For any invalid input, the system SHALL reject and return validation errors.
    """
    invalid_data = {
        "name": invalid_name,
        "code": "TEST",
        "location": "Test Location",
        "capacity": invalid_capacity
    }
    
    response = client.post('/api/v1/meeting-rooms', json=invalid_data)
    
    # 无效输入应该被拒绝
    assert response.status_code in [400, 401, 422]


def test_request_id_in_response():
    """测试响应中包含request_id"""
    response = client.get('/health')
    assert 'X-Request-ID' in response.headers
