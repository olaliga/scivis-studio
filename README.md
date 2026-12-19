# SciVis Studio

以原始 [Anatomy](https://github.com/wheresryan22/anatomy) 產生可編輯科學插圖。以下都是原理示意，沒有模擬或實測數據。

## 電漿蝕刻 v2 · 獨立插圖
![Plasma v2](plasma-v2/figure.png)
[透明底素材](plasma-v2/art.png) · [分層 SVG](plasma-v2/figure.svg) · [原始碼與驗證](plasma-v2/)

## 電漿蝕刻
![Plasma](plasma/figure.png)
[SVG](plasma/figure.svg) · [PowerPoint](plasma/figure.pptx) · [科學依據](plasma/knowledge.md)

## KV Cache
![Engineering](kv/figure.png)
[工程版](kv/) · [主管版](executive/) · [假設](kv/knowledge.md)

## 重建與編輯

Linux、Git、Node 24、npm、Python 3.12、/usr/bin/chromium。在專案根目錄執行 bash setup.sh 取得固定版本與執行官方範例，再用 bash test.sh 重建全部。單圖可用 node render.mjs plasma --audit。驗證紀錄見 PROGRESS.md。

每個資料夾的 scene.json 儲存配色、註解及實體陣列。每列依序為 ID、材質鍵、x、y、z、寬、深、高，均用示意座標。改 palette.mask 可同步調整遮罩與圖例。粒子位置、箭頭與排版在 render.mjs 和 cache.mjs。cache-scene.py 從共同模型重建兩份 KV 場景，會覆寫手動修改。

SVG 可修改 Solids 與 Annotations 圖層中的群組、文字、顏色與箭頭。PowerPoint 的文字、圓點、線條與箭頭為原生物件，立體幾何合成單一透明 PNG。figure.png 是 3200 × 1800 點陣圖。下載 preview.html 可離線開啟，窄螢幕另列文字說明。直接編輯輸出不會同步回場景，重建前請另存。

此庫公開，請只提交可公開分享的內容。
