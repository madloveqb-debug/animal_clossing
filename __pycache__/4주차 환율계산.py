# main.py
from exchange import usd_to_krw, krw_to_usd

# 1. 100달러는 몇 원일까?
usd_amount = 100
krw_result = usd_to_krw(usd_amount)
print(f"{usd_amount} 달러 = {krw_result:,} 원")

# 2. 500,000원은 몇 달러일까?
krw_amount = 500000
usd_result = krw_to_usd(krw_amount)
print(f"{krw_amount:,} 원 = {usd_result:.2f} 달러")