import requests
import pandas as pd

url = 'https://www.twse.com.tw/exchangeReport/MI_INDEX?response=json&date=20210218&type=ALLBUT0999'
datas = requests.get(url, timeout=15).json()

if 'fields9' in datas and 'data9' in datas:
    fields, lines = datas['fields9'], datas['data9']
elif 'tables' in datas:
    # 尋找含「證券代號」的表格（通常為個股/ETF 收盤行情表）
    target = next(
        (t for t in datas['tables'] if t.get('fields') and '證券代號' in t['fields'][0]),
        datas['tables'][-1],
    )
    fields, lines = target['fields'], target['data']
else:
    raise KeyError(f"Unexpected response keys: {list(datas.keys())}, stat={datas.get('stat')}")

df = pd.DataFrame(lines, columns=fields).set_index(fields[0])
if '0051' in df.index:
    print(df.loc['0051'])

# 成交股數轉數值（避免 chained assignment 警告）
vol_col = fields[3]
df[vol_col] = pd.to_numeric(df[vol_col].astype(str).str.replace(',', '', regex=False), errors='coerce')
df_over10 = df.iloc[:20]
df_over10 = df_over10[df_over10[vol_col] > 10]
print(df_over10)

