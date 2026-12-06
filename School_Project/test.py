import school

if __name__ == '__main__':
    print("========================================")
    print("      수업 및 수강생 관리 시스템 테스트")
    print("========================================\n")

    # 1. 이전 저장 데이터 불러오기 (도전과제 기능 검증)
    print("1. 파일 데이터 로드 시도")
    school.load_students_from_file()

    # 2. 과목 등록 및 조회
    print("\n2. 과목 등록 테스트")
    school.add_course("AI101", "인공지능 개론", 3)
    school.add_course("PY201", "파이썬 프로그래밍", 3)
    school.print_courses()

    # 3. 수강생 등록 및 조회
    print("\n3. 수강생 등록 테스트")
    school.add_student("202612416", "강은정", "인공지능학과", ["인공지능 개론", "파이썬 프로그래밍"])
    school.add_student("202612417", "김영수", "컴퓨터공학과", ["파이썬 프로그래밍"])
    school.print_students()

    # 4. 수강생 목록 파일 저장 (도전과제 기능 검증)
    print("\n4. 수강생 목록 파일 저장 테스트")
    school.save_students_to_file()
    
    print("\n[테스트 완료]")