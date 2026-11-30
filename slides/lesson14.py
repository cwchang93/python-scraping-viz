"""Lesson 14 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "14"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('新聞與 RSS、穩定與增量更新', '讓 RSS 可重跑與增量更新', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('取資料', '讀 item 與欄位'), ('辨識錯誤', '對暫時性錯誤重試'), ('保存更新', '用連結去重')]),
    code('用連結合併新舊資料', 'PYTHON', 'rows = pd.concat([old, batch], ignore_index=True)\nmerged = rows.drop_duplicates("link", keep="last")\nprint("新增", len(set(merged["link"]) - set(old["link"])))', "看這三點",
         '重試上限\n去重鍵\n日期', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('重試上限', '避免無限循環'), ('去重鍵', '先確認穩定性'), ('日期', '統一時區')]),
    statement("課堂實作", '用兩份快照更新，\n重跑後筆數維持不變。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能把同一批資料跑兩次，確認 CSV 沒有重複，並說出重試何時該停止。', "保存今天的輸出，寫下下一步。"),
]
