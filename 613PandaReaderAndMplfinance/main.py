import datetime as datetime
#import pandas_datareader as pdr    #install pandas-datareader
import yfinance as yf               # pip install yfinance（取代已失效的 pandas_datareader yahoo)
import mplfinance as mpf           #pip install mplfinance
# 參考 http://thebacksade.blogspot.com/2017/10/python-pandasdatareader.html
# 參考https://openwritings.net/pg/mplfinance/python-draw-candlestickohlc-using-new-mplfinance

start = datetime.datetime(2020,4,1)
#df_2330 = yf.DataReader('2330.TW', 'yahoo', start=start)

df_2330 = yf.download('2330.TW', start=start, auto_adjust=False, progress=False)
df_2330.columns = df_2330.columns.get_level_values(0) if getattr(df_2330.columns, 'nlevels', 1) > 1 else df_2330.columns

df_2330 = df_2330.dropna(subset=['Open', 'High', 'Low', 'Close'])

mpf.plot(df_2330, type='candle', style='charles',
            title='TSMC 2330.tw 台積電',
            ylabel='Price ($)',
            ylabel_lower='Shares \nTraded',
            volume=True, 
            mav=(3,6,9)
            )
