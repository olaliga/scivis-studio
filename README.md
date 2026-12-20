# SciVis Studio

**讓工程師把技術說明變成能查證、能修改、能再次使用的科學插圖。** 在 Codex 說明要給誰看、要解釋什麼，Agent 便可依本庫流程查證、建立場景、撰寫繪圖程式並驗證。新題目仍需逐案製作。

[一頁 PDF](docs/product/overview.pdf) · [30 秒介紹與三分鐘展示](docs/product/INTRO.md) · [產品路線圖](ROADMAP.md) · [四種產圖方法與研究計畫](RESEARCH_ROADMAP.md)

目前為開發原型。兩個主題共五種圖稿可直接瀏覽，四種方法仍在研究中。

**[我有新題目，怎麼開始？](GUIDE.md#new-figure) · [手機圖庫](gallery/README.md) · [下載與編輯圖稿](GUIDE.md#下載與手動編輯) · [在電腦上重建](GUIDE.md#電腦安裝與測試) · [用 Codex 修改](GUIDE.md#用-codex-改圖)**

<table>
<tr>
<td width="50%"><a href="plasma-v2/figure.png"><img src="plasma-v2/figure.png" alt="電漿蝕刻的矽剖面、離子軌跡與表面反應放大圖"></a></td>
<td width="50%"><a href="kv/figure.png"><img src="kv/figure.png" alt="KV Cache 在 Prefill 與 Decode 階段的張量變化"></a></td>
</tr>
<tr>
<td><strong>電漿蝕刻</strong><br>用材料剖面解釋離子轟擊與表面反應。</td>
<td><strong>LLM KV Cache</strong><br>用兩組張量說明生成下一個 token 時，模型如何重用先前的計算。</td>
</tr>
</table>

## 我想直接使用圖稿

不需要安裝開發環境或使用 AI 帳號。點選下表的檔案，再從 GitHub 檔案頁選擇 **Download raw file** 取得原檔。

| 想完成的事 | 建議從這裡開始 |
|---|---|
| 把蝕刻剖面放進自己的簡報 | 將[透明 PNG](plasma-v2/art.png) 插入投影片，或用 Inkscape 開啟[無標註 SVG](plasma-v2/art.svg) |
| 在課堂上逐步講解表面反應 | 下載[互動圖解](plasma-v2/preview.html)，用桌面瀏覽器開啟後切換標註。也可編輯[分層 SVG](plasma-v2/figure.svg) |
| 在 PowerPoint 修改文字與箭頭 | 下載[電漿蝕刻投影片](plasma/figure.pptx)、[KV Cache 工程版](kv/figure.pptx)或[主管版](executive/figure.pptx) |

PowerPoint 裡的文字、箭頭與圓點可以分別編輯，立體結構則是一張合成圖片。若要改動個別材料或張量，請選 SVG 或從場景重新產圖。

## 我想自己產圖

**想用自己的題目？** [試用圖稿草稿工具與離線圖庫](GUIDE.md#探索開發中的工具)。只需 Python 就能建立一份新需求及驗收清單。新題目仍需 Agent 或開發者撰寫場景與繪圖程式。

目前的開發版提供命令列工具。以電漿蝕刻為例，[scene.json](plasma-v2/scene.json) 定義材料配色、幾何與相機，[render.mjs](plasma-v2/render.mjs) 使用 [Anatomy](https://github.com/wheresryan22/anatomy) 建立立體剖面，再加入粒子與標註。

在備有 Git、Node.js 24、npm、Python 3.12（指令為 `python`）和 `/usr/bin/chromium` 的 Linux 環境執行以下指令。

```bash
git clone --branch feat/bootstrap https://github.com/olaliga/scivis-studio.git
cd scivis-studio
bash setup.sh && bash test.sh
```

成功後可開啟 `plasma-v2/preview.html` 查看圖解，在 `plasma-v2/validation.json` 檢查驗證結果。想試著改一個參數，可照[單圖重建教學](GUIDE.md#只改一張圖)更換遮罩配色。重建會覆寫同名輸出，請先另存手動修改的圖稿。

也可以讓能讀取專案的 AI 程式助理代為修改與驗證。[Codex 操作範例](GUIDE.md#用-codex-改圖)提供可直接複製的指令。

## 科學依據與使用範圍

- 圖中幾何、粒子和張量尺寸用於解釋原理。引用前請閱讀[蝕刻機制與假設](plasma/knowledge.md)及 [KV Cache 模型設定](kv/knowledge.md)。
- 自動測試涵蓋幾何、檔案結構與瀏覽器顯示。實驗數據、特定製程條件及領域適用性需另行確認。
- [Anatomy 的 MIT 授權](ANATOMY-LICENSE)涵蓋上游工具。本專案尚未另訂程式碼與圖稿的授權條款。如需轉載、散布或商用，請先向維護者確認。

[操作手冊](GUIDE.md) · [開發進度](PROGRESS.md) · [產品願景](docs/product/PRODUCT_VISION.md) · [開發路線圖](ROADMAP.md) · [工作清單](BACKLOG.md) · [回報問題](https://github.com/olaliga/scivis-studio/issues)
