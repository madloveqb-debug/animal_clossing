def manage_sales():
    date = input("매출날짜를 입력하시오(YY-MM-DD): ")
    amount = input("매출액을 입력하시오: ")

    try:
        # 1. 파일 기록 및 읽기 핵심 로직
        with open("sales.txt", "a", encoding="utf-8") as f:
            f.write(f"{date} {amount}\n")
        
        print("-> sales.txt에 기록되었습니다.")

        total_sales = 0
        count = 0

        with open("sales.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) == 2:
                    try:
                        sales_val = int(parts[1])
                        total_sales += sales_val
                        count += 1
                    except ValueError:
                        print(f"-> [오류 무시] 잘못된 매출액 데이터가 포함되어 있어 건너뜁니다: {parts[1]}")

        # 2. 평균 계산 (0으로 나누기 예외처리)
        try:
            avg_sales = total_sales / count
        except ZeroDivisionError:
            avg_sales = 0.0
            print("-> [안내] 유효한 매출 데이터가 한 건도 없어 평균을 0.0으로 처리합니다.")

        # 3. summary.txt 파일 작성
        with open("summary.txt", "w", encoding="utf-8") as f:
            f.write(f"총매출 = {total_sales}\n")
            f.write(f"일일 평균매출 = {avg_sales}\n")
        
        print("-> summary.txt에 결산이 완료되었습니다.")

    except Exception as e:
        # 혹시라도 예상치 못한 다른 에러가 발생했을 때 잡아주는 최종 안전망
        print(f"-> [예상치 못한 오류 발생]: {e}")

    finally:
        # ✨ 에러 발생 여부와 상관없이 무조건 실행되는 마무리 구문!
        print("-> [시스템 종료] 매출 관리 및 정산 프로세스가 최종 완료되었습니다.")

if __name__ == "__main__":
    manage_sales()