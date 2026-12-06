class MenuItem:
    """개별 음료/케이크 메뉴 정보를 표현하는 클래스"""
    def __init__(self, name, price, is_ice=None):
        self.name = name
        self.price = price
        self.is_ice = is_ice  # True: ICE, False: HOT, None: 디저트/케이크

    def __str__(self):
        """메뉴 정보를 문자열로 반환"""
        opt = " [ICE]" if self.is_ice is True else " [HOT]" if self.is_ice is False else ""
        return f"{self.name}{opt} - {self.price:,}원"

    def __add__(self, other):
        """두 메뉴 객체의 가격 합산"""
        return self.price + (other.price if isinstance(other, MenuItem) else other)


class Order:
    """장바구니 메뉴를 담고 총액 및 영수증을 출력하는 클래스"""
    def __init__(self, cafe_name="BILLY ANGEL"):
        self.cafe_name = cafe_name
        self.items = []

    def add_item(self, menu_item):
        """장바구니에 메뉴 객체 추가"""
        self.items.append(menu_item)

    def get_total_price(self):
        """장바구니 전체 금액 합산"""
        return sum(item.price for item in self.items)

    def print_receipt(self):
        """주문 내역 및 총 결제 금액 출력"""
        print(f"=== {self.cafe_name} 영수증 ===")
        for item in self.items:
            print(f"- {item}")
        print(f"총 결제금액: {self.get_total_price():,}원")


# 실행 테스트
order = Order("빌리엔젤(BILLY ANGEL)")
order.add_item(MenuItem("당근케이크", 7500))
order.add_item(MenuItem("레드벨벳 크레이프", 8000))
order.add_item(MenuItem("아메리카노", 4800, is_ice=True))
order.print_receipt()