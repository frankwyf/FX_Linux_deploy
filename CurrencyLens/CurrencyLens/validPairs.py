import itertools
import yfinance as yf

# 常见货币代码列表
currencies = ["USD", "EUR", "JPY", "GBP", "AUD", "CNY"]

# 生成可能的货币对代码
possible_pairs = [f"{base}{quote}=X" for base, quote in itertools.product(currencies, currencies) if base != quote]

# 验证哪些代码是有效的
valid_pairs = []
for ticker in possible_pairs:
    try:
        data = yf.Ticker(ticker)
        if not data.history(period="1d").empty:
            valid_pairs.append(ticker)
            print(f"Valid: {ticker}")
    except:
        pass

print("Valid currency pairs:", valid_pairs)
