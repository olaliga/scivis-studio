# 兩張工程圖的唯讀場景 · SCV-003

在專案根目錄執行下列指令，輸出到終端機。只需要 Python 標準庫。

```bash
python3 scripts/scene_graph.py plasma-v2
python3 scripts/scene_graph.py kv
python3 -m unittest discover -s tests -p test_scene_graph.py -v
```

[格式 0.1.0](scene.schema.json) 定義共用欄位。[轉接器](../scripts/scene_graph.py) 的 `adapt(native)` 保留完整原生資料，另列可對照 SVG 的物件。`validate(graph)` 檢查 ID、關係、單位和原生資料一致性。`restore(graph)` 回傳一份原生資料副本，遇到只改投影的情況會報錯。JSON 內容可無損讀回，空白與縮排不保證相同。JSON Schema 供外部工具使用，執行時的 Python 檢查另行實作。

| 輸入 | 已映射 | 仍留在原始資料或繪圖程式 |
|---|---|---|
| [plasma-v2](../plasma-v2/scene.json) | 五塊材料與六個 Ar⁺ 撞擊中心。落點在溝槽內，遮罩附著於兩側 | 中性粒子、產物、放大圖、標註與遮擋 |
| [kv](../kv/scene.json) | 14 格 K/V，6 條重用關係。三個提示位置加一個解碼位置 | 取樣順序、說明文字、連線與主管版 |

兩種原生格式保留各自的相機和色盤。立體長度為繪圖單位，離子軌跡起點另用畫面 px，不能換算成 nm。ID 只保證在現有模板的穩定排序下對應。所有 `editableProperties` 暫為空。修改請對原生 scene.json 副本操作，再重新轉接與驗證。參考[局部修改](../GUIDE.md)。
