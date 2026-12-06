import json
import os

# 수강생 정보를 저장할 DB
students = []
DATA_FILE = "students_data.json"


def add_student(student_id, name, major, enrolled_courses=None):
    """새로운 수강생을 등록합니다."""
    if enrolled_courses is None:
        enrolled_courses = []
        
    for s in students:
        if s['id'] == student_id:
            print(f"[오류] 학번 '{student_id}'는 이미 등록된 학생입니다.")
            return False
            
    student = {
        'id': student_id,
        'name': name,
        'major': major,
        'courses': enrolled_courses
    }
    # 콤마로 구분된 문자열을 리스트로 변환
    students.append(student)
    print(f"[성공] 수강생 등록 완료: {name} (학번: {student_id}, 전공: {major})")
    return True

def get_students():
    """수강생 목록을 반환합니다."""
    return students

def print_students():
    """등록된 모든 수강생을 화면에 출력합니다."""
    print("\n--- [ 수강생 목록 ] ---")
    if not students:
        print("등록된 수강생이 없습니다.")
        return
    for s in students:
        courses_str = ", ".join(s['courses']) if s['courses'] else "수강과목 없음"
        print(f" - [{s['id']}] {s['name']} | 전공: {s['major']} | 수강과목: [{courses_str}]")

# ==========================================
# [도전 과제] 파일 관리 (저장 및 읽기 기능)
# ==========================================

def save_students_to_file(filepath=DATA_FILE):
    """수강생 목록을 JSON 파일로 저장합니다."""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(students, f, ensure_ascii=False, indent=4)
        print(f"[파일 저장 성공] '{filepath}'에 수강생 데이터가 저장되었습니다.")
    except Exception as e:
        print(f"[파일 저장 실패] 오류 발생: {e}")

def load_students_from_file(filepath=DATA_FILE):
    """JSON 파일로부터 수강생 목록을 읽어옵니다."""
    global students
    if not os.path.exists(filepath):
        print(f"[안내] 저장된 파일 '{filepath}'가 없습니다. 새 데이터를 사용합니다.")
        return
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            students = json.load(f)
        print(f"[파일 로드 성공] '{filepath}'에서 수강생 데이터를 성공적으로 불러왔습니다.")
    except Exception as e:
        print(f"[파일 로드 실패] 오류 발생: {e}")