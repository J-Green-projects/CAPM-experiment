import pandas as pd
import yfinance as yf
import numpy as np

stockData = pd.read_csv("out.csv")

# Data cleaning: Cols are labeled incorrectly as "Close, Close.1, High, High.1" etc. with the corresponding ticker as the element on the first row.

stockName = stockData['Close'][0] # figure out stock name without user input. User has already told the program what they want in stockDownloader.py. Don't make them repeat themselves.

colDict = {} # change each column title to be descriptive of the ticker it represents.
for col in stockData.columns:
    if col[-2:] == ".1":
        newCol = col[:-2] + " " + stockData[col][0]
    else:
        newCol = col + " " + stockData[col][0]
    colDict.update({col: newCol})

stockData = stockData.rename(columns=colDict)

stockData = stockData.drop([0,0]) # remove row with names because it's no longer helpful.

stockData = stockData.reset_index(drop=True)

for col in stockData.columns: # str-to-int conversion, this is all pre-downloaded from YF and we've removed the name row we don't need to worry about bad values.
    stockData[col] = pd.to_numeric(stockData[col])

stockData["Returns " + stockName] = stockData["Close " + stockName].pct_change()
stockData["Returns SPY"] = stockData["Close SPY"].pct_change()

AAPL = np.array(stockData["Returns " + stockName][1:]) # ignore first value because it has nothing to change from
SPY = np.array(stockData["Returns SPY"][1:])

beta = np.cov(np.concatenate((SPY, AAPL)))/np.var(SPY)

RI = AAPL.mean()
RM = SPY.mean()

RF = 0.043 # the risk free rate was historically 4.3%, I do not particularly feel the need to download this.

alpha = RI - RF - (beta*(RM-RF))

print ("\nThe alpha of AAPL is " + str(round(alpha*100,2)) +"%, and the beta is " + str(round(beta, 2)) + "\n")