import pandas as pd
url = 'https://zh.wikipedia.org/zh-tw/%E6%9A%A2%E9%8A%B7%E6%9B%B8%E5%88%97%E8%A1%A8'
df = pd.read_html(url)[0]
print(df)
df
