# 專業股票分析工具 v3.0 (Gemini AI 增強版)

這是一個使用 Python Flask 和現代網頁技術打造的股票數據可視化分析工具。除了專業的技術圖表，此版本更整合了 Gemini AI，提供智慧問答功能，讓您能更深入地分析股票。

## ✨ 功能特色

- **智慧問答 (新!)**: 內建 Gemini AI 聊天機器人，可針對當前股票提出問題並獲得分析與解答。
- **動態數據獲取**:透過後端代理即時從 Yahoo Finance API 抓取股票數據，解決了跨域問題。
- **多樣化技術圖表**: 
  - **K線圖**: 顯示開盤、收盤、最高、最低價，並包含 5日 (MA5) 和 20日 (MA20) 移動平均線。
  - **成交量圖**: 直觀展示每日成交量。
  - **MACD 指標**: 包含 DIF、DEA 線和 MACD 柱狀圖。
  - **KD 指標**: 包含 K 值和 D 值隨機指標線。
- **圖表連動**: 所有圖表的時間軸同步縮放與平移，方便對照分析。
- **數據導出**: 可將當前查詢的數據一鍵導出為包含技術指標的 `.csv` 檔案。
- **歷史數據表格**: 清晰列出查詢區間內的每日詳細數據。
- **響應式介面**: 簡潔、專業的 UI 設計。

## 🖥️ 如何在本機運行

**環境需求**:
*   Python 3.6+
*   pip (Python 套件管理器)

**步驟**:

1.  **下載或複製專案**
    進入您想放置專案的資料夾，並執行：
    ```bash
    git clone <repository_url>
    cd YahooStkWeb_V2.0gemAI
    ```

2.  **安裝依賴套件**
    本專案僅依賴 Flask 框架。在終端機中執行：
    ```bash
    pip install -r requirements.txt
    ```

3.  **設定 AI API 金鑰 (重要)**
    AI 問答功能需要 Google AI 的 API 金鑰。請執行內建的設定腳本：
    ```bash
    python setup.py
    ```
    依照提示輸入您的 API 金鑰。這將會建立一個 `config.json` 檔案來儲存金鑰。若您沒有金鑰，可以前往 [Google AI Studio](https://aistudio.google.com/app/apikey) 申請。
    *(若無 API 金鑰，程式仍可運行，但 AI 問答功能將無法使用。)*

4.  **啟動伺服器**
    在終端機中執行以下指令來啟動 Flask 後端伺服器：
    ```bash
    python server.py
    ```

5.  **打開瀏覽器**
    看到類似 `Running on http://127.0.0.1:8000` 的訊息後，在你的瀏覽器中訪問以下網址：
    [http://127.0.0.1:8000](http://127.0.0.1:8000)

6.  **停止伺服器**
    當你想關閉程式時，回到終端機並按下 `Ctrl + C` 即可。

## 🛠️ 使用技術

- **後端**: 
  - Python
  - Flask (作為網頁伺服器與 API 代理)
- **前端**: 
  - HTML5
  - CSS3
  - JavaScript (ES6+)
- **圖表庫**: 
  - [Apache ECharts](https://echarts.apache.org/)
- **AI 模型**:
  - [Google Gemini](https://deepmind.google/technologies/gemini/) (透過 REST API)