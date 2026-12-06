class Member:
    """개별 회원 정보를 저장하고 출력하는 클래스 (단일 책임의 원칙 적용)"""
    def __init__(self, member_id, name, age, phone, region, gender, email):
        self.member_id = member_id  # 회원 고유 ID
        self.name = name            # 이름
        self.age = age              # 나이
        self.phone = phone          # 전화번호
        self.region = region        # 거주지역 (시/구)
        self.gender = gender        # 성별
        self.email = email          # 이메일 주소

    def show_info(self):
        """회원 1명의 상세 정보를 포맷에 맞춰 출력"""
        print(f"[{self.member_id}] 이름: {self.name} | 나이: {self.age}세 | 성별: {self.gender} | "
              f"연락처: {self.phone} | 거주지: {self.region} | 이메일: {self.email}")


class MemberManage:
    """시코르 매장 전체 회원을 추가, 삭제, 조회하는 관리 클래스"""
    def __init__(self, store_name="시코르(CHICOR)"):
        self.store_name = store_name
        self.members = {}  # {member_id: Member 객체} 형태로 저장

    def addMember(self, member):
        """새로운 회원 객체를 등록"""
        if member.member_id in self.members:
            print(f"[안내] 이미 존재하는 회원 ID({member.member_id})입니다.")
        else:
            self.members[member.member_id] = member
            print(f"[등록 완료] {self.store_name} 회원 '{member.name}'님이 등록되었습니다.")

    def removeMember(self, member_id):
        """회원 ID를 기준으로 회원 삭제"""
        if member_id in self.members:
            removed_member = self.members.pop(member_id)
            print(f"[삭제 완료] '{removed_member.name}'({member_id})님의 회원 정보가 삭제되었습니다.")
        else:
            print(f"[오류] ID '{member_id}'에 해당하는 회원을 찾을 수 없습니다.")

    def printMember(self, member_id):
        """특정 회원 1명의 정보 검색 및 출력"""
        print(f"\n--- 🔍 {self.store_name} 개별 회원 조회 ({member_id}) ---")
        if member_id in self.members:
            self.members[member_id].show_info()
        else:
            print(f"[안내] ID '{member_id}' 회원이 존재하지 않습니다.")

    def printMembers(self):
        """등록된 전체 회원 목록 출력"""
        print(f"\n================ 💄 {self.store_name} 전체 회원 목록 (총 {len(self.members)}명) ================")
        if not self.members:
            print("현재 등록된 회원이 없습니다.")
        else:
            for member in self.members.values():
                member.show_info()
        print("=" * 82)


# ==========================================
# 프로그램 실행 및 가상 회원 데이터 테스트
# ==========================================
if __name__ == "__main__":
    # 1. 시코르 매장 회원관리 객체 생성
    chicor_manager = MemberManage("시코르(CHICOR) 강남역점")

    # 2. 가상의 회원 객체 생성 (ID, 이름, 나이, 전화번호, 거주지역(구까지), 성별, 이메일)
    m1 = Member("CH001", "김서연", 26, "010-2341-5678", "서울특별시 강남구", "여성", "seoyeon.kim@example.com")
    m2 = Member("CH002", "박지훈", 31, "010-8765-4321", "서울특별시 서초구", "남성", "jihoon.park@example.com")
    m3 = Member("CH003", "이하은", 23, "010-5512-9988", "전북특별자치도 전주시 완산구", "여성", "haeun.lee@example.com")
    m4 = Member("CH004", "최민준", 29, "010-3344-7788", "경기도 성남시 분당구", "남성", "minjun.choi@example.com")
    m5 = Member("CH005", "정유진", 34, "010-9123-4567", "서울특별시 송파구", "여성", "yujin.jung@example.com")

    # 3. 회원 추가 (addMember)
    chicor_manager.addMember(m1)
    chicor_manager.addMember(m2)
    chicor_manager.addMember(m3)
    chicor_manager.addMember(m4)
    chicor_manager.addMember(m5)

    # 4. 전체 회원 정보 출력 (printMembers)
    chicor_manager.printMembers()

    # 5. 특정 회원 정보 조회 (printMember)
    chicor_manager.printMember("CH003")

    # 6. 회원 삭제 후 전체 목록 재확인 (removeMember)
    print()
    chicor_manager.removeMember("CH002")
    chicor_manager.printMembers()