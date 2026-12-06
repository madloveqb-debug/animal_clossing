class Car:
    def __init__(self, color, length, position=0):
        self.color = color        # 색상 속성
        self.length = length      # 길이 속성
        self.position = position  # 위치 속성 (기본값 0)

    # 색상 변경 메서드
    def set_color(self, new_color):
        self.color = new_color
        print(f"자동차의 색상이 [{self.color}](으)로 변경되었습니다.")

    # 전방으로 이동하는 메서드 (moveward)
    def moveward(self, distance):
        self.position += distance
        print(f"전방으로 {distance}미터 이동했습니다. (현재 위치: {self.position}m)")

    # 후방으로 이동하는 메서드 (moveback)
    def moveback(self, distance):
        self.position -= distance #-=는 뺄셈 연산자.
        print(f"후방으로 {distance}미터 이동했습니다. (현재 위치: {self.position}m)")

    # 상태 출력 메서드
    def show_info(self):
        print(f"차량 정보 -> 색상: {self.color}, 길이: {self.length}, 위치: {self.position}m")


# 1. car1, car2 객체 생성 (car1: 'black', 400 / car2: 'red', 350)
car1 = Car('black', 400)
car2 = Car('red', 350)

print("--- 초기 객체 생성 상태 ---")
car1.show_info()#show_info()는 객체의 현재상태(색상,길이,위치)를 한눈에 쉽게 확인하는 사용자 정의 메서드.
car2.show_info()

print("\n--- 색상 변경 ---")
# car1과 car2 객체의 color 속성을 원하는 색상으로 변경 (메서드 활용)
car1.set_color('silver')
car2.set_color('blue')

print("\n--- 전후로 움직이기 (위치 변경) ---")
# car1은 전방으로 100미터 이동 (moveward)
car1.moveward(100)

# car2는 후방으로 50미터 이동 (moveback)
car2.moveback(50)

print("\n--- 최종 객체 상태 ---")
car1.show_info()
car2.show_info()