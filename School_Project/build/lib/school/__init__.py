from .course import add_course, get_courses, print_courses
from .student import (
    add_student, 
    get_students, 
    print_students, 
    save_students_to_file, 
    load_students_from_file
)

# 패키지 버전 정보
__version__ = "1.0.0"

print("[school 패키지가 로드되었습니다.]")