# 과목 정보를 저장할 데이터베이스(리스트)
courses = []

def add_course(course_code, course_name, credit):
    """새로운 과목을 등록합니다."""
    for c in courses:
        if c['code'] == course_code:
            print(f"[오류] 과목 코드 '{course_code}'가 이미 존재합니다.")
            return False
    
    course = {
        'code': course_code,
        'name': course_name,
        'credit': credit
    }
    courses.append(course)
    print(f"[성공] 과목 등록 완료: {course_name} ({course_code}, {credit}학점)")
    return True

def get_courses():
    """등록된 과목 목록을 반환합니다."""
    return courses

def print_courses():
    """등록된 모든 과목을 화면에 출력합니다."""
    print("\n--- [ 과목 목록 ] ---")
    if not courses:
        print("등록된 과목이 없습니다.")
        return
    for c in courses:
        print(f" - [{c['code']}] {c['name']} ({c['credit']}학점)")