from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "JS101",
        "name": "JavaScript Basic",
        "level": "beginner",
        "price": 1800000
    }
]

# API kiểm tra hệ thống
@app.get("/health")
def health():
    return {
        "message": "API is running"
    }

# API lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return courses

# API xem chi tiết khóa học
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    if course_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="course_id must be greater than 0"
        )

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )
# Tạo endpoint GET /health để kiểm tra API.
# Tạo endpoint GET /courses để lấy toàn bộ danh sách khóa học.
# Tạo endpoint GET /courses/{course_id} để xem chi tiết khóa học.
# Kiểm tra course_id phải lớn hơn 0.
# Trả về lỗi 404 nếu không tìm thấy khóa học.
