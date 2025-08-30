import yfinance as yf
import pandas as pd
from datetime import datetime

print("Enter a stock ticker: ")
stockToGet = input().upper()

dateToday = datetime.today()
sixMonthsAgo = dateToday - pd.DateOffset(months=6)
todayYFformattedString = dateToday.strftime("%Y-%m-%d")
sixMonthsAgoYFformattedString = sixMonthsAgo.strftime("%Y-%m-%d")

stockData = yf.download([stockToGet, "SPY"], interval="1wk", start=sixMonthsAgoYFformattedString, end=todayYFformattedString)

print(stockData)

print("\nSave? 1 - yes, else no")

ans = input()

if ans == "1":
    stockData.to_csv("out.csv", index=False)
    stockData.to_csv("out_unindexed.csv")
    print("Saved. Exiting program.")
else:
    print("Exiting program.")