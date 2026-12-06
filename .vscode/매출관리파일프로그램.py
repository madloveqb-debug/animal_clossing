def manage_sales():
    date = input("매출날짜를 입력하시오(YY-MM-DD): ")
    amount = input("매출액을 입력하시오: ")
    
    with open("sales.txt", "a", encoding="utf-8") as f:
        f.write(f"{date} {amount}\n")
    
    print("-> sales.txt에 기록되었습니다.")
    
    total_sales = 0
    count = 0
    
    with open("sales.txt", "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                sales_val = int(parts[1])
                total_sales += sales_val
                count += 1
                
    if count > 0:
        avg_sales = total_sales / count
    else:
        avg_sales = 0.0
        
    with open("summary.txt", "w", encoding="utf-8") as f:
        f.write(f"총매출 = {total_sales}\n")
        f.write(f"일일 평균매출 = {avg_sales}\n")
        
    print("-> summary.txt에 결산이 완료되었습니다.")

if __name__ == "__main__":
    manage_sales()