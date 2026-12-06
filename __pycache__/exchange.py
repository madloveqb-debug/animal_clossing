# exchange.py

# 달러($)를 원화(원)로 변환
def usd_to_krw(usd):
    rate = 1212  # 기준 환율 1212원
    return usd * rate

# 원화(원)를 달러($)로 변환
def krw_to_usd(krw):
    rate = 1212
    return krw / rate