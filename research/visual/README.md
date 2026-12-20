# 蝕刻構圖與審圖試驗 · WP-03

SCV-015、016、018 的第一個可重跑範例。沿用 [etching 題目](../../benchmarks/cases.json) 的工程師受眾和[知識依據](../../plasma/knowledge.md)。[構圖清單](etching.json)記錄兩張本庫參考圖的版本、用途、使用限制及閱讀順序。每個必備主張都有對應的 SVG 物件和人工複核問題。參考圖只供本地對照，沒有將其傳給模型。

## 如何測試

在專案根目錄執行，僅需要 Python 標準庫。指令不會覆寫圖稿。

```bash
python3 research/visual/check.py plasma-v2/figure.svg
python3 -m unittest discover -s tests -p test_visual.py -v
```

省略路徑會使用原始標註圖。輸出 JSON 中的 `structure` 為 Passed 或 Failed，`issues` 列出受影響的物件或標註。結構通過時結束碼為 0，有問題時為 1。測試在記憶體中反轉一支 Ar⁺ 箭頭和產物箭頭、移出標籤和放大區、改掉遮罩 ID、移除 viewBox，檢查各項錯誤均能被發現。

## 哪些結論還不能下

此工具只認識 plasma-v2 標註圖的座標與箭頭模板。它核對 ID、箭頭頭部的垂直方向、文字錨點及放大區裁切圓。它無法判斷完整字形是否越界、視覺遮擋、粒子真實運動或化學機制，也不適用於無標註素材、任意 SVG 或模型產生的 PNG。即使結構通過，像素與領域人審仍標為 Not Tested。

下一輪依[共用評測](../../benchmarks/README.md)比較直接生成與規劃審圖。先隱藏方法，請讀者回答哪裡被蝕刻、離子與中性粒子如何作用，再逐條核對清單。記錄原圖、修正、差異與失敗樣本，最多兩輪修補。尚未驗證參考圖是否改善理解，未實作自動修圖。
