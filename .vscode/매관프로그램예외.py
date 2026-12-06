def manage_sales():
    date = input("매출날짜를 입력하시오(YY-MM-DD): ")
    amount = input("매출액을 입력하시오: ")

    with open("sales.txt", "a", encoding="utf-8") as f:
        f.write(f"{date} {amount}\n")
        #a는 열기모드중 추가모드이며 이미 파일 존재하면 지우지않고 이어서 작성한다.
        #만약"w"를 쓰면 기존 파일이 존재하면 지우고 새로 작성한다.
        # encoding="utf-8"은 한글이 꺠지지 않도록 인코딩을 지칭한다. utf-8은 한글을 포함한 다양한 문자를 지원한다.
        #with~as 구문은 파일을 열고 작업을 수행한 후 자동으로 닫아주는 역할.
        #f는 파일 객체이며 write() 메서드를 사용해 파일에 데이터를 기록.
        #f는 파일에 기록하기 위한 연결통로(객체)
        #write()는 메서드를 사용하여 파일에 데이터를 기록하는 기능수행.
        #그래서 write()는 괄호안 f구문아래에 작성한 문자열을 파일에 기록.
    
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

    try:
        avg_sales = total_sales / count
    except ZeroDivisionError:
        avg_sales = 0.0
        print("-> [안내] 유효한 매출 데이터가 한 건도 없어 평균을 0.0으로 처리합니다.")

    with open("summary.txt", "w", encoding="utf-8") as f:
        f.write(f"총매출 = {total_sales}\n")
        f.write(f"일일 평균매출 = {avg_sales}\n")
    
    print("-> summary.txt에 결산이 완료되었습니다.")

if __name__ == "__main__":
    manage_sales()