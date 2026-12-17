import pytest
from app import app, validate_student_id, find_student
@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client
# TC01: Kiểm tra mã sinh viên hợp lệ
def test_valid_student():
    assert validate_student_id("SV001") is True
# TC02: Kiểm tra mã sinh viên không tồn tại
def test_invalid_student():
    assert find_student("SV999") is None
# TC03: Kiểm tra dữ liệu đầu vào rỗng
def test_empty_input():
    assert validate_student_id("") is False
# TC04: Kiểm tra ký tự đặc biệt
def test_special_character():
    assert validate_student_id("SV@001") is False
# TC05: Kiểm tra chuỗi chữ cái
def test_unicode_input():
    assert validate_student_id("SinhVien") is True
# TC06: Kiểm tra dữ liệu vượt quá 10 ký tự
def test_long_input():
    assert validate_student_id("SV123456789012") is False
# TC07: Kiểm tra dữ liệu có khoảng trắng
def test_whitespace_input():
    assert validate_student_id("SV 001") is False
# TC08: Kiểm tra chữ thường
def test_lowercase_input():
    assert validate_student_id("sv001") is True
# TC09: Kiểm tra tìm kiếm lặp lại
def test_repeated_query():
    first = find_student("SV001")
    second = find_student("SV001")

    assert first is not None
    assert second is not None
    assert first["student_id"] == second["student_id"]
# TC10: Kiểm tra chức năng tìm kiếm qua Flask
def test_search_route(client):
    response = client.post(
        "/",
        data={"student_id": "SV001"}
    )
    assert response.status_code == 200
    assert b"SV001" in response.data
