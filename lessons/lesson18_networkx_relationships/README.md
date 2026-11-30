# Lesson 18｜NetworkX 關係圖（選修）

## 學習成果

- 能說明關係資料中節點、邊、方向和權重的意義。
- 能將互動事件彙整成邊清單，以 NetworkX 建圖。
- 能分辨互動過的人數和互動事件次數。

## 課前準備

- 安裝根目錄 `requirements.txt` 列出的套件，在 VS Code 選好 Notebook 核心。
- replies.csv 是合成留言事件，欄位 actor、author 分別代表留言者與文章作者，全部人名為代號。
- [更新後的實際課表](../../SCHEDULE.md)標示這個單元所在的時段。合併授課時可依下表控制節奏。

## 教學流程

| 單元經過時間 | 活動 |
|---|---|
| 0–15 分 | 定義節點、方向和權重 |
| 15–35 分 | 建立有向圖並比較入度 |
| 35–60 分 | 練習與解讀 |

## 教材

- [教學與示範 Notebook](lesson18_learning.ipynb)
- [學生練習 Notebook](lesson18_exercises.ipynb)（⭐為必做，⭐⭐為進階）
- [課後作業 Notebook](lesson18_homework.ipynb)
- [簡報原始碼](../../slides/lesson18.py)
- 教師解答在同資料夾的 `lesson18_solutions.ipynb`，留在講師本機。

## 常見卡點

- DiGraph 對同一對節點只留一條方向相同的邊，先在 DataFrame 算權重。
- 別把版面距離當成統計指標；公開圖表時使用允許分享的資料。

## 離堂檢查

我能用有方向的邊表區分不同互動對象數量和事件次數。
