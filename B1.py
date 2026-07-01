from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

app = FastAPI()

class CourseCreate(BaseModel):
    code: str = Field(..., min_length=4)
    name: str = Field(..., min_length=3)
    duration: int = Field(...,gt=0)
    fee: int = Field(...,ge=0)

@app.post("/courses")
async def create_course(course: CourseCreate):
    for i in courses:
        if i["code"] == str(course.code):
            raise HTTPException(status_code=409, detail="This code already exist!")
    new_course = {
    "id": len(courses) + 1,
        **course.model_dump()
    }

    courses.append(new_course)

    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }

@app.get("/courses")
async def show_courses():
    return {"message": "Get courses successfully", "data": courses}

@app.get("/courses/search_keyword")
async def find_for_keyword(keyword: str, min_fee: int, max_fee: int):
    find_course = []
    for course in courses:
        if (keyword.lower() in course["code"].lower() or keyword.lower() in course["name"].lower()) and min_fee <= course["fee"] <= max_fee :
            find_course.append(course)
    return {"message": "Tìm kiếm thành công", "data": find_course}
    
@app.get("/courses/{course_id}")
async def get_course(course_id: int):
    for course in courses:
        if course_id == course["id"]:
            return {"message": f"Lấy thông tin tại id {course_id} thành công", "data": course}

class CourseUpdate(BaseModel):
    code: str = Field(..., min_length=4)
    name: str = Field(..., min_length=3)
    duration: int = Field(...,gt=0)
    fee: int = Field(...,ge=0)

def not_found_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="Course not found")

@app.put("/courses/{course_id}")
async def update_course(course_id: int, course_update: CourseUpdate):
    course = not_found_id(course_id)

    course["code"] = course_update.code
    course["name"] = course_update.name
    course["duration"] = course_update.duration
    course["fee"] = course_update.fee

    return {
        "message": "Course updated successfully",
        "course": course
    }
            
@app.delete("/courses/{course_id}")
async def delete_course(course_id: int):
    course = not_found_id(course_id)
    courses.remove(course)

    return {
        "message": "Course deleted successfully"
    }