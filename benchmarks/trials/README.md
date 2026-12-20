# 四組試驗紀錄 · SCV-021 / SCV-022

在專案根目錄執行，Python 標準庫即可使用。此工具只建立紀錄和整理資料，不繪圖、不呼叫模型、不公開檔案。

```bash
python3 benchmarks/trials/run.py init etching drafts/etching-01
python3 benchmarks/trials/run.py report drafts/etching-01
```

1. 從[固定案例](../cases.json)選 `etching`、`kv-cache`、`convolution` 或 `adsorption`。每個樣本使用新資料夾。若目標已存在，init 會拒絕覆寫。
2. 凍結的 case.json 是整題輸入。A.json 至 D.json 記錄[四種方法](../README.md)，包含本次 case.json 檔案的 SHA-256 和初始化時的 Git HEAD。無歷史時版本為 null。若版本欄不一致、更動輸入或交換組別，report 會拒絕比較。請勿手改指紋。
3. 每組的 `status` 表示本次執行，`review.reader`、`expert`、`edit` 分別為讀者理解、領域審查、局部修改。各欄選 Passed、Failed、Blocked、Not Tested。保留失敗與缺漏原因於 `notes`，在 `tools` 記錄實際工具、模型、版本和種子。執行為 Passed 時至少需登錄一個工具和一筆素材。此處只做欄位檢查，沒有核實素材是否存在或可公開。
4. `elapsedSeconds` 是從提出需求到接受或停止的秒數，`costUSD` 是本次新增費用。未知用 null，只有確認免費才填 0。每次素材加入 `artifacts`，必填 path、source、rights 字串，權利未明可記 unknown 並維持私有。來源、使用權與授權仍需人工核對。
5. report 將單輪 Markdown 印至終端機。依[實驗模板](../run-template.md)另存提示、原稿、修正、審查與工具用量。單輪不計總分或排名，不代表完成盲評或證實科學主張。
