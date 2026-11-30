"""Lesson 18 slide content for tools/slides_kit.py."""

from slides_kit import cards3_numbered, checkpoint, code, statement, title_slide

LESSON = "18"
SERIES = "PYTHON 爬蟲與資料視覺化"

SLIDES = [
    title_slide('NetworkX 關係圖（選修）', '用有向圖表達誰回覆了誰', "資料\n實作", "PYTHON", "取得 → 整理 → 展示"),
    cards3_numbered("學習目標", "課堂任務", [('節點', '一位參與者'), ('方向', '留言者指向作者'), ('權重', '重複配對的事件數')]),
    code('用邊表建立 DiGraph', 'PYTHON', 'graph = nx.from_pandas_edgelist(\n    edges, source="actor", target="author",\n    edge_attr="weight", create_using=nx.DiGraph()\n)', "看這三點",
         '自回覆\n入度\n加權入度', src="p21"),
    cards3_numbered("資料檢查", "容易漏掉的細節", [('自回覆', '依問題決定要否保留'), ('入度', '不同留言來源'), ('加權入度', '收到留言總次數')]),
    statement("課堂實作", '同一組資料，\n比較入度與加權入度。', "依 Notebook 指示完成，與同學互相檢查。"),
    checkpoint('我能用有方向的邊表區分不同互動對象數量和事件次數。', "保存今天的輸出，寫下下一步。"),
]
