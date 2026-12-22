# Python_Ex

Replit Python 教材遷移彙整庫（`jypan-ccu/Python_Ex`），各範例各自放在獨立子資料夾中。

## 執行環境建議

- **Turtle / GUI 視窗範例**：建議在 Windows 本機執行（`python main.py`），視窗顯示最穩定。
- **純文字 / 資料處理範例**：可在本機或 GitHub Codespaces 終端機執行。
- **已知相容性調整**：
  - `turtle` 使用 `0~255` RGB 時需設定 `colormode(255)`。
  - 舊版 `pandas-datareader` 的 `yahoo` 資料源已失效，改用 `yfinance` 搭配 `mplfinance`。

## 範例索引

| 目錄 | 類型 | 備註 |
| --- | --- | --- |
| `331DrawFireworks/` | Turtle | RGB 需注意 `colormode(255)` |
| `332SunFlower/` | Turtle | 本機執行 |
| `333Draw5Star/` | Turtle | 本機執行 |
| `334DrawHawkFromPhoto/` | Turtle / 影像 | 本機執行 |
| `531DrawPython/` | Turtle | 本機執行 |
| `532Polygon/` | Turtle | 輸入需用逗號分隔 3 個數值（如 `4, 40, 1000`） |
| `533Triangle/` | Turtle | 本機執行 |
| `534DrawTree/` | Turtle | 本機執行 |
| `535PySimpleGUI-and-Turtle-Demo/` | GUI / Turtle | 本機執行 |
| `611ReadBookOrder/` | 資料處理 | 含 `NOT_WORK` 標記，待確認 |
| `612Pandasreadstock/` | 資料分析 / 爬蟲 | 證交所 JSON 結構需留意相容性 |
| `613PandaReaderAndMplfinance/` | 金融繪圖 | 改用 `yfinance` 抓資料並清 `NaN` |
| `IPython-Example/` | Notebook / 互動 | 建議於 Jupyter / 互動環境查看 |
| `PandasSQLPM25/` | 資料分析 / SQL | 含 `NOT_WORK` 標記，待確認 |
| `PySimpleGUItest/` | GUI | 本機執行 |
| `SakuraTrees/` | Turtle | 曾含 `.replit` 設定檔 |
| `StarkSpitefulTelevision/` | 腳本 | 視內容於本機或終端機執行 |
| `hanoi/` | 演算法 / 終端機 | 可於本機或 Codespaces 執行 |
