import os
import re

# 1. 로그 데이터 정의
log_data = """
작성자: 관리자 (admin_tech@example-corp.co.kr)
- 김철수 / 이메일: chulsoo.kim@service.net / 연락처: 010-1234-5678
- Lee Min-ho / Email: minho.lee99@gmail.com
- 박영희 / 이메일: yh_park@company.or.kr
"""

# 2. 정규표현식으로 이메일 추출하기 (이 부분이 꼭 있어야 합니다!)
email_pattern = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')
emails = email_pattern.findall(log_data)

# 3. 새 폴더 만들고 파일로 저장하기
os.makedirs("extracted_results", exist_ok=True)

with open("extracted_results/emails.txt", "w", encoding="utf-8") as f:
    for email in emails:
        f.write(email + "\n")

print("이메일 추출 및 파일 저장 완료!")

import os

# 'extracted_results'라는 이름의 새 폴더 생성 (이미 있으면 생성 생략)
os.makedirs("extracted_results", exist_ok=True)

# 폴더 안에 텍스트 파일로 결과 쓰기
with open("extracted_results/emails.txt", "w", encoding="utf-8") as f:
    for email in emails:
        f.write(email + "\n")