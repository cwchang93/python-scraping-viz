# Lesson 12｜財經資料實務

## 學習成果

- 能將日收盤價的 JSON 整理成日期、代號、價格三欄。
- 能按代號與日期排序，計算單日及區間價格報酬率。
- 能輸出整理後的多日行情 CSV，解釋樣本限制。

## 課前準備

- 安裝根目錄 `requirements.txt` 列出的套件，在 VS Code 選好 Notebook 核心。
- market.json 是教學用模擬行情，代號和價格僅供練習。教室不用連外網；換成正式資料時可沿用欄位整理與分析流程。
- [更新後的實際課表](../../SCHEDULE.md)標示這個單元所在的時段。合併授課時可依下表控制節奏。

如需用真實行情延伸，可由[證交所個股日成交資訊](https://www.twse.com.tw/zh/trading/historical/stock-day.html)查詢代號與月份並下載 CSV。保留原始檔，將收盤價與日期映射成 close、date；將民國年轉西元年，補上 symbol 後沿用 Notebook 的分析流程。

## 教學流程

| 單元經過時間 | 活動 |
|---|---|
| 0–10 分 | 讀資料契約、確認每列的意義 |
| 10–40 分 | 示範資料轉型、排序、報酬率 |
| 40–65 分 | 學生練習與解讀 |
| 65–75 分 | 回顧限制與輸出 CSV |

## 教材

- [教學與示範 Notebook](lesson12_learning.ipynb)
- [學生練習 Notebook](lesson12_exercises.ipynb)（⭐為必做，⭐⭐為進階）
- [課後作業 Notebook](lesson12_homework.ipynb)
- [簡報原始碼](../../slides/lesson12.py)
- 教師解答在同資料夾的 `lesson12_solutions.ipynb`，留在講師本機。

## 常見卡點

- 先排序再算報酬率；第一天的單日報酬缺值是合理結果。
- 有缺少的交易日就先說明對齊方式；比較時確認幣別與標的期間。

## 離堂檢查

我能把同一段期間的多檔價格整理成 CSV，並說明報酬率的分母。
