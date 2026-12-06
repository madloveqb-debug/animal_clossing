import os
import re
import csv

# 1. 로그 데이터 정의
log_data = """
===================================================================
[시스템 접속 및 거래 로그 리포트]
생성 일시: 2026-10-27 14:32:05
작성자: 관리자 (admin_tech@example-corp.co.kr)
===================================================================

1. 회원가입 및 고객 문의 내역
-------------------------------------------------------------------
- 김철수 (팀장) / 이메일: chulsoo.kim@service.net / 연락처: 010-1234-5678
- Lee Min-ho / Email: minho.lee99@gmail.com / Phone: +82-10-9876-5432
- 박영희 (고객) / 이메일: yh_park@company.or.kr / 연락처: 02-555-0199 / 직통: 070-7711-2233
- 무명 사용자 문의 / 이메일 입력 오류: invalid_email@net (미승인 domain)

2. 서버 접속 로그 (Server Traffic Log)
-------------------------------------------------------------------
[2026/09/15 08:12:01] GET /index.html 200 - IP: 192.168.0.15 - User: admin
[2026/09/15 09:43:22] POST /api/v1/login 401 - IP: 10.0.12.254 - User: guest
[2026.10.01 11:05:00] GET /products/item?id=99 200 - IP: 172.16.254.1 - User: user01
[2026.10.12 18:22:40] ERROR /admin/config 403 - IP: 256.300.0.1 (잘못된 IP)

3. 결제 및 가격 정보 (Payment & Pricing)
-------------------------------------------------------------------
- 서버 이용료 기본형: 15,000원 / 월 (할인가 10,000원)
- 엔터프라이즈 플랜: 1,250,000원 / 년 (할인가 1,000,000원)
- 결제 완료 건: 주문번호 #ORD-20261027-8841 (금액: 350,000원)

4. 웹 리소스 및 소셜 미디어 (URLs & Hashtags)
-------------------------------------------------------------------
- 개발 문서 안내: https://developer.example.com/docs/regex-v2
- 참고 블로그: http://blog.coding-practice.org/posts/102?category=python
- 테스트 웹사이트: https://test-site.co.kr:8080/main
- 관련 태그: #파이썬 #정규표현식 #Regex_2026 #DataExtraction #개발자_일상
"""

# 2. 정규표현식으로 데이터 추출하기
email_pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
emails = email_pattern.findall(log_data)

phone_pattern = re.compile(r'(?:\+?\d{1,3}-)?\d{2,3}-\d{3,4}-\d{4}')
phones = phone_pattern.findall(log_data)

# 3. 새 폴더 및 CSV 파일로 저장하기
os.makedirs("extracted_results", exist_ok=True)

with open("extracted_results/result_table.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["구분", "추출된 값"])
    
    for email in emails:
        writer.writerow(["이메일", email])
    for phone in phones:
        writer.writerow(["전화번호", phone])

print("데이터 추출 및 CSV 파일 저장 완료!")