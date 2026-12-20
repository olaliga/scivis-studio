# 用 ViennaPS 產生可編輯的溝槽截面

選用研究工具。**一般繪圖不需安裝 ViennaPS 或 VTK。** 本例從 [ViennaPS v4.7.0 的官方 Python 範例](https://github.com/ViennaTools/ViennaPS/tree/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/examples/trenchDeposition) 取得兩個 2D hull，讀取每條線的材料 ID，再把相同尺度的初始與最終輪廓放進 SVG。開啟 SVG 可分別選取 `initial-Si`、`final-Si`、`final-SiO2` 與文字。

## 操作

在 repo 根目錄執行。驗證環境為 Linux x86_64、Python 3.12、CPU。下列範例使用新資料夾。工具不會自動跑上游安裝腳本，模擬和轉檔可用兩個獨立的 Python 環境。

```bash
mkdir -p drafts/ps
git clone --depth 1 --branch v4.7.0 https://github.com/ViennaTools/ViennaPS.git drafts/ps/ViennaPS
python3 -m venv drafts/ps/venv
drafts/ps/venv/bin/python -m pip install --only-binary=:all: -r engines/viennaps/requirements.txt
drafts/ps/venv/bin/python engines/viennaps/run.py drafts/ps/ViennaPS drafts/ps/run-01
```

[run.py](run.py) 核對 commit、官方腳本和設定檔 SHA-256，以及 Python 套件版本。複製已核對的兩個檔案再執行原版 `trenchDeposition.py -D 2 config.txt`。180 秒為本機研究上限。檢查 run.log、simulation.json、initial.vtp 和 final.vtp。模擬成功僅表示生成不同的兩份非空檔案，下一步才檢查幾何。

若 Python 已安裝 VTK 9.3.1 可直接用它執行 profile.py。否則可用下方隔離安裝方式，VTK 套件較大。PNG 步驟才需要[完整繪圖環境](../../INSTALL.md#tools)的 Node.js、Playwright Core 與 Chromium。

```bash
python3 -m venv drafts/ps/view
drafts/ps/view/bin/python -m pip install --only-binary=:all: vtk==9.3.1
drafts/ps/view/bin/python engines/viennaps/profile.py drafts/ps/run-01 drafts/ps/view-01
node engines/viennaps/preview.mjs drafts/ps/view-01
```

輸出為 profile.json、figure.svg 及選用的 figure.png。重跑時換新的 run 與 view 目錄。只處理本機已知來源的資料。草稿區會含上游原始碼、模型結果及安裝環境，不要整包提交。

## 數值模型與科學限制

- 上游 Python 指定 2D、MakeTrench、Si 基底，複製最上層 level set 設為 SiO₂，使用 [SingleParticleProcess](https://github.com/ViennaTools/ViennaPS/blob/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/include/viennaps/models/psSingleParticleProcess.hpp)。粒子碰撞累積通量，反射採漫反射模型。沒有化學反應機制、實驗校準或真實時間換算。
- 原始設定 gridDelta 0.24、xExtent 10、trenchWidth 4、trenchHeight 8、taperAngle 0、stickingProbability 0.1、sourcePower 1、processTime 5。Python 範例沒有把設定中的 rate 傳給建構子，套件預設值為 1。2D 下 yExtent 參數不限制垂直方向。實際 API 核對為左右反射、垂直無限邊界，見 [DomainSetup](https://github.com/ViennaTools/ViennaPS/blob/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/include/viennaps/psDomainSetup.hpp)。上游範例未指定 SI 單位或隨機種子。
- [轉檔器](profile.py) 僅支援本例的未分支線段、單一 Si 封閉環與兩端接觸 Si 的 SiO₂ 外緣。沿 Si 上界面閉合氧化層，內環以 evenodd 留白，沒有平滑或假設空腔是其他材料。材料 10 與 30 對照 [psBuiltInMaterial.hpp](https://github.com/ViennaTools/ViennaPS/blob/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/include/viennaps/materials/psBuiltInMaterial.hpp)。VTP 的側邊與底部是截面封閉邊界，不能當作晶圓厚度。固定視窗和標註專供此案例，其他結構需另行審查。
- [實測紀錄](evidence.json) 兩次 CPU 執行得到相同初始幾何指紋、不同最終指紋，均保留一個內環。逐段比對原始邊及 SVG 路徑座標。頂點誤差 0 僅指儲存的 VTP 座標到 SVG 模型座標。未做網格收斂、跨參數比較、實驗驗證或獨立專家審查。不能由此判斷改變 sticking probability 的因果效應。
- [上游授權 GPL-3.0](https://github.com/ViennaTools/ViennaPS/blob/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/LICENSE) 及[第三方清單](https://github.com/ViennaTools/ViennaPS/blob/f65c1dce102cf4c92769f3bf8a22fb1f6d933abe/THIRD_PARTY_LICENSES.md)。本庫只提供呼叫工具與轉檔器，不包含上游程式、二進位檔或原始研究素材。重新散布前另核對授權及使用範圍。
