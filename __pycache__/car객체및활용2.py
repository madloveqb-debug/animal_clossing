class Car:
    def __init__(self, model, color, length, price, position=0):
        self.model = model        # 모델 속성 (예: 롤스로이스, 포르쉐)
        self.color = color        # 색상 속성
        self.length = length      # 길이 속성
        self.price = price        # 가격 속성 (구매 당시 가격)
        self.position = position  # 위치 속성 (기본값 0)

    # 색상 변경 메서드
    def set_color(self, new_color):
        self.color = new_color
        print(f"[{self.model}] 자동차의 색상이 [{self.color}](으)로 변경되었습니다.")

    # 전방으로 이동하는 메서드 (moveward)
    def moveward(self, distance):
        self.position += distance
        print(f"[{self.model}] 전방으로 {distance}미터 이동했습니다. (현재 위치: {self.position}m)")

    # 후방으로 이동하는 메서드 (moveback)
    def moveback(self, distance):
        self.position -= distance
        print(f"[{self.model}] 후방으로 {distance}미터 이동했습니다. (현재 위치: {self.position}m)")

    # 1년이 지난 후 가격 변동을 처리하는 메서드 (change_price)
    def change_price(self, depreciation_rate):
        # 감가율(%)을 적용하여 1년 뒤의 가격을 계산하고 갱신
        old_price = self.price
        self.price = int(self.price * (1 - depreciation_rate))
        print(f"⏰ [{self.model}] 1년 경과! 차량 가격이 변동되었습니다: {old_price:,}원 -> {self.price:,}원")

    # 상태 출력 메서드
    def show_info(self):
        print(f"차량 정보 -> 모델: {self.model}, 색상: {self.color}, 길이: {self.length}cm, 가격: {self.price:,}원, 위치: {self.position}m")


# 1. car1, car2 객체 생성 
# (car1: 롤스로이스, 'black', 5200mm, 5억)
# (car2: 포르쉐, 'red', 4500mm, 3억)
car1 = Car('롤스로이스', 'black', 5200, 500000000)
car2 = Car('포르쉐', 'red', 4500, 300000000)

print("--- 초기 객체 생성 상태 ---")
car1.show_info() #show_info()는 자동차 객체가 현재 어떤 상태인지 확인토록 만든 사용자정의 메서드 함수
car2.show_info()

print("\n--- 색상 변경 ---")
car1.set_color('silver')
car2.set_color('blue')

print("\n--- 전후로 움직이기 (위치 변경) ---")
car1.moveward(100)
car2.moveback(50)

print("\n--- 1년 경과에 따른 가격 변동 (change_price 활용) ---")
# 롤스로이스는 감가율을 5% (0.05), 포르쉐는 10% (0.1)로 가정하여 가격 변동 메서드 호출
car1.change_price(0.05)
car2.change_price(0.10)

print("\n--- 최종 객체 상태 ---")
car1.show_info()
car2.show_info()

#change_price는 게임의 데미지가 떨어질때 이와 같은 것을 이용해서 데미지 차감을 이용한다.