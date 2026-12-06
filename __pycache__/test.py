def display_menu():
    print("""
+--------------------[메뉴]--------------------+
| 1. 아메리카노 / 1000원   2. 에스프레소 / 1000원 |
| 3. 카페라떼 / 1500원     4. 바닐라라떼 / 1500원 |
| 5. 카페모카 / 2000원     6. 달고나라떼 / 2500원 |
| 7. 주문다시(reset)       8. 주문종료(exit)     |
+----------------------------------------------+
""")


def select_menu():
    total_price = 0
    
    while True:
        try:
            menu = int(input("메뉴를 선택하시오=> "))
        except ValueError:
            print("숫자로 입력해주세요.")
            continue

        if 1 <= menu <= 6:
            if menu == 1:
                print("아메리카노를 선택하셨습니다. (1000원)")
                total_price += 1000
            elif menu == 2:
                print("에스프레소를 선택하셨습니다. (1000원)")
                total_price += 1000
            elif menu == 3:
                print("카페라떼를 선택하셨습니다. (1500원)")
                total_price += 1500
            elif menu == 4:
                print("바닐라라떼를 선택하셨습니다. (1500원)")
                total_price += 1500
            elif menu == 5:
                print("카페모카를 선택하셨습니다. (2000원)")
                total_price += 2000
            elif menu == 6:
                print("달고나라떼를 선택하셨습니다. (2500원)")
                total_price += 2500

            while True:
                confirm = input("추가로 주문하시겠습니까? (y/n): ").strip().lower()
                if confirm == 'y':
                    break
                elif confirm == 'n':
                    print(f"\n[주문 확인] 총 주문 금액은 {total_price}원 입니다.")
                    return total_price, False
                else:
                    print("잘못 입력하셨습니다. y 또는 n을 입력해 주세요.")

        elif menu == 7:
            print("\n주문을 초기화합니다.")
            return 0, True
        elif menu == 8:
            return 0, False
        else:
            print("주문번호를 잘못 입력하였습니다. 다시 입력해주세요.")


def process_payment(total_price, current_balance=0):
    money = current_balance
    
    while money < total_price:
        needed = total_price - money
        print(f"현재 투입된 금액: {money}원 / 필요 금액: {total_price}원 (부족한 금액: {needed}원)")
        try:
            add_money = int(input("금액을 입력하시오=> "))
            if add_money <= 0:
                print("양수의 금액을 입력해주세요.")
                continue
            money += add_money
        except ValueError:
            print("올바른 금액(숫자)을 입력해주세요.")

    change = money - total_price
    print(f"\n결제가 완료되었습니다. 남은 잔돈은 {change}원 입니다.")
    return change


def main():
    print("********** 전주대 카페 관리 프로그램 **********")
    balance = 0  

    while True:
        display_menu()
        
        total_price, is_reset = select_menu()

        if is_reset:
            continue

        if total_price == 0:
            break

        balance = process_payment(total_price, balance)
        break

    print(f"\n남은 금액은 {balance}원입니다. 이용해주셔서 감사합니다.")


if __name__ == '__main__':
    main()