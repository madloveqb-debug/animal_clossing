class Member:
    def __init__(self, id, name, age, phone, region, gender, email):
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
        self.region = region
        self.gender = gender
        self.email = email

    def __str__(self):
        return f"{self.name} ({self.age}세, {self.gender}) | {self.phone} | {self.region} | {self.email}"


class MemberManage:
    def __init__(self):
        self.members = {}

    def addMember(self, member):
        self.members[member.id] = member

    def removeMember(self, id):
        if id in self.members:
            del self.members[id]
            print(f"ID: {id} 회원이 삭제되었습니다.")
        else:
            print(f"ID: {id}인 회원정보는 존재하지 않습니다.")

    def printMember(self, id):
        if id in self.members:
            print("=== 시코르 회원정보 ===")
            print(f"ID: {id}, 정보: {self.members[id]}")
        else:
            print(f"ID: {id}인 회원정보는 존재하지 않습니다.")

    def printMembers(self):
        print("=== 시코르 전체회원 ===")
        for id in self.members.keys():
            print(f"ID: {id}, 정보: {self.members[id]}")


# 실행 테스트
mm = MemberManage()

# 회원 추가 (방법 1)
m1 = Member('CH001', '김서연', 26, '010-2341-5678', '서울시 강남구', '여성', 'seoyeon@chicor.com')
mm.addMember(m1)

# 회원 추가 (방법 2)
mm.addMember(Member('CH002', '박지훈', 31, '010-8765-4321', '서울시 서초구', '남성', 'jihoon@chicor.com'))
mm.addMember(Member('CH003', '이하은', 23, '010-5512-9988', '전주시 완산구', '여성', 'haeun@chicor.com'))

# 개별 회원 정보 출력
mm.printMember('CH001')

# 전체 회원 정보 출력
mm.printMembers()

# 회원 삭제 후 재출력
mm.removeMember('CH002')
mm.printMembers()