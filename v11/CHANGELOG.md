# v11 陽光旅程 — 版本紀錄（CHANGELOG）

> 部署：https://pancad.ai（主域）＋ https://pancadai-v11.pages.dev（Cloudflare）＋ https://health.yangkaichun.net/new_pancadai/v11/（GitHub Pages）
> 主體：v7（患者旅程＋8 幕），整合 v2-v10 優點與 Siemens Healthineers 架構參考

---

## 2026-12-31 — 三語首頁、產品及文獻頁搜尋與引用優化

- 以 12 月 29 日正式版為基準，保留 5 篇原始研究與 1 篇延伸綜述的分類及文獻下架狀態。校正英文研究篇數、日文圖片替代文字、首頁與產品分享摘要。
- 三語文獻問答可逐題連結，研究與產品頁互連，結構化資料及四份網站摘要同步。更新八個主要內容頁的修改日期，保留其他頁的內容與醫療審閱日期。
- 修復頁尾產品連結、停用 JavaScript 時的正文及問答、鏡像子目錄的圖片路徑。輪播僅載入明確存在的高解析圖片。保留原有搜尋與 AI 存取規則及入口函式。

## 2026-12-29 — 三語站下架指定無顯影劑 CT 研究

- 移除指定文獻及相關摘要、數據、外部引用和主題入口。繁中、英文、日文文獻頁保留 5 篇原始研究和 1 篇延伸綜述；三語團隊頁、相關頁面、語言字典、搜尋與分享摘要、JSON-LD、四份 llms 摘要同步。
- 研究解讀保留對研究結果與產品適用範圍的區分。三語專利頁引導讀者分別查閱專利文件及核准說明書。受影響字典版本和 sitemap 的修改日期已更新。

## 2026-12-24 — 佐證文獻搜尋與引用優化

- 三語文獻頁新增六篇研究的主題導覽和三則文獻解讀，並補齊摘要、站內連結、分享資訊及結構化資料。團隊頁可直達各篇摘要，語言切換保留目前的研究位置。
- 四份 llms 摘要逐篇連回各語系文獻。區分台美測試集、台灣全國性研究與公司使用紀錄，避免將研究模型表現解讀為產品保證。保留原文資料、內容更新日與審閱紀錄。
- 既有六個正式網址和網站地圖日期未變。搜尋、索引和模型訓練規則維持原設定。

## 2026-12-24 — 三語佐證文獻與研究團隊清單

- 依 12 月 24 日提供的 PANCREASaver Publication 清單排列 6 篇原始研究。新增 Radiology Advances 的無顯影劑 CT 研究（DOI 10.1093/radadv/umag017，PMID 42011325）。原有胰膽疾病綜述移入延伸閱讀，保留 #jgh-2021 和其他既有錨點。
- 補齊作者、期刊卷期、DOI 和 PubMed 連結，區分診斷前的顯影 CT 與未顯影 CT、台美測試族群及各研究模型。Radiology 2023 連至 RSNA 的論文作者獲獎公告。內容更新日與醫療審閱日分開記錄。
- 同步關於我們研究區、三語靜態內容、翻譯字典、分享摘要、結構化資料、四份 llms 摘要與網站地圖。保留其他頁面、產品適用範圍和原有發布紀錄。

## 2026-12-17 — 開放公開網站供 AI 搜尋、回答與模型訓練

- 更新 robots.txt 與 HTTP Content-Signal，允許所有爬蟲讀取公開內容，包含 Google-Extended、GPTBot 與 ClaudeBot。同步更新發布前的政策檢查。
- 保留 Sitemap 和 AI 摘要的連結。這項設定只表達存取與使用意願，實際引用由各平台決定。

## 2026-12-17 — 修正 robots.txt 指令

- 移除 Lighthouse 無法識別的 `LLMs-Txt` 指令。保留四份 AI 摘要的註解網址及 HTTP Link 標頭、Sitemap、搜尋爬蟲和訓練使用規則。

## 2026-12-17 — 鄧白氏企業認證、三語首頁輪播與英文入口

- 繁中、日文及美式英文新增企業認證新聞、文章來源與企業查驗入口。標準聯絡頁尾僅放連往鄧白氏的標誌。企業身分與產品醫療用途、法規狀態分開敘述。
- 導覽列下方每 5 秒向上切換一篇新聞，首則為本次公告。新聞列表和內文可直接讀取。支援減少動態偏好、多語互切和無 JavaScript 的首則連結。
- 根目錄及英文入口透過 Cloudflare Pages Functions 直達 /en/product。繁中首頁改用 /zh，日文沿用 /jp/。保留 ?lang=zh、?lang=ja、查詢參數和靜態鏡像備援，不再依瀏覽器語言改變預設頁。
- 統一企業登記名稱和 D-U-N-S 編號、NewsArticle、語言版本、網站地圖及 AI 摘要。網站地圖收錄 59 個主要網址，排除轉址入口。保留既有搜尋與訓練授權設定。

## 2026-12-08 — 聯新與廣泛院所查詢的內容發現補強

- 實測 Bing Copilot「台灣有哪些醫院有助胰見」當時僅列臺大與博田；精準「聯新國際醫院 助胰見」已能引用聯新專頁。區分公開可抓取、平台索引與特定問句引用，不以 HTTP 200 宣稱搜尋／AI 收錄成功。
- 中文健檢總覽以該問題作為頁面主題，首段直接列五家已公開院所；原院所卡片移至主要內容第一段，保留後續導入流程與醫療研究內容。同步可見 FAQ、JSON-LD、分享摘要及中文字典。
- 聯新專頁標題與 H1 納入聯新尊爵健康會館；新增「尊爵健檢中心」問答並說明院方文宣正式名稱。四份 AI 摘要加入五院直接回答與聯新窗口對應，未新增未驗證的機構別名或醫療宣稱。
- 新增本網站專用的 IndexNow 公開驗證檔及提交工具；只在正式部署且驗證檔讀回成功後，提交此次實際更新的首頁、健檢總覽與聯新專頁。200／202 僅代表搜尋引擎接獲通知，不代表已收錄或被 AI 引用。
- 維持 robots、訓練禁止政策、Cloudflare 防護及既有 canonical。公開 UA 測試未見封鎖；未取得真實爬蟲 IP 存取紀錄或後台索引狀態，不據此推定所有 AI 平台都能抓取。

## 2026-12-08 — Sitemap 與 GEO／SEO／AI-SEO 網址一致性

- 依正式站全量 HTTP 查核，將 49 個會轉址的 `.html` 索引網址改為最終無副檔名網址；同步 canonical、hreflang、Open Graph、JSON-LD 實體／頁面連結及四份 AI 摘要。實體檔案與相對導覽路徑保留，以維持 GitHub Pages 鏡像相容性。
- Sitemap 保留 56 個正式網址（55 HTML、1 PDF），加入與 HTML head 一致的 XHTML 語言版本關聯；更新實際有內容、結構化資料或連結變更頁面的 lastmod。深耕計畫與 PDF 未修改，不刷新其日期。新增產生器與全量一致性／互指驗證，避免人工清單與頁面 metadata 漂移。
- 中文健檢頁以 ItemList 連結五個公開院所；英日頁補上聯新 Service 與院方實體關聯，三語頁首提供服務位置快速入口，並以實際區段高度修正手機與無 JavaScript 錨點偏移；英日頁加入無 JavaScript 的內容可見備援，日文頁首改回既有健檢頁字典文案。英文既有轉址入口設為 noindex,follow，正式英文產品頁維持可索引。
- 四份 AI 摘要移除舊版硬編碼頁數，以 sitemap 為唯一清單；整合公開院所與聯新聯絡資料，保留技術原審閱日期及研究／法規敘述。維持 ai-input=yes、ai-train=no 政策與已撤除活動路由。

## 2026-12-08 — 聯新國際醫院服務資訊與搜尋資料

- 新增聯新國際醫院／聯新尊爵健康會館 PANCREASaver® 服務頁，提供桃園平鎮位置、03-2831266 諮詢電話、時段、交通與 FAQ。服務資訊依公司確認及提供之院方文宣；電話、一般時段與 B1 位置另核對院方官方資料。更新日不代表啟用日；費用、單獨加做及外院影像條件請洽院方。
- 中文首頁、健檢總覽、患者旅程與英日健檢頁加入服務入口；三語新聞、四份 AI 摘要、FAQ 結構化資料及 sitemap 同步。醫療服務提供者與網站出版者分開標示，研究數據未套用為聯新服務成效。
- 發布基準對齊 2026-12-06 Cloudflare production c824b8eb：保留已撤下的 RSNA 活動頁／預約 API、404 頁及現有搜尋政策；不重新發布 12 月 4 日 Git 來源中殘留的展會資產。
- 驗證器加入新中文院所頁及既有 news 子目錄、排除 noindex 頁面的索引斷言，並對齊目前 ai-input=yes／ai-train=no 宣告。

## 2026-12-04 — Retire RSNA 2026 booth booking

- Removed the booth booking form and promotional links. The English event archive retains the exhibit dates, Booth 5132, and demonstration details.
- Updated the English news item, site summaries, privacy notices and sitemaps. The general product inquiry remains available.

## 2026-12-01 — 三語網站更新第二支產品影片

- 中文與日文首頁，以及三語產品和新聞頁，將第二支影片換成 [PANCREASaver® 產品短片（2 分 1 秒）](https://youtu.be/w5CoP-xPb2U)。第一支仍為 11 月 28 日新增的 2 分 26 秒影片。
- 八頁的播放器、縮圖、觀看連結、無 JavaScript 時的說明及影片結構化資料一併更新，同步三語字典、四份網站摘要及網站地圖。

## 2026-11-28 — 三語新增 PANCREASaver® 產品介紹影片

- 中文與日文首頁、三語產品及新聞頁新增影片（YouTube ID `VVwzAqSEZ74`，2 分 26 秒）。英文首頁沿用產品頁入口。三語新聞新增獨立日期與標題，原有影片、網址與發布紀錄保留。
- 兩支影片各有鍵盤播放按鈕、在地化播放器標題與 YouTube 觀看連結。訪客點擊後才建立隱私強化模式播放器。
- 同步三語字典、影片結構化資料、四份 AI 摘要及八個頁面的 sitemap 更新日期。以上一正式提交 `c199e562` 為基準。

## v11.2.107（2026-11-25）— 中文胰臟健康文章更新

- 護胰大聯盟文章由 50 篇更新為 73 篇，最新日期 2026-11-24；同步公開 JSON、內嵌資料、封面、日期、連結與無 JavaScript 備援。
- 同步程式完整讀取分頁、按台北發布時間排序並驗證資料；修正更新時間未顯示、相同篇數和首篇網址時未刷新內容的問題。
- 桌機與手機版面、文章連結、資料讀取失敗備援、文字安全渲染及七項同步測試通過。僅中文 education 頁與其 sitemap 日期變更；其他語言、RSNA 與首頁活動保留。
- 使用者已明確授權部署；以既有正式 commit 63c920c7 為基準發佈此更新，不包含 Drive 另存的 GEO 候選。

## v11.2.104（2026-10-30）— RSNA AI 推薦實測、內容引用政策與站內入口補強（已部署）

- 實測匿名 ChatGPT：一般性「RSNA 2026 值得拜訪的 radiology AI 公司」未列 PanCAD.ai；明確詢問胰臟癌 CT AI 時將 PanCAD.ai Booth 5132 列為首選，並引用本站 RSNA 頁。Google 的一般性 RSNA radiology AI 查詢之 AI 摘要未列 PanCAD.ai；公開搜尋對精準胰臟 CT AI 查詢可找到本站，但對一般性展商推薦仍不明顯。Perplexity 遇安全驗證，未取得可供判定的回答。完整查詢與限制見 `AI_VISIBILITY_AUDIT_20261030.md`。
- 部署後複驗：匿名 ChatGPT 的相同廣泛問題仍未列 PanCAD.ai；Perplexity 的廣泛問題沒有推薦任何具體展商，但同一對話中明確追問胰臟 CT 癌症檢測時推薦 PanCAD.ai Booth 5132。公開網頁搜尋對精準胰臟 CT AI 查詢約第 1／3 筆，廣泛 RSNA AI 查詢前約 15 筆仍未見本站。Chris 指出的廣泛 AI 推薦缺口尚未解決；詳細問題、截圖及索引時差見稽核紀錄。
- 使用者確認允許網站公開內容用於即時生成式 AI 回答，但維持禁止模型訓練。`robots.txt` 與 `_headers` 的 `Content-Signal` 統一為 `ai-train=no, search=yes, ai-input=yes`；允許 OAI-SearchBot、ChatGPT-User、PerplexityBot／Perplexity-User 及 Claude 搜尋／使用者請求爬蟲，明確拒絕 GPTBot、ClaudeBot 等訓練用途爬蟲。Cloudflare 仍會於正式 `robots.txt` 前附加自管訓練禁止規則。主域原樣 `/robots.txt` 曾讀到舊的 `ai-input=no` 快取標頭；2026-10-30 以 Cloudflare 控制台對該單一網址清除快取後，原網址對一般及模擬 AI 搜尋爬蟲 User-Agent 均回 200、`ai-input=yes`、`ai-train=no`。來源程式未因快取清除而變動，詳見稽核紀錄。
- 英文 News 頁新增 2026-10-30 RSNA Booth 5132 展會消息、可見卡片與一致的 NewsArticle，英文新聞字典同步；Partners 頁增加臨床評估、影像整合與合作洽談入口。兩頁均連至正式 `/en/rsna-2026`，並保留 FDA 審查中及尚未在美銷售的提示；sitemap 兩頁 `lastmod` 更新至 2026-10-30。RSNA 頁、預約表單、GAS、Pages Functions 程式與私人資料未改。
- `verify_site.py` 通過（JS、1,921 個資源引用、API catalog、agent discovery、i18n、SEO/GEO）；JS 語法、JSON-LD 與 sitemap 檢查通過。Cloudflare 預覽 `8948a792.pancadai-v11.pages.dev` 已編譯 Functions；正式部署 `da6c4562.pancadai-v11.pages.dev` 與主域六個靜態入口讀回通過，正式 `/api/rsna-config` 回 200、`GET /api/rsna-demo` 回 405。先前 `61e1a16e` 直接上傳時因工作目錄錯誤未打包 Functions，發現後立即重部署修復；以 `da6c4562` 為有效正式版本。GitHub 來源 commits `1010ac2`、`6ac44d7`。
- 12/6 會後復原需一併移除 News 新增的 RSNA 卡片及 Partners 展會入口／暫時性 metadata；本次選定的 `ai-input=yes` 為一般內容使用政策，會後保留。此更新提高網站的可讀取與可引用性，不保證任何 AI 系統的推薦或 Google 收錄。

## v11.2.103（2026-10-30）— RSNA 能見度版本正式發布與 12/6 會後復原排程

- 使用者明確授權部署，並確認「12/5 晚上 12:00」為 **2026-12-06 00:00 Asia/Taipei**。本次 Cloudflare Pages 正式部署為 `5fba6850.pancadai-v11.pages.dev`；包含先前尚未發布的 v11.2.101 SEO／AI-SEO／GEO 校正與 v11.2.102 RSNA 內容。正式主域英文活動頁、產品頁、AI 摘要及 sitemap 均讀回成功。
- 保留原有表單 HTML、`js/rsna-demo.js`、兩個 Pages Functions、GAS 程式與服務端環境變數；正式 `/api/rsna-config` 回 200、`GET /api/rsna-demo` 回 405。未送出新的測試預約，也未變更私人預約資料表。
- 原歷史文件所記排程 `rsna-2026-pancad-ai` 在目前 Codex app 已不存在；已建立新心跳排程 `pancad-ai-rsna-2026`，每天台北時間 00:00 檢查，僅於 2026-12-06 00:00 起執行會後復原，成功後停用，受阻則通知並隔日重試。復原以當時最新網站為底選擇性移除 RSNA 活動內容與新預約 API，不重設整站，不刪 GAS 專案、私人表格或歷史資料。詳細發布與跨電腦接手資訊見 `RSNA_2026_VISIBILITY_RELEASE_20261030.md`。
- GitHub 來源 commit `41bcf2bc266c15724e323805e7ac64584614974f` 已推送 `main`；Deploy run `41018602837`、GitHub Pages build run `41018678551` 均成功。兩條 GitHub Pages 鏡像各八項逐位元組讀回通過，與 Cloudflare 正式發布包一致。

## v11.2.102（2026-10-30）— RSNA 2026 展會內容與可搜尋問答（先前本機／Drive，於 v11.2.103 部署）

- 依 2026-10-29 R08 行前計畫及 RSNA 官方攤位資訊，改寫英文 RSNA 頁與英文產品頁展會入口：明確標示 Booth 5132、PANCREASaver® 胰臟 CT AI 非臨床現場示範、授權去識別案例、醫師判讀流程，以及臨床案例、研究證據、系統整合與商業合作的討論主題。
- 新增醫師／研究者、醫療機構／影像中心、影像技術與商業夥伴的討論入口；以「準備進入美國市場、可與美國臨床及商業夥伴討論評估與未來部署規劃」表述，並在主視覺與問答清楚標示 FDA 申請審查中、尚未取得美國上市許可／不可在美銷售。未對外宣稱已完成美國商業部署或預測許可時間。
- 頁面加入可直接引用的 RSNA 問答與正式展商、文獻、法規及 2023 RSNA Margulis 獎來源連結；獎項歸屬於相關《Radiology》研究。同步 title／description／OG／Twitter／Event JSON-LD、中英文 AI 摘要、sitemap 修改日期；RSNA 頁 canonical、OG、Event 與 sitemap 統一指向正式站轉址後的 `/en/rsna-2026`，並讓 verifier 辨識該活動頁。RSNA CSS 新規則限定活動頁與英文產品頁展會區，兩頁快取版本遞增。
- 修改前 9 個來源檔備份於 V11 外的 `Backup_RSNA_Visibility_20261030/before/`。保留原有表單、臨床資料禁止上傳提示與爬蟲內容使用政策；本輪未 commit、push 或部署。
- 依後續文案要求，RSNA 首屏改用美式英文「See PANCREASaver® firsthand」，並在可見導言、搜尋／分享摘要、Event 描述、產品頁展會入口及中英文 AI 摘要加入與醫師複核流程一致的「AI-assisted pancreatic cancer detection on CT」用語。既有 2019 年同領域 CT AI 研究及舊版全球首創宣稱撤回紀錄使無條件「world’s first」缺乏充分比較證據，因此不作此宣稱；FDA 狀態與非臨床示範限制保留。本次仍未部署。

## v11.2.101（2026-10-27）— SEO／AI-SEO／GEO 技術資料校正（先前本機／Drive，於 v11.2.103 部署）

- 依最新 Google AI 搜尋、多語頁面與結構化資料官方指引，修正不存在的英文分享圖片／JSON-LD 圖片網址；公司實體統一為 Organization 與穩定識別，保留醫院實體，合併重複公司節點並記錄原有郵遞區號差異。
- 校正英文／日文麵包屑與頁面實體網址，讓 FAQ 結構化資料符合既有可見問答；移除英文專屬頁不存在的翻譯宣告。英文 /en/ 既有轉址行為保留，canonical 指向實際產品入口，首頁與產品翻譯群組分開，sitemap 僅列 53 個正式 canonical URL。
- 四份 llms 摘要明確標示為可選的機器摘要，更新正式入口與來源範圍說明；不將 llms.txt 或 FAQ 標記宣稱為 AI 排名條件。研究數字、法規狀態與歷史公告的日期及內容保持原樣。
- 使用者確認維持現有內容使用政策，robots.txt、Content-Signal、訓練／搜尋爬蟲規則及安全設定均未變動。
- 僅調整中繼資料、JSON-LD 與機器摘要；54 份 HTML（含未改動的歷史副本）逐檔確認 body、title、CSS 與執行腳本相同。靜態驗證、桌機／手機截圖比對、來源與 Drive 同步紀錄見 repository 的 backups/v11_geo_seo_20261027/。保留 en/product.html 與 en/rsna-2026.html 原有的 repo／Drive 可見文案差異；本輪不 commit、push 或部署。

## v11.2.100（2026-10-15）— 三語新聞新增經濟日報導入報導

- 三語新聞頁新增 2026-10-15 經濟日報媒體卡，附同語短摘要與原文 canonical 連結；置於 2026-10-13 使用規模公告之前。英文沿用匿名客戶描述，三語均標示原文為中文報導。
- 同步 HTML fallback、共用新聞字典、媒體摘要 Article 與原文 NewsArticle 引用、四份 AI 摘要、三語新聞頁快取版本與 sitemap；保留既有新聞、原統計日期與上一輪英文 patient cases 文案。
- 原始報導、修改前來源及 Drive 副本已備份；驗證及發布紀錄存於 backups/v11_udn_news_9816593_20261015/，並同步 Drive 備份。依本對話已授權的網站發布流程處理。

## v11.2.99（2026-10-15）— 英文累計應用人次文案修正

- 依使用者確認，將英文現行累計使用量的 person-visits 改為 patient cases，保留研究與商業應用範圍及 5,500+ 公司累計數字。法規頁統計卡採「5,500+ patient cases」／「Cumulative use across research and commercial applications」。
- 同步 9 個英文頁面、6 份共用字典的英文區、英文新聞結構化資料及 en/llms.txt；英文頁面字典快取版本、修改日期與 sitemap 同步。中文／日文字典內容、研究樣本、歷史統計及 2026-10-13 統計基準日保留。
- 編輯前 18 個涉及來源與 Drive V11 逐檔相同並已分別備份。使用者已授權部署；驗證、部署、同步與回復資訊存於 backups/v11_patient_cases_20261015/ 及 Drive Backup_Patient_Cases_20261015/。

## v11.2.98（2026-10-13）— 研究與商業應用累計突破 5,500 人次（已部署）

- 依使用者提供的最新公司累計統計，PANCREASaver® 研究與商業應用已突破 5,500 人次。同步三語首頁、產品、About、醫療機構與健檢頁，以及英文文獻館／合作與法規頁的現行使用規模；英文與日文也明確表示累計人次及研究／商業應用範圍。
- 三語首頁與新聞頁新增 2026-10-13 里程碑；新聞頁新增與可見公告一致的 NewsArticle，語言字典、日文搜尋／分享摘要、四份 AI 摘要、修改日期與 sitemap 同步，受影響字典快取版本遞增。
- 2025.06 舊里程碑與 2026.07 APDW 已發表數據、六篇研究樣本與效能、第三方 50 例、單院試行／每日／每月使用量保留原值；公開 PDF 與圖像盤點後無本次累計值，因此維持原檔。靜態總量保持固定，不啟用自增計數器。
- 編輯前 34 個涉及來源檔與 Drive V11 完全相同，已分別備份；全站 verifier、829 項語意、本機 408 項及正式站 440 項瀏覽器檢查通過。功能 commit `5f9d3d94`、Cloudflare `5eab6ea3.pancadai-v11.pages.dev`、GitHub Deploy 38334423246／Pages 38334470714 已發布成功；四入口 148 項讀回與 Drive 34 檔 SHA-256 同步通過。完整發布識別與 QA 見 V11_2_98_RELEASE_RECORD.md。

## v11.2.97（2026-10-13）— 三語 About 文獻補齊與 FDA 標籤統一（已部署）

- 修正 About 獨立文獻清單未更新的遺漏；中文、英文、日文均新增 2026 年診斷前／診斷時 CT 多中心研究，置於首張研究卡，標示共 6 篇並連到同語文獻館、DOI 與 PubMed。原有五篇文獻及創辦人介紹保留。
- About 的 title／description、OG／Twitter、語言字典、修改日期、AboutPage、六篇 ScholarlyArticle 及研究 ItemList 同步；修正 Person JSON-LD context、創辦人引用、英文分享圖路徑及日文 keywords。四份 AI 摘要與 sitemap 更新相應入口。
- 依使用者要求，現行公開網站的 FDA 510(k)／510k 標籤統一為 FDA；FAQ、JSON-LD、metadata、字典與 AI 摘要同步，審查中／Pending、尚未取得美國上市許可、FDA Breakthrough Device Designation 與 TFDA 字號原文保留。
- 公開案例 PDF 第 5 頁限定修改為 FDA application，保留原送件日期、審查中與尚未核准說明。維持六頁與原字體版面；其他五頁渲染逐像素相同。
- 本機全站 verifier、三語 About 語意驗證、66 項桌機／手機寬度瀏覽器檢查通過，現行 114 個公開文字資產無 510(k)／510k 殘留。歷史版本紀錄維持原文，原始檔及 QA 證據另存備份。
- 功能 commit `882d0904` 已推送，Cloudflare `bfa76cac.pancadai-v11.pages.dev`、GitHub source Deploy 38329155500 與 Pages build 38329217361 均成功；四入口 112 項讀回、本機及正式站各 66 項瀏覽器檢查通過。25 個發布檔案已同步 Drive 並逐檔核對 SHA-256；完整發布與備份識別見 V11_2_97_RELEASE_RECORD.md。

## v11.2.96（2026-10-13）— 三語文獻 SEO／GEO／AI-SEO 一致性優化（已部署）

- 三語文獻頁的搜尋 title／description、H1、Open Graph、Twitter 與字典改為明確的胰臟癌／PDAC CT AI 研究主題，納入診斷前 CT、多中心驗證、影像組學和 6 篇文獻資訊；中文版 zh-page-data 同步，日文 keywords 改為日文。
- 三語均使用 6 個正式 ScholarlyArticle 節點，正式英文題名、DOI／PubMed 對照、CollectionPage、具穩定卡片 ID 的 ItemList 及對應語言 BreadcrumbList 一致。移除未查證的免費全文旗標；研究來源不誤歸公司出版。
- 以 PubMed 再核對既有五篇題名、DOI、期刊與年份；新文獻完整 11 位作者／卷期頁碼保留。三語 AI 摘要與完整摘要列出全部六篇正式引用與 DOI／PubMed；sitemap 說明更新為實際 54 個 canonical URL。
- 既有五篇卡片內容、醫療效能數字、爬蟲／Content-Signal 政策、RSNA 與 Cookie 功能維持現行版本；本次最佳化聚焦實際可讀文字、正式引用與結構化資料。
- 使用者已明確要求部署。限定提交本次網站變更，以正式 commit archive 建立發布包，保留 Pages Functions，排除私人 gas／未追蹤預覽及備份；部署識別、正式讀回與同步結果另見 V11_2_96_RELEASE_RECORD.md。
- 功能 commit `36f3426b` 已推送，Cloudflare `b39fcce6.pancadai-v11.pages.dev`、GitHub source Deploy 38327182708 與 Pages build 38327228494 均成功；四個入口 140 項讀回、本機 212 項語意及正式 69 項瀏覽器檢查通過。

## v11.2.95（2026-10-13）— 三語文獻館新增 2026 多中心胰臟癌 CT 研究（本機／Drive，未部署）

- 中文、英文、日文文獻館新增 Diagnostic and Interventional Imaging 107(7–8):265–275（2026）研究；保留使用者提供的完整作者序列、Po-Ting Chen*、原始英文題名、DOI 與 PubMed 連結（PMID 41622045）。繁中及日文摘要為出版社摘要的精簡翻譯，不新增產品效能宣稱。
- 文獻總數由 5 篇更新為 6 篇；同步文獻頁 HTML fallback、共用字典、meta／OG、ScholarlyArticle JSON-LD、首頁／產品／臨床證據等既有總數入口、三語 AI 摘要與 sitemap 修改日期。受影響字典的載入版本遞增。
- 修正日文文獻頁原有聯絡／專利頁 fallback，讓無 JavaScript 時也展示正確的文獻標題與說明；原有五篇文獻卡及其摘要字典未改動。
- 修改前來源已備份；本機 checkout 與 Drive V11 修改前 30 個涉及檔案逐一比對相同。本輪同步變更檔案並保留逐檔 SHA-256 紀錄。
- 驗證與同步證據見 PUBLICATION_UPDATE_20261013.md；本輪未 commit、push 或 deploy。

## v11.2.94（2026-10-08）— 冒名釣魚郵件資安聲明（已部署）

- 依使用者提供的 20261008 合作夥伴聲明 PDF，新增繁中進站彈窗、完整聲明頁與原始 PDF 下載。全文僅修正原文「也非常感各」少一個「謝」的明顯錯字；原始 PDF 未改動。
- 共 20 個既有可直連中文 HTML（含四個獨立醫院案例、deep-plan 及公開的 education 2.html 副本）加入獨立公告元件；新聲明頁直接展示全文，避免再次自動彈窗。
- 彈窗按分頁 session 記錄已閱；保留公告期間重新開啟的入口。公告先於 Cookie 操作，關閉不寫入 Cookie 選擇、不新增分析載入；既有 Cookie 介面保留。
- 使用者指定正式發布日起一個曆月；使用者於本次授權部署，公告有效期設定為 2026-10-08 14:44 至 2026-11-08 14:44（台北時間），設定檔已啟用、21 頁 query version 升至2。載入、背景頁恢復及持續開啟時檢查效期；優先用同來源 HTTP Date／Age 校時，無法取得時使用裝置時鐘。
- 依使用者確認，公告有效期間讓中文瀏覽器留在中文首頁；期滿回到既有語言入口策略。英文及日文頁不載入公告。
- 更新中文聲明 sitemap／AI 摘要及 zh-only 靜態驗證範圍；詳細設定與來源見 COMPANY_NOTICE_PREVIEW_20261008.md，正式發布與驗證見 V11_2_94_RELEASE_RECORD.md。
- 功能commit `5affa4b6` 已推送，Cloudflare `491e9553.pancadai-v11.pages.dev` 與 GitHub Pages build 發布成功；正式主域／不可變部署72項讀回及正式瀏覽器50項檢查通過，PDF與來源相同，Cookie及RSNA唯讀端點正常。

## v11.2.93（2026-10-08）— 移除許可年份與效期說明句（已部署）

- 依使用者要求，刪除臺大醫院、臺大癌醫、輔大聖路加、博田四個中文案例頁，以及英文 Case Study 頁與其公開下載 PDF 的完整對應說明句；清除該句附屬的換行、空元素與引用標記，保留 TFDA 許可證字號。
- 更新五頁的修改日期、中文可見更新日期，以及 sitemap／sitemap index 的對應日期。
- Git checkout 與 Google Drive 的 V11 編輯來源同步修改；修改前原檔保存在 repository 的 backups/ 目錄，未包含於網站發布來源。
- 使用者已於 2026-10-08 授權部署；功能 commit `806ddbda` 已推送，Cloudflare `dd263315.pancadai-v11.pages.dev` 與 GitHub Pages 雙路徑發布並讀回驗證通過，完整識別與發布修正見 `V11_2_93_RELEASE_RECORD.md`。
- 驗證：網站靜態 verifier、變更頁 HTML 解析／JSON-LD、XML 與來源副本比對通過；四個中文頁於 1440px／390px 均無水平溢出或頁面錯誤，對應句已不可見。英文案例頁及桌機／手機局部截圖已確認移除結果。
- 公開 PDF 以限定文字操作移除英文對應句及其引用，保留 6 頁、其他可搜尋文字及原版面；第 5 頁前後 render 確認原句區域外逐像素相同。

## v11.2.92（2026-09-30）— Cookie 同意介面與 GA4 載入控制（已部署）

- 正式站原先在 44 個 HTML 頁面不等訪客選擇就載入 GA4，三語隱私權政策只提示瀏覽器封鎖 Cookie；本次移除這些即時載入碼，並在 54 個追蹤中的 HTML 頁面加入共用同意介面。
- 中／英／日介面提供同等醒目的「接受分析」與「拒絕非必要 Cookie」、預設關閉的自訂選項，以及可重新開啟的 Cookie 設定。GA4 僅在明確同意後載入；撤回同意會刪除本站的 `_ga*` Cookie 並重新載入頁面。選擇紀錄與 GA Cookie 均設定 180 天效期。
- 三語隱私權政策補充 GA4、必要儲存、Cloudflare 安全驗證、RSNA Turnstile 與按播放才載入的 YouTube 說明；完整查核、法源與尚待正式站驗證事項見 `COOKIE_CONSENT_AUDIT.md`。
- `node --check`、`git diff --check`、`verify_site.py` 通過；本機三語瀏覽器及 390px 手機寬度檢查通過。依使用者回饋，英文按鈕精簡為 `Accept`／`Deny`／`Customize`，中文與日文也改為短字詞。接受鈕使用品牌藍並排在前；拒絕鈕維持相同尺寸、實心高對比與單擊可用。
- 功能 commit `23d8e1eb2d6433d6c9e935425b37b1db677d5e79` 已推送 `main`。Cloudflare Pages 正式部署 `eddb90d9-7800-490a-91d2-d9981885d341`（`https://eddb90d9.pancadai-v11.pages.dev`）；正式主域英文頁、Cookie JS／CSS、RSNA 頁與 API 讀回正常。正式瀏覽器確認未選／拒絕時無 GA4、接受後才有約 180 天 `_ga*` Cookie，撤回後停止載入並刪除。
- GitHub Actions Deploy `36690715668` 成功；GitHub Pages 雙路徑 Cookie JS 與發布來源雜湊一致。
- 完整版本、發布更正、驗證及待查事項見 `COOKIE_CONSENT_RELEASE_RECORD.md`。法律文字、Cloudflare 帳戶層第三方注入與其他地區的適用要求仍需公司確認；本次不宣稱已取得全面合規認定。

## v11.2.91（2026-09-30）— RSNA 預約資料同步私人試算表

- 將 RSNA 表單的預約資料先寫入公司 Google Drive 私人試算表，再由既有 Apps Script 寄至 `info@pancad.ai`；加入寄信狀態、15 分鐘重試去重與試算表公式注入防護。
- 使用者同意讓原 Apps Script 執行帳戶編輯此單一表格並授予試算表存取權；同一 Web App 部署更新至第 2 版，保留原表單端點。
- 正式站送出內部 QA 資料後，頁面顯示成功，試算表記錄 Request ID `Cay-qmi5ZWB55Qa-6C9v_DpzP3P7ek9f` 與 `Email status: Sent`。郵件實際進入 `info@pancad.ai` 收件匣尚未直接驗證。
- 英文隱私權頁說明私人 Google Drive 試算表保存；詳細表格權限、部署與 QA 證據見 `RSNA_2026_SHEET_PREP.md`。

## v11.2.90（2026-09-30）— RSNA 2026 英文活動頁與預約表單（已部署）

- 變更前核對 Cloudflare Pages：487 個可公開讀取檔案 SHA-256 相同，其中 53 個 HTML 經 308 轉址後逐一讀回也相同。主域 HTML 有 Cloudflare Email Protection／Challenge 注入，位元組與原始檔不同。
- 英文實際入口 `/en/` 會導往 `en/product.html`，於該頁加入展會訊息列及活動卡，另開 `en/rsna-2026.html`。
- Booth 5132 依 2026-09-29 RSNA 參展名單快照；RSNA 技術展 2026-11-29 至 12-02、10:00–17:00 CT。活動頁保留 FDA 510(k) Pending 和醫師複核口徑。
- 使用 RSNA 官方 2026 網站 PNG 與現有 PanCAD.ai SVG，產出 1600 × 900 PNG；原始標誌未重繪，產圖腳本可重建。
- 新增角色、需求主題、時段及同意欄位；Cloudflare Turnstile → Pages Function → Google Apps Script → info@pancad.ai。Turnstile、Cloudflare Secrets 與 Apps Script Web App 已設定；本機預覽仍只驗證介面，不寄信。
- 網站 commit `b0c55564dd41a67dcfb3a2d196ca8a0c44ea217b` 已推送 main，Cloudflare Pages 正式部署 `720c0b73-685c-4ea8-aa8f-7a1f7edad2c0`。正式站表單測試顯示送出成功，Apps Script 直接測試回應 `ok: true`；尚未以收件匣讀取確認實際收件。
- RSNA 年會結束後的復原時間設定為 2026-12-04 08:00 台北時間，由 Codex 排程 `rsna-2026-pancad-ai` 執行並保留後續無關更新。完整部署與復原資料見 `RSNA_2026_RELEASE_RECORD.md`。

## v11.2.89（2026-09-21）— FDA 510(k) 狀態文字統一

### 📌 現行法規狀態
- 三語公開頁、meta／Open Graph、JSON-LD、FAQ、AI 摘要與 sitemap 統一為：`FDA 510(k) Pending; not yet cleared for U.S. marketing.`
- 移除現行公開來源中「2026 年 7 月遞交／送件」、「submitted／filed in July 2026」與相關舊式狀態措辭；保留 FDA Breakthrough Device Designation 與台灣 TFDA 許可的既有表述。

### ✅ 本機驗證
- JavaScript syntax、JSON-LD 解析、全站 static verifier 與舊文案掃描通過。

## v11.2.88（2026-09-21）— 英文 AI-powered pancreatic cancer detection 意圖對齊

### 🔎 SEO／AI-SEO／GEO
- 英文首頁與產品頁的 title、description、Open Graph、Twitter 預覽、`MedicalWebPage`、`MedicalDevice` 與 `Service` 描述，明確對齊 `AI-powered pancreatic cancer detection` 查詢意圖。
- 產品頁加入可見的直接問答與對應 FAQPage schema：PANCREASaver® 是由放射科醫師複核的造影腹部 CT 決策支援軟體，標記可疑胰臟所見供臨床複核；不獨立診斷癌症，亦不取代醫療專業判斷。
- 英文、中文摘要與完整 AI 摘要同步加入該英文意圖與臨床界線；英文首頁與產品頁 sitemap `lastmod` 更新為 2026-09-21。

### ✅ 本機驗證
- `verify_site.py`、JavaScript syntax、主站及英文 HTML 標籤平衡、JSON-LD 解析通過。
- Playwright 以 1440px 與 390px 檢查英文產品頁：完整詞組、FAQ、無 console error、無水平溢出。

### 🚀 發布與讀回
- Git commit `41cdd867` 已推送；GitHub Actions Deploy `35561739566` 成功，GitHub Pages 讀回英文產品頁後確認新版詞組已生效。
- Cloudflare Pages production 已發布，immutable deployment `3cca5158.pancadai-v11.pages.dev`、正式 `www.pancad.ai` 與 GitHub Pages 均讀回 `AI-Powered Pancreatic Cancer Detection`。
- 以 `GPTBot/1.0` 讀回正式 `robots.txt`：AI crawler 規則為 `Allow: /`，沒有 Cloudflare managed `Disallow: /` 覆蓋。


## v11.2.87（2026-09-21）— SEO／GEO／AI-AEO sitemap 與 agent discovery 強化（已部署）

### 🤖 AI／Agent discovery
- Cloudflare Pages 的 `Link` 回應標頭新增 `llms-full.txt`，讓需要完整上下文的 AI agent 可由首頁的機器可讀發現入口取得摘要版與完整版本；既有 API catalog、OpenAPI、service document、sitemap 和三語摘要連結維持不變。
- 不新增未驗證的醫療宣稱、Product／Offer schema 或非標準「AI ranking」標記；保留可見內容、canonical URL、robots 與既有結構化資料的一致性。

### 🗺️ Sitemap／回歸驗證
- `verify_site.py` 新增 sitemap 與 sitemap index 的 default namespace、重複 URL、canonical URL 集合與補充資產存在性檢查，並驗證 Content-Signal 與完整 agent-discovery Link 集合（含 `llms-full.txt`）。
- 本輪檢查確認 Drive 主來源與本機 checkout 的 713 個檔案完全同雜湊；680 個發布追蹤檔與 Cloudflare production／GitHub Pages 發布版本一致。生成素材、預覽檔與腳本保留在來源端，未視為網站發布差異。

### ✅ 發布狀態
- 功能更新已以 main commit `281c767c` 發布；Cloudflare immutable deployment `61a26dc7.pancadai-v11.pages.dev`、Cloudflare production 與正式 `www.pancad.ai` 均已讀回 `llms-full.txt` 的 `Link` 宣告與 Content-Signal。
- GitHub Pages deployment `1a38f207`（`deploy: 281c767c`）已完成；其 680 個發布追蹤檔與 source commit 完全一致。GitHub Pages 不支援 Cloudflare `_headers`，故沒有相同的 response header，仍由 robots、sitemap 與靜態 llms 文件提供發現入口。

## v11.2.86（2026-09-18）— SEO／GEO／AI-SEO sitemap 與 agent discovery 一致性（已部署）

### 🔎 Canonical sitemap
- 將 `/en/index.html` 與 `/jp/index.html` 的 sitemap URL 改為各自頁面已宣告的 canonical `/en/`、`/jp/`，避免 sitemap 與 `rel=canonical` 送出不同偏好訊號。
- `sitemap_index.xml` 的自身修改日期更新為 2026-09-18；52 個公開 URL 與各頁既有、僅於實質內容變動時更新的 `lastmod` 維持不變。

### 🤖 GEO／AI 可讀入口
- 中文完整／摘要及英日 AI 摘要同步列出 sitemap index、canonical URL sitemap 與 `auth.md`，並清楚限制公開 agent API 僅供網站健康狀態確認，不提供臨床、個資或商業資料。
- 更正 AI 摘要中的語言版本與 hreflang 說明：有翻譯對應的三語頁使用 `zh-TW/en/ja/x-default`；中文限定醫院案例只保留真實存在的 `zh-TW` 與 `x-default`。
- robots.txt 的 llms 參考網址統一為正式 canonical host `www.pancad.ai`。

### ✅ 驗證狀態
- 本機稽核確認 sitemap 52 個 URL 唯一、皆有對應檔案，HTML sitemap URL 的 canonical 一致，且 JSON-LD 無 `Product`、`Offer` 或 `AggregateRating` 商務 schema。
- 校正 `verify_site.py` 對歷史備份頁、中文限定案例與 `tel:` 連結的範圍判定後，全站靜態 verifier（JS、資源、API catalog、agent discovery、i18n、SEO/GEO structure）通過。
- 已部署至 Cloudflare Pages production 與 GitHub Pages；Cloudflare 發布內容 hash `870e2af2.pancadai-v11.pages.dev`、Git commit `cf97b29b`、GitHub Actions Deploy `35301492573` 均已讀回新版 sitemap、AI 摘要、robots 與 agent discovery headers。

## v11.2.85（2026-09-17）— News 官方影片卡防重疊修正（已部署）

### 📐 響應式版面
- News 的「PANCREASaver® 官方介紹影片上線」卡在桌機保留文字與影片雙欄；螢幕寬度低於 1024px 時提早切換為完整單欄，避免標題與 YouTube 播放器在中等尺寸互相擠壓或重疊。
- 文字欄與影片欄均設為可收縮的最小寬度，播放器固定占滿自己的格線，並在單欄時限制最佳閱讀寬度。
- `style.css` 快取版本升為 `v=122`；修正套用於中文、英文、日文 News 頁及其他共用影片區。
- 已部署至 Cloudflare Pages production；最終部署與讀回驗證記錄於 `Codex_Records/20260917_v11.2.85_video-layout-deployment.md`。


## v11.2.84（2026-09-17）— 中文站「下一步」導覽區 UI 重設計（已部署）

### 🧭 全站中文頁導覽
- 將原本無視覺層級的「下一步，找到適合您的資訊」純文字連結區，改為四張可點擊導覽卡：產品、研究文獻、導入方案與衛教資訊。
- 導覽卡加入編號、箭頭行動提示、圓角、邊框、懸浮回饋與溫暖漸層背景；平板／手機自動改為兩欄，保留足夠的觸控面積。
- 維護資訊獨立成低干擾的資訊列，讓使用者導覽與醫療免責聲明都有清晰閱讀順序。
- 中文品質樣式快取版本升為 `zh-quality.css?v=4`。
- 已部署至 Cloudflare Pages production；最終部署與讀回驗證記錄於 `Codex_Records/20260917_v11.2.84_related-navigation-deployment.md`。

## v11.2.83（2026-09-17）— 官方影片卡與共用互動 UI 優化（本機預覽）

### 🎨 News 影片卡
- 將「PANCREASaver® 官方介紹影片上線」的外層 News 卡由直角背景改為 28px 圓角、細框、柔和陰影與溢出裁切；手機版調整為 20px 圓角，與全站卡片系統一致。
- 影片說明改為輕量資訊膠囊，醫療使用提醒加入橘色導引線，並保留既有的隱私友善 YouTube facade。

### ✨ 全站共用 UI
- 影片區加入清晰的鍵盤焦點環；全站連結、按鈕與可聚焦元素使用一致的可見焦點樣式。
- `style.css` 快取版本升為 `v=121`；本輪僅修改本機，尚未部署。

## v11.2.82（2026-09-17）— 醫療器材類金質獎正式發布紀錄

### 🚀 Cloudflare Pages 正式部署
- 已將 v11.2.80–v11.2.81 的本機更新部署至 Cloudflare Pages production；最終部署版本與讀回結果記錄於 `Codex_Records/20260917_v11.2.82_award_deployment.md`。
- 正式網域 [www.pancad.ai](https://www.pancad.ai) 與部署版本的 News、Clinician、`llms.txt`、sitemap 均讀回 HTTP 200。
- 線上讀回確認：中文、英文、日文的「醫療器材類金質獎」文案、Clinician 獎項標章、AI 摘要與 sitemap `lastmod: 2026-09-17` 均為最新版。

### 📌 GitHub Pages 同步狀態
- 本機目前未持有 `yangkaichun/aiservice` 的 GitHub CLI 登入憑證，故未推送 GitHub Pages；Cloudflare 正式站已完成發布。
- GitHub Pages 待授權登入與原始儲存庫同步後再發布，避免以不明來源或未驗證版本覆寫鏡像站。

## v11.2.81（2026-09-17）— 國家藥物科技研究發展獎類別精確化（本機預覽）

### 🏆 獎項內容與三語一致性
- 中文獎項名稱統一為「獲頒國家藥物科技研究發展獎（醫療器材類金質獎）」。
- 英文同步為 `National Drug & Medical Device Research Award (Medical Device Category Gold Award)`；日文同步為「国家医薬品・医療機器研究開発賞（医療機器部門 金賞）を受賞」。
- 更新 Clinician 獎項卡、News 動態、三語 i18n fallback、圖片替代文字、首頁 `MedicalDevice` JSON-LD，以及三語 `llms.txt`／`llms-full.txt` 的 AI 摘要。
- 獎項類別依 [衛福部 2025 年得獎名單](https://www.mohw.gov.tw/dl-97683-964b1e2d-3399-43b8-b09f-407ddfa4c17e.html) 校正：PANCREASaver® 為醫療器材類金質獎。

### 🔎 SEO／AI-SEO／GEO
- 受影響的首頁、Clinician 與 News 頁面 `dateModified` 與 sitemap `lastmod` 更新為 2026-09-17，讓搜尋引擎與 AI 擷取入口取得一致且可追溯的獎項語意。

### ✅ 發布狀態
- 本輪僅修改本機 `V11` 供預覽，尚未部署至 Cloudflare Pages 或 GitHub Pages。

## v11.2.80（2026-09-17）— 官方 YouTube 影片網址更新（本機預覽）

### 🎬 影片入口
- 中文／英文／日文首頁、產品頁與 News 頁的 PANCREASaver® 官方影片統一改為 [https://youtu.be/8Vjb6hKoU4Y](https://youtu.be/8Vjb6hKoU4Y)。
- 同步更新 `VideoObject` JSON-LD、YouTube thumbnail、隱私友善 `youtube-nocookie.com` embed 與三語 `llms.txt`／`llms-full.txt` 入口。
- 知識庫引用的其他第三方影片連結維持不變。

### ✅ 驗證狀態
- 有效網站檔案已無舊官方影片 ID `ICl-3noQapM` 殘留。
- 本輪僅修改本機 `V11`，尚未部署至 Cloudflare Pages 或 GitHub Pages。

## v11.2.79（2026-09-16）— YouTube iframe CSP 允許修正

### 🔒 播放器載入修正
- 修正正式網站 Content-Security-Policy 未允許外部 iframe 的問題，新增 `frame-src` 白名單 `www.youtube-nocookie.com` 與 `www.youtube.com`。
- 保留點擊後才載入播放器的隱私友善 facade；YouTube 新影片 `ICl-3noQapM` 可在正式網域播放。

### ✅ 驗證與發布
- 本機語法與 HTML 標籤檢查通過；部署後讀回 CSP header 與三語頁面播放器。

## v11.2.78（2026-09-16）— PANCREASaver® 官方影片網址更新

### 🎬 影片來源修正
- 依公司最新發布資訊，將中文、英文、日文首頁／產品頁／News 頁的 PANCREASaver® 影片更新為 [YouTube 新網址](https://www.youtube.com/watch?v=ICl-3noQapM)。
- 同步更新 YouTube thumbnail、隱私友善 `youtube-nocookie.com` embed、`VideoObject` JSON-LD、WatchAction 與三語 `llms.txt` 入口。
- 保留既有點擊後載入播放器、三語文案與中文限定的健康台灣深耕計畫連結。

### ✅ 驗證與發布
- 通過 JavaScript 語法、HTML 標籤平衡、JSON-LD 與新影片 ID 全站檢查。
- GitHub Pages 與 Cloudflare Pages 完成部署；部署後建立本地／Google Drive 日期備份並進行 SHA-256 比對。

## v11.2.77（2026-09-16）— PANCREASaver® 官方介紹影片三語導入

### 🎬 影片內容與頁面架構
- 將公司發布的 [PANCREASaver® 官方介紹影片](https://www.youtube.com/watch?v=_OPHBmYKdSw)加入中文、英文、日文首頁／產品頁；英文首頁沿用既有 `/en/` → `/en/product.html` 導向。
- 在三語 News 頁加入置頂官方影片卡，保留現有新聞列表與中文限定的健康台灣深耕計畫連結。
- 新增隱私友善 YouTube facade：先顯示縮圖，使用者點擊後才載入 `youtube-nocookie.com` 播放器。

### 🔎 SEO／AI-SEO／GEO
- 各影片頁加入與可見文案一致的 `VideoObject` JSON-LD、縮圖、嵌入網址與 `WatchAction`。
- 更新 `llms.txt`、`en/llms.txt`、`jp/llms.txt` 與 `llms-full.txt`，補充三語影片入口與醫療使用界線。
- 相關頁面 `dateModified` 更新為 2026-09-16，CSS／i18n query version 同步升版。

### ✅ 驗證與部署
- `node --check`、HTML 標籤平衡、JSON-LD 解析、影片 ID／嵌入網址檢查通過。
- 本機瀏覽器已驗證英文與日文影片點擊載入播放器，中文 News 置頂卡與三語文案正常。
- 本次版本已完成 GitHub Pages 與 Cloudflare Pages 部署，並同步至 Google Drive 的 `16_Pancad.ai/V11` 鏡像。

## v11.2.76（2026-09-11）— 新版主視覺移至患者頁首張圖

### 🎨 位置修正
- 依線上檢視回饋，中文／日文首頁恢復原本的 `patient_cjk_hero_rightspace` 固定背景與晨光影片行為。
- 將新版 `hero_cjk_rs_01_v2` 套用至 `/patient.html` 與 `/jp/patient.html` 的第一張 Hero 圖，並同步更新 OG／Twitter 預覽圖。
- 患者頁維持 480px → JPG／HD → 4K（3840×2160）依網路速度漸進載入；英文首頁與英文患者頁維持原設計。
- 快取版本更新為 `style.css?v=119`、`main.js?v=116`、`zh-quality.css?v=3`。

### ✅ 驗證與部署狀態
- 中文／日文首頁與患者頁已完成本機瀏覽器驗證：首頁回復舊 Hero，患者頁首張圖載入新版 4K，手機載入新版 HD。
- `node --check js/main.js`、HTML 標籤平衡、`verify_site.py` 與 `git diff --check` 通過後部署。
- Git commit：`20560e9d`；GitHub Actions Deploy run `34567645714`（success），GitHub Pages build run `34567691353`（success）。
- Cloudflare Pages：`1ce0a980`；Cloudflare hash、`pancadai-v11.pages.dev`、正式 `www.pancad.ai` 與 GitHub Pages 讀回首頁／患者頁及新版資產均為 HTTP 200；正式患者頁實際載入 `hero_cjk_rs_01_v2_4k.webp`，手機載入 HD。

---

## v11.2.75（2026-09-11）— 中文／日文首頁套用新版 CJK 主視覺

### 🎨 首頁 Hero 修正
- 線上檢視發現首頁首屏仍由 `patient_cjk_hero_rightspace` 與舊 `hero_morning` 影片提供背景；先前新版 `hero_cjk_rs_01_v2` 僅套用在背景池，因此首頁看不到新構圖。
- 中文與日文首頁改用 `hero_cjk_rs_01_v2`，低解析度（480px）→ JPG／HD → 4K（3840×2160）依網路速度漸進載入。
- 中／日首頁移除舊晨光影片層，避免影片播放後覆蓋新版圖片；英文首頁影片與患者頁 hero 維持原設計。
- 更新 OG 圖片、preload 路徑與 `style.css?v=118`、`main.js?v=115`、`zh-quality.css?v=2`，同步清除舊行動版覆蓋規則。

### ✅ 驗證與部署狀態
- 新增 `assets/hero_cjk_rs_01_v2_480.webp`（480×270）；主視覺 JPG／HD／4K 資產格式與尺寸檢查通過。
- `node --check js/main.js`、HTML 標籤平衡、`verify_site.py` 與 `git diff --check` 通過後部署。
- Git commit：`0916e42a`；GitHub Actions Deploy run `34566928090`（success）。
- Cloudflare Pages：`220a2f08`；Cloudflare hash、`pancadai-v11.pages.dev`、正式 `www.pancad.ai` 與 GitHub Pages 讀回首頁／日文首頁及新版資產均為 HTTP 200，且 HTML 使用 `main.js?v=115`、`style.css?v=118`。

---

## v11.2.74（2026-09-11）— 中文主視覺 hero_cjk_rs_01 重構

### 🎨 圖片與快取
- 重新生成 `hero_cjk_rs_01`：改為河岸公園中兩位東亞女性同行，人物集中右側，左側保留大面積乾淨留白，避免文字區被人物或設備干擾。
- 更新 640px、HD 與 4K UHD（3840×2160）版本；4K 使用本機 SeedVR2 超解析，WebP quality 92。
- 以 `hero_cjk_rs_01_v2.*` 版本化檔名提供四種解析度，並將全站 `main.js?v=114` 更新，避開既有 CDN 對原檔名的舊快取。

### ✅ 驗證
- 新版 JPG／WebP 均通過尺寸與格式檢查；`node --check js/main.js`、`git diff --check`、`verify_site.py` 通過。
- 中文／日文背景池仍維持 10 秒輪替與漸進載入，其他語系資產與頁面不變。
- Git commit：`8e225571`；GitHub Actions Deploy `34565460071` 成功。
- Cloudflare Pages `pancadai-v11` deployment `ffd1094f`；正式網域與 GitHub Pages 的中文首頁、新版 `hero_cjk_rs_01_v2_4k.webp` 均讀回 HTTP 200，4K 資產確認為 3840×2160。

---

## v11.2.73（2026-09-11）— 主視覺 4K 超解析更新

### 🎨 圖片品質
- 以本機 SeedVR2 diffusion super-resolution 重新處理 18 張剛生成的中／英／日主視覺與患者頁 hero 圖。
- 所有新版 `_4k.webp` 均為 3840×2160（4K UHD），保留原有右側人物構圖與左側文字留白；以 WebP quality 92 輸出，供快速網路桌面環境的漸進載入使用。
- 低解析度、HD 與 4K 檔名及載入順序維持不變，2G／省流量與行動裝置仍優先使用較小檔案。

### ✅ 驗證
- 18 張輸出逐一確認為 3840×2160、RGB；抽樣檢查中文、英文與患者頁構圖無人物或文字留白異常。
- 將更新後的 WebP 資產納入全站資產檢查與部署讀回，並重新確認頁面載入不受影響。
- Git commit：`bc6c64b1`；GitHub Actions Deploy `34558023037` 成功。
- Cloudflare Pages `pancadai-v11` deployment `bd9eab19`；`https://pancadai-v11.pages.dev/`、`https://www.pancad.ai/` 與 GitHub Pages 英文產品頁讀回 HTTP 200，18 張新版 4K 資產皆為 `image/webp` 且 HTTP 200。

---

## v11.2.72（2026-09-11）— 篩檢數據與自適應 4K 圖片載入

### 🔧 內容與效能
- `/screening.html`「累積判讀人次」由 `300+` 更新為 `2000+`；英文與日文版本維持既有 2,000+ 口徑。
- 背景池、患者 hero、晚餐情境與固定 CT 圖改為低解析度先顯示，再依網路狀態逐級載入中尺寸、HD 與 4K UHD（3840×2160）版本。
- 2G／省流量模式只保留低解析度；3G 載入 HD；4G／Wi-Fi 在桌面閒置時再載入 4K，任一高解析度檔案失敗會保留已顯示的低解析度版本。
- 新增 32 個本機 4K WebP 資產，並將全站 `main.js?v=112` 快取版本更新，避免瀏覽器沿用舊載入策略。

### ✅ 驗證
- `node --check js/main.js`、`git diff --check` 通過；screening DOM 確認顯示 `2000+`。
- 本機瀏覽器讀回確認背景先載低圖，快速網路桌面環境後續升級至 `_4k.webp`。

---

## v11.2.71（2026-09-11）— 多語系桌面主視覺版面與部署

### 🎨 視覺與版面
- 中文／日文頁面改用 CJK 右側留白臨床場景，英文頁面改用國際版右側留白臨床場景；文字區保留清楚對比，避免人物與螢幕被文字方框遮擋。
- 患者旅程頁同步使用中日／英文專用 hero poster、480px 與 HD WebP 資產；英文與中日文語系的輪播素材分開載入。
- 全站 `style.css?v=117`、`main.js?v=111` 更新快取版本，避免瀏覽器沿用舊構圖。

### ✅ 版面驗證與部署
- 版面審核：45 個頁面 × 320／390／768／1024／1280／1440px，文字覆蓋、水平溢出、裁切與圖片載入問題皆為 0。
- `node --check js/main.js`、`git diff --check`、`verify_site.py` 均通過；`verify_site.py` 僅保留既有 education／case-study hreflang 警示。
- Git commit：`48b928e5`；GitHub Actions Deploy `34551959205` 與 Pages build `34551998901` 均成功。
- Cloudflare Pages：`pancadai-v11` deployment `bb00e454` 已完成；正式網域、Cloudflare deployment URL、GitHub Pages 入口與新增圖片資產均讀回 HTTP 200。
- Cloudflare 主網域的 `robots.txt` 仍含 Managed Content 對部分 AI crawler 的 edge `Disallow`，屬平台層設定，與 repo 內的搜尋可爬取標記分開記錄。

---

## v11.2.70（2026-09-10）— SEO／AI-SEO／GEO 結構優化與部署完成

### 🔧 優化內容
- 建立中英日分語系機器可讀摘要：`/llms.txt`、`/llms-full.txt`、`/en/llms.txt`、`/jp/llms.txt`，補上搜尋術語、研究來源、法規狀態、直接問答與醫療解讀界線。
- 中英日首頁加入可見 FAQ，並讓 FAQPage JSON-LD 的問題與答案逐字對齊；同步修正各語系 JSON-LD 的 canonical URL、`inLanguage`、BreadcrumbList、MedicalWebPage 與 MedicalDevice 資訊。
- `_headers`、`robots.txt` 補齊語系摘要的 agent discovery；sitemap 及 sitemap index 統一 `www.pancad.ai` canonical host，52 個 URL 的 `lastmod` 更新至 2026-09-10。
- 將 AI 搜尋摘要中的全球首創、保證式偵測與未經證實的 PACS 自動化敘述改為可查證、以醫師複核為中心的產品定位；英文與日文頁面仍不含中文版「健康台灣深耕計畫」連結或內容。

### 🚀 部署與讀回
- Git commit：`2ebd2f4f`（`feat(v11): optimize SEO AI-SEO and GEO metadata`）。
- GitHub Pages：Actions Deploy run `34443546162`，結果 `success`；讀回 `/new_pancadai/v11/en/`、`/jp/`、兩份語系 `llms.txt`、`robots.txt`、`sitemap.xml` 均為 HTTP 200（GitHub Pages 快取驗證使用 `?v=2ebd2f4f`）。
- Cloudflare Pages：`pancadai-v11` deployment `35375f32`，結果成功；`https://www.pancad.ai`、`https://pancadai-v11.pages.dev` 及 deployment URL 的中英日頁面、摘要、robots、sitemap 均讀回 HTTP 200。
- 公開讀回確認：英文與日文首頁含 `id="faq"` 且沒有 `deep-plan`；中文首頁保留 `/deep-plan/`；`/en/llms.txt` 與 `/jp/llms.txt` 均可直接取得。
- Cloudflare 主網域的 `robots.txt` 仍包含 Cloudflare Managed Content 對部分 AI crawler 的 edge `Disallow` 規則；這是平台層設定，與本次 repo 的搜尋可爬取標記分開記錄。

## v11.2.69（2026-09-10）— 英文美式文案與中文限定深耕計畫

### 🔧 文案與語系調整
- 英文頁面與 EN i18n 字典改以美國醫療網站常用語氣：統一使用 AI-assisted review、radiologist review、under 2 cm、multicenter 等表述，並移除世界第一、保證式偵測、AI 守護與過度療效暗示。
- 英文產品、臨床證據、健檢導入、衛教、病患旅程、出版品、法規、專利、新聞與公司介紹頁同步修正靜態備援文字、metadata、Open Graph、JSON-LD 與英文摘要。
- 英文頁面的靜態 fallback 與 i18n 字典逐一對齊，並修正 Editorial、Privacy、Terms 頁載入錯誤語系字典的問題。
- FDA Breakthrough Device Designation 與 510(k) 狀態明確標示：2026 年 7 月已送件、目前審查中，尚未取得美國上市 clearance；保留台灣 TFDA 許可證與可查證研究數據。
- 「健康台灣深耕計畫」僅保留中文版頁面與 `/deep-plan/`；英文 `/en/` 與日文 `/jp/` 頁面移除所有區塊及連結，日文共用字典鍵也清空以避免後續共用元件誤顯示。
- 內容字典同步更新快取版本參數，讓部署後的瀏覽器載入最新英文文案與語系設定。

### ✅ 本機驗證
- 全部 `js/*.js` 通過 `node --check`。
- `git diff --check` 通過；英文與日文 HTML 可由 BeautifulSoup 解析。
- `/en/`、`/jp/` HTML 搜尋 `deep-plan`、`深耕計畫`、`健康台灣` 均無命中；中文版內容與深耕入口保留，僅同步快取版本參數。
- 本輪只完成本機修改與驗證，尚未部署。

## v11.2.68（2026-09-10）— 英文產品頁臨床主視覺更新

### 🎨 視覺調整
- 英文 `product.html` 首屏移除 CT 掃描機背景，改用擬真臨床影像判讀室場景。
- 右側醫療工作站螢幕呈現腹部 CT 軸位影像，左側保留低細節深色留白，讓英文 hero 文字方框不遮住醫師與螢幕主視覺。
- 新增 `assets/product_hero_clinical.jpg`（1280×720）與 `assets/product_hero_clinical_hd.webp`（1672×941）；原始生成檔保留於 `assets/_gen_v11/`。
- 英文 hero 桌面版改以 `background-position: 75% center`、文字方框縮至 780px；手機版回到中央裁切，保留閱讀性與人物構圖。
- 全部英文頁同步升級 `en-us.css?v=7`，避免快取舊版構圖規則。

### ✅ 驗證
- 已以桌面／手機視口檢查背景裁切、文字方框、人物與腹部 CT 螢幕位置。
- GitHub commit `f5827fcf`、Deploy `34438700183`、Pages build `34438745618`；Cloudflare deployment `f6c8cba3` 均已成功。

## v11.2.67（2026-09-09）— 修正瀏覽器語系自動導向優先級

### 🔧 修正
- 移除 `pancad-manual-lang` localStorage 對首頁自動導向的覆蓋；根首頁每次依目前瀏覽器／OS 主要語言重新判斷。
- 日文導向 `/jp/`；英文、繁中與其他語言導向 `/en/`。
- 僅在網址明確帶 `?lang=zh` 時保留根首頁中文入口。
- `language-entry.js` 與全站 `i18n.js` cache-busting 版本同步更新。

### ✅ 驗證
- Playwright 在殘留舊 localStorage（en／ja／zh）情境下，仍依 `ja-JP → /jp/`、其他語系 → `/en/`。
- `node --check` 與 `git diff --check` 通過。
- GitHub Deploy `34330908787`、Pages build `34330971294`、Cloudflare deployment `b1891cae` 均已成功。

## v11.2.66（2026-09-09）— 首頁瀏覽器語言自動導向

### 🔧 行為調整
- 首次進入根首頁時讀取瀏覽器／OS 的主要語言：日文（`ja`）導向 `/jp/`；英文及其他語言導向 `/en/`。
- 使用者手動選擇語言後以 localStorage 記住選擇；選擇繁中會以 `?lang=zh` 回到根首頁並略過自動導向。
- 英文入口保留 query string 與 hash，導向產品首頁時不遺失來源參數。

### ✅ 驗證
- Playwright locale 測試：`ja-JP → /jp/`、`en-US/zh-TW/fr-FR → /en/product.html`。
- 手動繁中選擇後重新進入根首頁維持中文。
- `node --check`、HTML 標籤平衡檢查通過。
- GitHub commit `518c998b`、Deploy run `34300208755`、Pages build `34300259170`；Cloudflare deployment `e33b4572` 均已成功。

## v11.2.65（2026-09-09）— 語言切換地球圖示

### 🔧 介面調整
- 在全站桌面版語言下拉按鈕左側加入地球圖示，讓語言切換入口更容易辨識。
- 圖示採裝飾性 CSS pseudo-element，不改變語言按鈕的文字、鍵盤操作或 i18n 路由邏輯。
- 全站 47 個載入共用 `style.css` 的 HTML 頁同步升版 query string，避免瀏覽器快取舊樣式。

### ✅ 驗證
- `git diff --check` 通過。
- 中文、英文、日文頁均保留既有語言下拉選單與 `/en/`、`/jp/` 導向行為。
- 本輪僅完成本機程式變更，尚未部署。

## v11.2.64（2026-09-08）— 胰臟癌 AI／PDAC／醫學影像 SEO、AI-SEO、GEO 語意架構（Cloudflare＋GitHub Pages 已部署）

### 🔧 優化
- 以搜尋意圖建立中文與英文頁面分工：首頁（疾病與產品總覽）、產品（CT 醫學影像 AI）、健檢中心（AI 健檢中心導入）、醫療機構（臨床證據）、期刊論文（PDAC／研究）、衛教（症狀與患者問題）。
- 更新 6 個中文頁與 6 個英文頁的靜態／動態 title、description、Open Graph、JSON-LD 與可見首段，涵蓋「胰臟癌、胰腺癌、胰臟腺癌、胰臟癌 AI、AI 胰臟癌、AI 健檢中心、AI 醫學影像、PDAC、pancreatic cancer AI、medical imaging AI」等自然語意變體。
- `llms.txt`／`llms-full.txt` 新增中英術語對照、頁面對應與醫療解讀界線；此為可選的機器可讀摘要，不宣稱 Google 排名效果。
- 保持 FAQ／結構化資料與可見內容一致，未新增關鍵字堆砌頁，也未新增不具事實依據的搜尋量或療效宣稱。

### 📚 研究依據
- Whoops SEO 文章：搜尋意圖、內容完整度、技術可爬取性、權威與持續監測的自然流量循環。
- Google Search Central：AI features 沿用既有 SEO 基礎；沒有特殊 AI 標記捷徑，重要內容需在可爬取文字中，`llms.txt` 不是 Google 必要排名訊號。
- 關鍵字群以目前 SERP 語彙與本站已發表 PubMed／Radiology 研究術語整理；未把搜尋量當成已驗證事實，後續以 Search Console 查詢與頁面表現校正。

### ✅ 本輪驗證狀態
- `node --check`、JSON-LD parser、`check_tags.py`（中文 19／英文 17／日文 14）、sitemap XML 與 `git diff --check` 通過。
- `verify_site.py` 僅保留既有 `education 2.html` 備份檔與歷史案例頁 hreflang 警告，未新增本輪頁面錯誤。
- Cloudflare Pages：部署版本 `043c5143`，`pancadai-v11.pages.dev`、`www.pancad.ai` 與 `llms.txt` 回應 HTTP 200。
- GitHub Actions：`Deploy` run [34197219768](https://github.com/yangkaichun/aiservice/actions/runs/34197219768) 與 Pages build run [34197290982](https://github.com/yangkaichun/aiservice/actions/runs/34197290982) 均成功；兩個 v11 路徑讀回新 title、`llms.txt` 與 sitemap HTTP 200。

## v11.2.63（2026-09-08）— llms.txt discoverability reference（Cloudflare Pages＋GitHub Pages，已部署）

### 🔧 修正
- 在 `robots.txt` 加入 `LLMs-Txt: https://www.pancad.ai/llms.txt` 明確參照。
- 在 sitemap 列出的 50 個正式 HTML 頁加入 `rel="alternate"` 的 `llms.txt` 連結，並在 Cloudflare Pages `_headers` 加入 HTTP `Link: ... rel="describedby"`。
- 保留 Cloudflare Managed Content 的 AI crawler policy；GPTBot、Google-Extended、CCBot、Bytespider、Amazonbot 的 edge 封鎖仍需在 Cloudflare AI Crawl Control／Bot 設定中另行決定，不以靜態檔覆寫。

### ✅ 驗證
- 50 個正式 sitemap HTML 頁均有 llms.txt reference。
- `llms.txt`／`llms-full.txt` 回應 200、`text/plain`；malformed `<meta>` 為 0、JSON-LD 解析錯誤為 0。
- Cloudflare Pages 與 GitHub Pages 均已部署；兩個 GitHub Pages v11 路徑與 Cloudflare production 均讀回 200。Drive mirror 已同步。

## v11.2.62（2026-09-08）— SEO／AI-SEO／GEO metadata 與 AI 搜尋爬蟲修正（Cloudflare Pages production，已部署）

### 🔧 修正
- 修正中文／日文正式頁共 27 個 `og:image` `<meta>` 標籤缺少結尾 `>` 的 HTML 結構問題，避免 Open Graph 與後續 Twitter metadata 被社群解析器誤合併。
- `robots.txt` 明確允許 `OAI-SearchBot`，將 ChatGPT Search 的搜尋爬取與 `GPTBot` 的模型訓練爬取分開管理；保留既有 `ai-train=no` 與 `ai-input=no` 內容政策，不擅自改變授權意願。

### ✅ 驗證
- 正式 HTML 頁的 malformed `<meta>` 掃描為 0。
- 既有 JSON-LD 解析、JavaScript syntax、資源與 i18n 驗證持續通過（verifier 僅保留已知 API／備份檔誤報）。
- 本輪內容已同步至 `16_Pancad.ai/V11`，由 `main` push 觸發 GitHub Pages deploy；Cloudflare Pages production 已部署且 production domains 讀回 HTTP 200。

## v11.2.61（2026-09-08）— 三語版面複驗修正：en/jp 導覽斷點＋footer/統計帶/知識庫 RWD（全站 50 頁已部署）

### 🎯 稽核方法
- Playwright Chromium DOM 幾何：50 頁（zh 19＋en 17＋jp 14）× 320/390/768/1024/1280/1440 ＝ 300 情境；修正前後各一輪，最終 summary **0 問題**（零水平溢出、零文本裁切、零破圖、零 pageerror）。
- 本機 Ollama qwen2.5vl 視覺複查關鍵區塊；zh/en/jp 共用 `css/style.css` 新增規則皆 **lang-scoped**（`html[lang="en"]/ja`），zh 主站視覺不受影響。

### 🧭 en/jp 導覽列（31 頁，實測重災區）
- 根因：收合斷點只有 820px，en 9 連結需 ~1185px、jp 10 連結＋CTA 需 ~1210px → 1024px 水平溢出（en 167px／jp 55–186px）；320px 溢 31px（CTA＋lang 殘留 ＋ logo 無 width 屬性寬 271px）。
- 修正：style.css 新增 `@media(max-width:1200px)` lang-scoped——`.nav-links .nav-a`＋`.lang` 隱藏、burger 顯示 44px、logo `width:min(240px,calc(100vw - 132px))`（對齊 zh-quality.css 手法）；1201px 以上維持全展開。
- 實測：320/1024/1100/1150/1200 零溢出；1210/1280 nav-a 全數可見。

### 🔢 統計數字帶（v622）
- ja：inline `font-size:84px` 壓過 stylesheet RWD ＋ 日文字型全形數字 → 卡片撐破容器（390px 溢 148px、768px 右緣卡片被切）→ `html[lang="ja"] .v622-num` 換拉丁等比字型（Helvetica/Arial，CJK 回 ja）＋ ≤860px `font-size:clamp(46px,13vw,60px)!important`（!important 蓋 inline）。
- en：`2,000+` 84px nowrap 在 ≤380px 溢 9px → ≤380px `clamp(40px,13vw,72px)!important`。
- zh 半寬數字不受影響；修正後 390/768 皆零溢出。

### 📄 其他 RWD 裁切
- en/jp footer 320px：§27 `.footer-col:last-child p/p a` nowrap（specificity 0,3,2）使地址列右溢 40px → ≤560px 以同級＋lang 前綴規則改 `white-space:normal;overflow-wrap:anywhere`。
- en resources hero 320px：標題無斷點 token（PANCREASaver®）min-content 撐破 `.wrap`（右溢 26px）→ ≤640px `.hero-panel *{overflow-wrap:anywhere}`（⚠️ break-word 不縮 min-content，必須 anywhere）。
- zh education 知識庫：未載入 `<img width:100%>` 以預設 300px 寬撐破 2 欄 grid → grid 改 `repeat(2,minmax(0,1fr))`／≤640 `minmax(0,1fr)`。
- zh education 摘要資料：2 篇 vocus 文章 abstract 開頭黏 youtube URL 造成 line-clamp 裁切 → `assets/data-pancreas-kb.json` 與 education.html 內嵌 `__KB__` 同步移除 URL 前綴。

### 📌 版本與驗證
- `css/style.css?v=` 全站 46 頁各自 +1（zh→99/100、en→114/115、jp→98、deep-plan→98）；education 2.html 備份檔維持 v96 未動。
- `node --check` 全 js ✅；check_tags zh 19＋en 17＋jp 14 全平衡 ✅；kb JSON 50 篇 parse ✅；git diff --check ✅。
- 部署：GH Pages（雙路徑）＋Cloudflare Pages production；三平台讀回確認 `style.css?v` 新版本號。

---

## v11.2.60（2026-09-08）— 中文站品質、SEO／GEO／AI-SEO 與手機效能

- 範圍：19 正式中文頁；en/、jp/ 與既有共用 CSS/JS 保持 byte-identical。
- 校正 metadata／OG／runtime i18n、公司／醫院實體、頁面類型與麵包屑；FAQ 比對完整問答；5 篇文獻使用實際標題與 DOI 的 ScholarlyArticle。
- 四醫院頁補原文出處、手機原生導覽、對比度、publisher 聲明；臺大諮詢電話加分機，服務時間維持平日 09:00–17:00。
- 深耕頁修正 canonical／OG／schema 與療效保證式文案。新增相關內容導航，llms／sitemap 同步。
- 手機首頁避免下載隱藏影片，修正背景圖與 preload 不一致；修正 320／1024px 導覽溢出，頁尾層級及觸控目標。
- Chromium 19頁×5寬度共95情境無水平溢出；38情境 metadata／FAQ／pageerror 全過；WebKit 抽驗4頁；no-JS 抽驗4頁。
- Lighthouse 本機 mobile：首頁 97／100／100（Performance／Accessibility／SEO），LCP 2.6s；博田 99／100／100。僅代表本機實驗室，不是 field CWV 或排名保證。
- 完整驗證與限制：[references/seo-quality-20260908.md](references/seo-quality-20260908.md)。使用者授權直接雙部署、Drive checksum 備份及 Telegram 通知；各端讀回於執行紀錄確認。自動同步排程維持暫停。

## v11.2.58（2026-09-07）— zh 全站 SEO/AI-SEO/GEO 加強（健檢中心頁＋頁內醫院為重點；英/日版未更動）

### 🎯 健檢中心頁（screening.html）重點強化
- 新增「常見問題」可見區（5 題：人工智慧胰臟分析檢查哪裡做／哪些高階健檢中心已導入／要不要多照一次 CT／導入需多久（對齊 HowTo 四週）／AI 判讀=確診嗎），答案含站內連結（ntuh／ntuh-cancer／parkone／fju 案例頁）——GEO 直接引用素材＋內部連結。
- head 新增 FAQPage JSON-LD（@id screening.html#faq，5 題與可見逐字一致）——FAQ schema／可見內容 parity 補齊（HowTo 早已在）。
- 導入實例區（v11.2.57 追加台大 2 卡）同步為本頁 GEO 主體。

### 🏠 首頁（index.html）FAQ schema 可見化
- 原本 FAQPage schema 7 題僅存在 JSON-LD、頁面無可見對應 → 新增「常見問題」可見區（7 題與 schema 逐字一致，樣式沿用 .faq-item，main.js 既有切換邏輯）。

### 🏥 案例頁實體補齊
- fju-st-lukes-case-study.html：@graph 新增 MedicalOrganization（輔仁大學附設醫院聖路加健康管理中心：地址貴子路69號15樓／電話／信箱／官網）——與 parkone（博田）、ntuh 兩頁同構。

### 📋 其他
- sitemap screening lastmod→2026-09-07；llms.txt／llms-full.txt 加「人工智慧胰臟分析檢查哪裡可以做？」直接回答 bullet（含專線與四家單位）。
- en/、jp/ 未更動（使用者指示）；本批 = index.html／screening.html／fju-st-lukes-case-study.html／sitemap.xml／llms*.txt／CHANGELOG。

## v11.2.57（2026-09-07）— 新增臺大醫院／台大癌症醫院頁＋案例頁 FAQ schema 對齊 SEO/GEO（本機完成，待部署）

### 🆕 新頁面（zh-only，英/日版未更動）
- `ntuh-case-study.html`（臺大醫院）：人工智慧胰臟分析檢查登陸頁——hero＋stats＋why(3卡)＋workflow(5步，首步撥打專線)＋預約方式區(電話 02-2312-3456 轉 263356／週一至五 09:00–17:00／告知有意願即由專人安排)＋evidence(TFDA+論文數據)＋醫師諮詢清單＋FAQ 4題＋CTA 聯絡卡。JSON-LD @graph：MedicalWebPage/Article/Breadcrumb/FAQPage(4題=可見)/Organization/Service/**MedicalOrganization（國立臺灣大學醫學院附設醫院，地址中山南路7號、官網 ntuh.gov.tw）**。
- `ntuh-cancer-case-study.html`（台大癌症醫院＝臺大醫院癌醫中心分院）：同版型，地址基隆路三段155巷57號、官網 ntucc.gov.tw、MedicalOrganization 全名「國立臺灣大學醫學院附設醫院癌醫中心分院」＋alternateName(台大癌症醫院/台大癌醫)。
- 兩頁：canonical/hreflang(zh-TW+x-default)/OG/twitter/datePublished+Modified 2026-09-07、FAQ schema 與可見 <details> 逐字一致（4/4）、tel:+886223123456 CTA。

### 🔍 SEO/AI-SEO/GEO（案例頁修正）
- parkone（博田）：FAQPage schema 原 2 題與可見 3 題不符（schema 有頁面未顯示之題目）→ 對齊可見 3 題逐字；title/og/JSON-LD name 加「博田國際醫院」全名；meta/og description 加高雄左營地緣訊號；@graph 新增博田 MedicalOrganization 節點（名稱/官網/電話/信箱/地址，內容與聯絡卡一致）。
- fju（輔大）：FAQPage schema 對齊可見 3 題；datePublished/Modified→2026-09-07。
- sitemap.xml：52 URL（+ntuh 兩頁；fju/parkone lastmod→09-07）；llms.txt／llms-full.txt：導入案例＋2 bullets＋URL 口徑 52（主站 19＋EN 17＋JP 14＋case-study 2）。

### ⚠️ 狀態
- en/、jp/ 內容完全未更動（使用者指示）；auto-sync cron（pancad 每日 9:00、vocus every 6h）維持 paused，待部署完成後依指示恢復。
- 部署內容：zh 頁 4 案例頁＋sitemap/llms/CHANGELOG。
- 追加：健檢中心頁（screening.html）導入實例區新增臺大醫院／台大癌症醫院 2 卡入口（標題改「台大體系、博田與輔大，已把 AI 帶進檢查第一線」）。

## v11.2.56（2026-09-07）— 部署 v11.2.52–55 全批上線（已部署）

### 🚀 本次部署內容（一次 commit 涵蓋）
- v11.2.52：sitemap 50 URL／案例頁 JSON-LD org＋service 節點／case-study EN head／llms 案例節（2026-09-04 累積）
- v11.2.53：parkone 頁 CTA 聯絡卡（地址/電話/信箱＋FAQ 洽詢管道）
- v11.2.54：parkone 討論區博田聯絡卡
- v11.2.55：parkone 整頁精緻化（workflow 流程帶＋討論區 fju 式兩欄＋section 節奏）
- 共用 css/b2c-health.css（?v=7）、fju 頁 CSS 版本同步

### ✅ 部署驗證
- Git push → GH Actions deploy（v11 雙路徑）completed success
- Cloudflare `wrangler pages deploy` production 讀回
- 三平台 curl 讀回：parkone workflow/discuss/聯絡卡標記、css?v=7、sitemap 50、llms 一致

### 📌 備份
- Google Drive 16_Pancad.ai/V11 rsync -ac checksum 同步完成（SHA-256 抽查一致）

## v11.2.55（2026-09-07）— parkone 案例頁版面整頁精緻化，對齊 fju 視覺層級（v11.2.56 已部署）

### 🎨 結構調整（parkone-case-study.html，對照 fju-st-lukes-case-study）
- **補「The workflow」流程帶**：Why it matters 後插入 5 步驟 b2c-flow（健康檢查諮詢→顯影後腹部 CT→AI 輔助分析→醫師判讀與諮詢→後續安排），與 fju 同款灰底流程帶（515px 同高）。
- **討論區改 fju 式左右兩欄**：原 2×2 四卡（2 風險卡＋重要提醒＋博田聯絡卡）→ 左欄「哪些情況可以先諮詢醫師？」標題＋6 條清單＋提醒註記、右欄博田國際健康管理中心白色聯絡卡（地址/電話/信箱＋按鈕）——版型、卡片樣式與 fju 聖路加卡一致。
- **Section 明暗節奏**：改為 Why(白)→workflow(灰)→evidence(白)→discuss(灰)→FAQ(白)→CTA，與 fju 逐區同構（DOM 實測各區 y/高度與 fju 一致）。

### ✅ 驗證／狀態
- check_tags 全站 17 頁平衡；Playwright 1440/768/390 零 pageerror、零水平溢出；workflow 5 步、discuss ≤1024 收 1 欄；內容完整性掃描零遺漏（地址/電話/信箱/數據/免責全保留）；本機 qwen2.5vl 檢視流程帶與討論區整齊、卡片文字無切裁。
- 未 commit／push／deploy；auto-sync cron 暫停中（延續 v11.2.52–54 未部署狀態）。
## v11.2.54（2026-09-07）— parkone 案例頁「For your discussion with a doctor」區加入博田聯絡卡（本機，未部署）

### 📞 parkone-case-study.html
- 「哪些情況可以先諮詢醫師？」（For your discussion with a doctor）區三張風險卡下方新增白色 `.b2c-card`「博田國際健康管理中心」聯絡卡：地址 高雄市左營區博愛二路100號／電話 (07) 556-2217／信箱 wellness@parkonehealth.tw＋「前往中心官方網站」按鈕——比照 fju-st-lukes-case-study 同區的「聖路加健康管理中心」卡樣式（fju 頁已有該卡，本次僅補 parkone 對稱）。

### ✅ 驗證／狀態
- Playwright 1440／390：零 pageerror、零水平溢出；卡完整顯示（390 下寬 346 高 293），本機 qwen2.5vl 檢視文字無切裁無重疊；check_tags 全站 17 頁平衡。
- 未 commit／push／deploy；auto-sync cron 暫停中（延續 v11.2.52/53 未部署狀態）。

## v11.2.53（2026-09-07）— 博田案例頁加入博田國際健康管理中心聯絡資訊（本機，未部署）

### 📞 parkone-case-study.html（博田高階健檢登陸頁）
- CTA 區塊（.b2c-cta）下方新增 `.b2c-contact` 聯絡卡：地址 高雄市左營區博愛二路100號／電話 (07) 556-2217（tel:+88675562217）／信箱 wellness@parkonehealth.tw（mailto）——內容與博田官方 wellness.parkonehealth.tw 網站實抓一致。
- FAQ「如何了解博田健檢方案？」答案補直接洽詢管道（地址／電話／信箱）。
- dateModified（meta＋JSON-LD MedicalWebPage）2026-09-04 → 2026-09-07。

### 🎨 共用 CSS（css/b2c-health.css，兩案例頁共用）
- 新增 `.b2c-contact`／`.b2c-contact-grid`／`.b2c-contact-item`／`.b2c-mail` 規則（深藍 CTA 帶內半透明卡片，桌面 3 欄、≤1024 單欄）；`?v` 6→7 兩頁同步（parkone＋fju）。

### ✅ 驗證／狀態
- Playwright 1440／390：零 pageerror、零水平溢出；3 卡桌面 3 欄／手機 1 欄，本機 qwen2.5vl 檢視無重疊；JSON-LD parse OK。
- 未 commit／push／deploy；auto-sync cron 暫停中（延續 v11.2.52 未部署狀態）。

## v11.2.52（2026-09-04）— sitemap.xml 更新＋案例頁 SEO/AI-SEO/GEO 優化（本機，未部署）

### 🗺️ Sitemap（48 → 50 URL）
- 新增 `case-study/pancreasaver_case_study.html` 與 `PANCREASaver_High-End_Health_Screening_Case_Study.pdf`；screening（zh）、兩案例頁 lastmod 更新 2026-09-04。
- 程式驗證：50 URL 全唯一、default namespace 無 ns0、XML parse 通過；llms.txt「收錄 48 URL」口徑改 50（主站 17＋EN 17＋JP 14＋case-study 2）。

### 🧩 案例頁 JSON-LD（parkone / fju）
- @graph 補 `Organization（#organization：仲智數位健康 PanCAD.ai 地址電話）`＋`Service（#service：PANCREASaver® AI 輔助判讀服務）`節點——原本 Article publisher／MedicalWebPage about 的 #organization／#service 是懸空 @id，現在解析完整（6 nodes／頁）。

### 🌐 case-study EN 頁 head（原只有 <title>）
- 補 meta description／robots index,follow／author／datePublished/Modified／canonical／og:article（title/desc/url/locale en_US）／twitter:card；title 改為敘事性。

### 🤖 llms / AI-SEO
- `llms.txt`：兩則中文案例 bullet 集中為「## 導入案例（Case Studies）」節＋補 EN 頁／PDF 兩條（原 bullet 散落在衛教資源與語言區）。
- `llms-full.txt`、`en/llms.txt` 各補 EN case-study 連結。

### ✅ 驗證／狀態
- verify_site.py 全綠（JS syntax／1620 refs／API catalog／agent discovery／i18n keys／SEO-GEO structure）；check_tags 主站 16＋case-study 1 平衡；sitemap 50 唯一且含案例 4 URL。
- 未 commit／push／deploy；auto-sync cron 暫停中。

## v11.2.51（2026-09-04）— 版權符號 © 上標（全站三語，已部署）

### ✏️ 版權列
- 46 頁 footer `foot_copy` 版權列與 9 頁法律頁（privacy/terms/editorial 三語）結尾的 © 改為 `<sup>` 上標小字；© 移到 i18n span 外（避免 apply() 以字典 textContent 覆寫時失去上標），字典 `i18n-common.js` 三語 foot_copy 同步移除前綴 ©。
- 46 頁 `i18n-common.js?v=` 各自 +1（內容變更快取一致性）。

### ✅ 驗證／狀態
- DOM 驗證 zh/en/jp：span 文字＝「2026 …」且前一 sibling 為 `<sup>©</sup>`（渲染單一上標 ©）、零溢位、零 page error；check_tags 主站 16＋en 17＋jp 14 全平衡；node --check i18n-common.js ✅；本機 qwen2.5vl 檢視截圖確認 © 上標、未重複、無裁切。
- commit 8db0f77 之後新 commit；auto-sync cron 仍暫停中。

## v11.2.50（2026-09-04）— 博田／輔大 B2C 頁導覽列對齊中文版＋健檢中心頁新增導入案例區（本機，未部署）

### 🎨 導覽列（parkone-case-study.html / fju-st-lukes-case-study.html，共用 css/b2c-health.css）
- 上方 menu 由 4 連結改為與主站中文版相同的 10 連結：產品介紹／患者旅程／醫療機構／健檢中心／期刊論文／專利佈局／衛教知識／關於仲智／最新消息／聯絡我們（標籤與 href 逐項對齊 screening.html nav）；保留各頁「了解健檢方案」橘色 CTA。
- b2c-health.css：`.b2c-nav-links` gap 22→18px；連結隱藏斷點 820→1024px（≤1024 只留 logo＋CTA）；`?v` 5→6。
- 實測寬度 768／900／1024／1025／1050／1100／1280／1440 全零水平溢位；1440＋390 無 page error、最後一項按鈕完整在容器內。

### ✏️ 健檢中心頁（screening.html，zh-only）
- 頁面下方（實戰數據表格後、CTA 前）新增「導入實例」區塊：標題「博田與輔大，已把 AI 帶進高階健檢」＋兩張卡片（輔大醫院聖路加健康管理中心 15F／博田國際醫院高階健檢），各含摘要與站內連結（fju-st-lukes-case-study.html、parkone-case-study.html）。
- 依使用者決策 en／jp 版本不動（EN 版維持不公開客戶名單，en/screening.html 仍 0 處醫院名稱）。

### 📌 同批未提交變更
- b2c-health.css 字型 `Microsoft JhengHei`／`Noto Sans TC`（前批 `?v=5`，本次合併升 `?v=6`）

### ⚠️ 狀態
- 驗證：`check_tags.py` 全站 16 頁平衡 ✅；Playwright 三頁（1440／390＋寬度掃描）零溢位零 page error ✅；本機 qwen2.5vl 檢視截圖（兩頁 nav＋健檢中心導入區）版式正確 ✅
- 未 commit／push／deploy；auto-sync cron（每日 9:00）部署前需先暫停。

## v11.2.49（2026-09-03）— 依 Harrison.ai 建議深化 EN US B2B workflow / CTA / evidence（本機，未部署）

### ✏️ EN 內容與 UX
- Product hero 改為 US B2B outcome：`Find pancreatic cancer earlier. Keep your workflow unchanged.`；補 U.S. 510(k) status、`Request a clinical consultation`／`View the evidence` CTA。
- Product 新增 `Why it matters` 三卡：Surface what routine review can miss／Prioritize the cases that need a closer look／Add confidence without adding clicks。
- Product 科學指標帶補 Lancet Digital Health、Radiology 與 Regulatory source links；產品敘述改為 support / flag / decision-support 語氣，避免絕對保證。
- EN 導覽 `Health Centers` → `For Health Systems`；prominent CTA 統一為 clinical consultation。
- Clinical Evidence real-world wording 改為匿名臨床使用口徑；新增 `Scope and limitations` 證據限制區塊。
- Resources/Partners metadata 移除暗示公開客戶名單的文案；EN CSS/i18n common cache version 升版。

### ✅ 驗證／狀態
- EN 17 頁：1440/390 共 34 viewport，零水平溢位、零 page error。
- `verify_site.py`、JS syntax、EN `check_tags.py`、JSON-LD 全部通過。
- auto-sync cron 暫停中，未 commit/push/deploy；完成確認後可恢復排程。

## v11.2.48（2026-09-03）— EN SEO / AI-SEO / GEO / E-E-A-T＋sitemap（本機，未部署）

### 🔎 SEO / GEO
- EN 17 頁 metadata 英文化：移除中文 keywords/og:site_name，補 `author=PanCAD.ai`，`dateModified=2026-09-03`，修正 9 頁 twitter:image 多餘 `>`。
- EN canonical/hreflang/OG URL 統一 `https://www.pancad.ai/en/...`；保留 TFDA 官方許可證字號作可查證 identifier。
- EN JSON-LD 舊中文描述改為英文公開口徑；教育/新聞/產品語意改為英文；不公開客戶名單，創辦人學術 E-E-A-T 隸屬保留。
- 新增 `en/llms.txt`：產品、證據、法規、第三方評論、英文頁面索引與醫療免責；根 `llms.txt` 同步修正舊存活率與部署名單口徑。
- `robots.txt` Sitemap 改指向 `https://www.pancad.ai/sitemap.xml`。

### 🗺️ Sitemap
- 以實際 HTML 檔自動生成 `sitemap.xml`：46 URL＝主站 14＋EN 17＋JP 14＋deep-plan 1；46 唯一、www host、default sitemap namespace、lastmod 2026-09-03。

### ✅ 狀態
- 本機驗證完成，未 commit/push/wrangler deploy；Drive 備份另存於 `16_Pancad.ai/Backup_20260903/`。

## v11.2.47（2026-09-03）— EN 全站美式企業風 UI/UX＋客戶名匿名化＋Voices 第三方聲音＋US 統計 fact-check（本機，未部署）

### 🎨 EN 企業風改版（css/en-us.css v4；僅 en 17 頁載入，zh/jp 不受影響）
- 研究依據：Harrison.ai / Viz.ai / Qure.ai / Lunit / DeepHealth 五家（2026-09-03 逐頁研究）
- 使用者定案：US 優先、不公開客戶名單、RSNA+editor 評語當見證、科學指標帶；視覺「大幅轉向美式企業科技風（白底×深藍×大留白×極簡卡）」
- 新建 `css/en-us.css`：白底＋系統字體＋深藍墨、nav 純白＋Contact 藥丸 CTA、深藍方匡 hero（kicker #ffc46b 800 放大）、日光/光子/光影動效全關、卡片極簡（細邊淺影 r18）、白/淺灰章節節奏、頁尾 CTA 深藍滿版、PACS/cert emoji→線條 SVG、Voices 卡
- product.html（EN 落地首頁＝index meta-refresh 導向）：hero 深藍玻璃方匡＋雙 CTA、數字列暗底分隔、修 head meta bug ×3；publications/regulatory 掛載＋hero 雙 CTA＋證書牆圖標；其餘 14 en 頁掛載；patient hero 統一深藍白字；day-card/journey 玻璃白化
### ✏️ 內容誠實性（P0②）
- A/B：13 頁 JSON-LD 中文 description＋具名部署 → 英文公開口徑；publications footer／regulatory FAQ／news「Starting from NTUH」／clinician anchor「NTUH breakthrough」→ 匿名化（C 類創辦人學術隸屬保留）
- publications.html「Patent list (10)」誤植 fallback → 5 international publications（字典原正確，bake 缺口）
- US 存活率 fact-check（P0④）：三語 about／screening 舊口徑→整體約 13%、侷限期約 44%；index FAQ JSON-LD「80% / under 10%」→13% overall / 44% localized（ACS＋NCI SEER 2026-01 一致）
### 🔊 Voices from the field（P0①定案上稿，product＋clinician）
- 三卡逐字引文＋出處：Linda Moy（Radiology 主編，RSNA Margulis 2023）、Aisen & Rodrigues（Radiology editorial 2023）、Chu & Fishman（Lancet DH Comment 2020）；框架「studies behind PANCREASaver®」；Lancet CC BY-NC-ND 短引＋連結
### ✅ 驗證
- Playwright：17 頁 ×1440/390 零水平溢位、零 JS 錯誤；JSON-LD 全 parse OK；`node --check` OK
- 視覺自檢（qwen2.5vl）hero/kicker/見證卡/證書牆全數可讀無遮擋
### ⚠️ 狀態
- **未部署未 commit**（auto-sync 每日 9:00 cron 需留意）；待使用者 Safari 實機驗收 → OK 才部署

## v11.2.46（2026-09-02）— GSC「產品摘要 aggregateRating 欄位未填」修正：移除 Product/Offer/Brand schema 節點（16 頁，未部署）

### 🔧 根因
- GSC Rich Results「產品摘要」報錯「`aggregateRating` 欄位未填」（開始 2026/8/29、驗證失敗 2026/9/2；樣本：/patient、/en/terms(.html)、/contact、/publications、/ip）
- v11 全站 JSON-LD @graph 曾依 84e5647「內容型 schema 33 頁」注入 `Product`（#product）＋巢狀 `Offer`（**price 0 TWD / InStock / url→contact.html**）＋ `Brand`——無任何真實 `aggregateRating`/`review`，且醫材無零售價、$0 InStock 屬虛構商業資料 → Google Product snippets 無法呈現、回報缺 aggregateRating
- zh 子頁（patient/contact/publications/ip 等）已於 1d85d88（2026-08-29）移除 Product 節點，但 **product.html、jp/product.html、en/ 14 頁仍帶**——GSC 樣本含 zh 頁是移除前的舊爬取；本次把殘留全部清掉

### ✏️ 修改（16 檔、-514 行、零新增）
- 移除 JSON-LD `@type: Product` 節點（含巢狀 Brand/manufacturer/offers）之頁面：`product.html`、`jp/product.html`、`en/{about,clinician,contact,editorial,education,index,ip,news,patient,privacy,product,publications,screening,terms}.html`
- 保留：MedicalOrganization、Organization、WebSite、MedicalWebPage、MedicalDevice（en/index）、BreadcrumbList、Service、Article、FAQPage、Person——產品語意由 **Service + MedicalDevice 節點**承接
- 手法：`json.loads` → @graph 移除 Product → `json.dumps(ensure_ascii=False, indent=1)` 回寫（原格式化完全一致，diff 純刪除）；en/index.html 結尾 `</script>` 縮排還原
- **未來勿再對無真實用戶評價/零售價的醫療器材頁加 Product+Offer**（誠實數據紅線＋Google review 政策）

### ✅ 驗證（全在本機）
- 45 頁 63 個 ld+json 全 parse OK、零 Product 型別、零 `#product` 引用
- `check_tags.py` 三語平衡（14+17+14 頁）、`verify_site.py` JS/資源/i18n 全綠（僅 en/partners|regulatory|resources 已知誤報）
- `git diff` 16 檔、純刪除、0 新增

### ⚠️ 狀態
- **未部署**（未 commit/push/wrangler）；auto-sync cron 已暫停待使用者指示
- 部署後需在 GSC 該項目按「驗證修正」並等重新檢索（樣本中的 zh 舊頁會隨重新爬取自動清除）

## v11.2.45（2026-08-31）— 中文版口號「活出精彩，不胰憾!!」＋徽章文字深色化（本機修改紀錄）

### ✏️ 中文版 slogan：早一點發現，多一種可能。→ 活出精彩，不胰憾!!
- 使用者指定：中文版 hero 口號改為「活出精彩，不胰憾!!」；**英文版（Catch it early. Live it fully.）與日文版（一日早く見つければ、可能性は広がる。）不變**
- `index.html:376` hero 靜態 fallback：`早一點發現，／多一種可能。` → `活出精彩，／不胰憾!!`——中文版實際顯示以靜態 HTML 為準（js 字典 zh 值未覆寫 hero，改靜態才是真正生效）
- `index.html:22` og:description 開頭口號同步替換
- `manifest.webmanifest` PWA 描述同步替換（胰臟癌早期偵測 AI — 活出精彩，不胰憾!!）
- `js/i18n-index.js` zh 字典 hero_title_1/2 對齊「活出精彩，／不胰憾!!」；`?v=101→102`
- 維持原樣：CTA「活出精彩，不胰憾！」（先前已改，未指示改 !!）、contact 風險結果句「及早發現，多一種可能。」、patient meta「早期發現，多一種可能。」（屬不同句子，其他維持）

### 🎨 hero 徽章「AI 胰臟癌早期偵測」文字深色化
- `css/style.css` `.hero-badge`：文字 `color:#fff → #1a1f28`（與 .hero-title 同深色）；邊框 `rgba(255,255,255,.5) → rgba(26,31,40,.25)`（避免白框配深字）；`?v=96→97`
- 共用 CSS——三語徽章同步深色（hero 構圖相同，視覺一致）

### 📌 同批次工作樹既有未提交修改（先前 session，同批部署）
- 判讀人次 2156+ → 2000+（index.html、js/i18n-index.js、llms.txt、llms-full.txt 等，含 en/jp 對應文案）

### ⚠️ 狀態
- **未部署**（使用者偏好：明確指示才 push／部署）；footer 版本 v11.2.44 未 bump

---

## v11.2.44（2026-08-27）— 共同創辦人・語言切換 v4・GEO 全面強化（完整修改紀錄）

### 🆕 功能：about 頁「共同創辦人」區塊
- 使用者指定：圓形大頭照＋共同創辦人資訊、成就、發表文獻（期刊論文超連結）
- **區塊**：about.html「技術源頭」後、「深耕計畫」前——`#cofounders`：sec-head＋2 張 `.cf-card`（圓形照片 200px＋姓名＋職稱＋簡介＋成就）＋`.cf-pubs` 論文列表
- **照片**：`assets/cofounders/`（wang_weichung/liao_weichih 各 800px jpg＋480 webp）——廖偉智原圖 3461×4625 以人臉為中心裁 1:1（qwen2.5vl 判斷人臉 X50/Y35）＋裁切後本機視覺驗證人臉完整居中
- **王偉仲**（三區塊列表）：🔬 智慧醫療與技術創新成就（FDA 2022＋衛福部 2023／<2cm 敏感度 92.1%＋揪出 92% 病灶／PanCAD.ai 商轉）＋🏆 國內外重大獎項與榮譽（9 項列表：國科會傑出研究獎 2025、TWSIAM Fellow 2025、RSNA Margulis 2023、SNQ 銀獎 2024、台北生技金獎 2024、國家新創獎 2021-23、未來科技獎、徐有庠論文獎 2023、台大教學優良獎）＋📚 學術影響力與重要職位（100+ 論文／國科會數學學門召集人／TWSIAM 理事長／台大醫院智慧醫療中心）
- **廖偉智**（列表＋emoji 標題）：🎖️ 重大成就與貢獻（世界首創 AI 胰臟癌系統＋Discovery 報導／4 美 5 台專利＋咬口器／113 國科會傑出研究獎）＋🩺 研究與臨床專長（內視鏡技術／胰臟疾病診療／跨領域 AI）；**移除 chips**（FDA 突破性醫材認定、TFDA 007946、2156+ 人次）
- **論文超連結**：5 篇共同論文 PubMed 直連（33328124/36098642/34241550/36650440/33624891，target=_blank）
- **UI 強化**：emoji 標題＋橘色漸層線、橘點列表、獎項獨立排版、卡片 hover 浮升
- **三語**：i18n-about.js 新增 50+ 個 cf_* keys（zh/en/ja）＋en/jp bake（靜態語言化）

### 🐛 修正：語言切換系列（v1→v4，最終版）
- **v1**：絕對路徑 `/en/` 跳轉——GH Pages 子路徑（`/new_pancadai/v11/`）下 404
- **v2**：路徑感知（掃描任一段 en/jp）——修正 detect() 與 langRedirect()；17/17＋6/6 測試
- **v3**：一律導引目標語言 index（避免同頁映射 edge case）；發現並修復 **jp 目錄名 vs ja 語言碼比較 bug**（hereLang）
- **v4（最終）**：**一律導引 pancad.ai 語言首頁絕對 URL**（使用者指定）——English→`https://www.pancad.ai/en/`、日本語→`/jp/`、繁體中文→`/`；已在該語言原地；14/14 測試
- 版本：?v=91（33 頁）

### 🆕 系統：本機圖片辨識（skill `local-vision`）
- 安裝 Ollama **qwen2.5vl:7b**（主力）＋**moondream**（輕量）——vision_analyze 模型不支援圖像時的本機替代
- skill 內容：API base64 傳圖、大圖縮 ≤1280、gemma4 佔 GPU 卡 ollama→pkill 重啟、ollama CLI 傳圖無效
- 用途：創辦人照片人臉位置判斷與裁切驗證；SeedVR2（mflux-upscale-seedvr2）圖放大（450×57→1768×224 4x、2368×300）

### 🐛 修正：CF AI Scrapers 封鎖（GEO 稽核 0 分項）
- **稽核發現**：本地 robots.txt 為 Allow 但線上回 Disallow（GPTBot/ClaudeBot 等 9 個）——**Cloudflare AI Scrapers 防護在 edge 自動生成封鎖 robots.txt**（覆蓋靜態檔）＋Bot Fight Mode 擋請求
- **解決**：使用者 Dashboard 關閉 Security→Bots→Bot Fight Mode＋AI Scrapers（wrangler 無 zone 權限；已記錄 skill）
- **驗證**：robots.txt Disallow=0、Allow=13；GPTBot/ClaudeBot/Google-Extended/CCBot/PerplexityBot 全 200（含無 www、三語頁）

### 🆕 GEO/SEO 強化（稽核驅動，全站 33 頁）
- **JSON-LD 型別 8 種**：MedicalOrganization（#org 地址/電話/統編）＋**Organization（#organization）**＋WebSite＋BreadcrumbList＋MedicalWebPage＋MedicalDevice＋**Product（PANCREASaver）**＋**Service（AI 判讀服務）**
- **FAQPage**：index 三語各 7 題
- **Person×2**：about 三語（王偉仲/廖偉智——職稱/獎項/knowsAbout/照片/sameAs）
- **Article**：education/news 三語——**author=Person×2（內聯王偉仲/廖偉智，E-E-A-T）**＋publisher=Organization＋日期
- **日期標記**：33 頁 MedicalWebPage＋meta datePublished（2026-08-14）/dateModified（2026-08-27）
- **canonical**：en/jp 指向語言版（22 頁修正）＋og:locale（zh_TW/en_US/ja_JP）＋twitter:card 全站＋robots meta index,follow＋og:image 絕對 URL 修復
- **內部連結**：全站 33 頁加 `<main>` 語意標籤；首頁 main 區 12 個正文連結（quicklinks 曾加後因與頁尾重複移除）
- **作者訊號**：education/news 可見 byline（三語：作者/著者/Authors＋兩位教授署名）＋Article author Person×2
- **llms.txt**：快速事實段（92.1%/AUC 0.95/FDA/TFDA/2156+ 一行式）＋共同創辦人段＋about/sitemap 行更新
- **llms-full.txt**：「六、產學研團隊與共同創辦人」完整重寫（學歷/研究/成就/9 獎項/經歷）

### 🆕 其他
- **deep-plan 頁**：頂部加 PanCAD.ai 品牌 logo 條（pancad-ai-logo.svg，點擊回主站）
- **jp html lang**：`lang="jp"` → `lang="ja"`（標準語言代碼，kb-section 隱藏與爬蟲判定）
- **footer ver**：v11.2.42 → v11.2.44（33 頁）
- ⚠️ v11.2.43（2026-08-26）補記：jp Line 連結 lin.ee/pZJmfjl→lin.ee/nEYJoLK＋JP QR（line_qr_jp.png）；en 移除全部 Line 連結/QR/line-band；zh 不變
### 📝 當日後續修改（2026-08-27 晚間，同 v11.2.44）
#### E-E-A-T 版面與信任信號
- **footer 內容審查行**（全站 42 頁）：內容製作＋醫學審查（王偉仲/廖偉智教授團隊）＋更新日期＋認證——後移除認證（與信任條列重複）——三語
- **信任標誌**：首頁橫排 chips → **移到頁尾條列**（認證與獎項 5 項：FDA/TFDA/SNQ/RSNA/Lancet——三語標題）
- **臨床部署區**（台大/輔大/博田/聯新徽章）——曾加 grid＋標題——**後全部移除**（使用者指定）
- **版面優化**：foot-eeat 資訊卡（半透明圓角卡）、部署徽章 grid（後移除）、修復 product 舊 footer 結構（footer-legal→補 foot-eeat/社群列）
- **重複清理**：foot-social 按鈕列移除（原本 footer 已有 LINE/Email）、footer-bottom deep-plan 連結移除（欄內保留）、Email 文字加 mailto 超連結（三語）
#### SEO/GEO 報告驅動（SEOmator 89/100＋82/100）
- **H1 換行清理**（index/patient 三語——稽核 H1 含 
）
- **_headers 安全標頭**：HSTS（含 preload）＋CSP＋XCTO＋XFO＋Referrer＋Permissions（Security 6/10→10/10）
- **Organization sameAs**：全站 33 頁加 YouTube（@pancad）＋GitHub
- **llms.txt 內容治理段**：作者/同行審查/醫療免責/數據誠實＋三政策頁連結
- **screening HowTo schema**（4 週導入流程）＋**效能數據表**（92.1%/92.8%/AUC 0.95/2156+ 附 PubMed 來源）＋**疑問句標題**（三語）
- **product 文獻引用行**（Lancet DH/Radiology PubMed＋醫療器材提醒）
- **skip-link 無障礙**（全站 42 頁三語）
#### GA4 與 CSP 修復
- **CSP 擋 GA4**：connect-src 加 stats.g.doubleclick.net（GA4 之前一直收不到數據！）＋script-src 加 static.cloudflareinsights.com（CF beacon）
- **deep-plan 補 GA4**（獨立頁原本無代碼——G-8DNS20C93N）
- **無 www（pancad.ai）403**：WAF Custom Rule Skip 放行（Security→WAF→Custom rules：http.host eq "pancad.ai"→Skip）→ 200 直出
- **301 統一嘗試**：Bulk Redirects（CSV：pancad.ai/*→www/$1 301）未生效（規則 Deployed 但請求直出 200）——**採雙域名並存**（canonical 指向 www、GA4 統一收 www）——替代方案 Redirect Rules 已記錄 skill
- **GA4 ID 確認**：全站統一 G-8DNS20C93N（主控台 G-Y0D8WJM75R 非網站代碼——GA4 後台另一資源）

---


#### deep-plan 頁修復與 RWD 優化（使用者回報「跑版」）
- **跑版根因**：hero 背景圖 `image/hero-banner-ai.jpg` 404（從未存在——CF 404 fallback 回 HTML 造成混淆）＋原版**完全無手機 RWD 規則**（僅 3 個 min-width:992px）
- **修復**：hero::after 回歸原版引用（hero-banner-ai.jpg——純漸層=原版視覺；曾暫換 product-ui-demo.jpg 後依使用者「原版架構」回歸）
- **RWD 優化**：補 991/767/575 三斷點——hero 字級 clamp、padding 縮放、logo 條縮小、badge/compare 標籤縮小、按鈕手機全寬、容器 16px、背景圖手機隱藏
- **logo 條 class 化**：inline style → `.dp-logo-bar`（RWD 可控；使用者 v11.2.44 要求保留）
- **效能**：pancadai.png（1MB）→ pancadai.webp（102KB，10 倍壓縮）
- **壞連結**：`www.pancad.ai/page-3`（舊站殘留 ×2）→ mailto:info@pancad.ai
- 使用者提供原版架構（附件）diff 確認：差異僅 v11 建置改動（logo 條/mailto/TFDA 區）+RWD——非跑版來源
- 驗證：deep-plan 線上 200、hero 引用回歸、無 /en 路徑（逐一檢查）

---

## v11.2.42（2026-08-26）— 三語實體子目錄 /en/ /jp/（GSC/GA 分語言分析）
- 使用者指示：「英文版網頁放在 /en、日文版放在 /jp，方便載入 GSC 與 GA 進行詳細分析」
- **架構**：`en/`（11 頁）與 `jp/`（11 頁）實體子目錄——HTML 複製自主站，**資源共用根目錄**（`../css/` `../js/` `../assets/` `../video/` `../manifest.webmanifest` `../deep-plan/`），頁面間導覽連結保持同目錄相對（en/ 內點 nav → en/product.html）
- **i18n.js 子目錄語言優先**：`detect()` 先檢查 `location.pathname`——`/en/` 前綴強制 en、`/jp/` 強制 ja（優先於 localStorage/瀏覽器語言）→ 爬蟲與使用者預設即對應語言
- **語言切換跳轉**：`langRedirect()`——主站點 English → `/en/<同頁>`、點日本語 → `/jp/<同頁>`；en/ 點繁體中文 → 主站、jp/ 點 English → `/en/`（不再原地切換）
- **hreflang**：33 頁 head 加 4 links（zh-TW/en/ja/x-default，pancad.ai 絕對 URL，index 用目錄根慣例）
- **sitemap.xml**：12 → **34 URL**（主站 12 含 deep-plan ＋ en 11 ＋ jp 11，lastmod 2026-08-26）
- **版本**：`?v=86`、footer ver v11.2.42（33 頁）；i18n.js node --check ✓、check_tags ✓
- **GA4 不需改**：同一 GA4 ID，路徑自動區分（/en/xxx、/jp/xxx、/xxx）；GSC 可提交單一 sitemap（34 URL）或分語言過濾
- ⚠️ CF「.html → 無擴展名 308」規則對 /en/index.html 會 308 到 /en/（正常服務），GSC 舊站重新導向問題待 dashboard 刪規則

---

## v11.2.41（2026-08-26）— footer 網站導覽欄加深耕計畫連結（zh-only）
- 使用者指示：「中文版本的每一個頁面的最下方網站導覽下面都要有健康台灣深耕計畫的連結」
- 11 頁 footer「網站導覽」欄（foot_nav）最後一個連結（聯絡我們）下新增：`<a class="zh-only" href="deep-plan/index.html" target="_blank" rel="noopener" data-i18n="deep_float_t">了解健康台灣深耕計畫</a>`（index 原本已有，其餘 10 頁批次插入）
- zh-only：`html:not([lang="zh-TW"]) .zh-only{display:none !important}`——中文版顯示、en/ja 隱藏
- 版本：footer ver v11.2.38 → **v11.2.41**（11 頁）；check_tags 11/11 平衡
- ⚠️ 同批 hotfix：**`re.sub` 字串 repl 的 `\n` 陷阱**——`pat.sub("<script>\n"+embed+"\n</script>")` 中 embed 內 json.dumps 的轉義 `\n` 會被 re 模組**解碼成真實換行** → 內嵌 JSON 非法 → 瀏覽器 SyntaxError、知識庫空白。**正解：function repl（`lambda m: ...`）**，re 不對 function 回傳值做 escape 處理（詳見 SKILLS_USED 0.10）

## v11.2.40（2026-08-26）— vocus 知識庫改 room API 全量同步（20→50 篇）
- 改用 `https://api.vocus.cc/api/v2/site/rooms/{roomId}/contents?num=50&...`（roomId 由頁面 `__NEXT_DATA__` fallback key 動態解析）——取代 `__NEXT_DATA__` 內嵌列表（只載前 20 篇）
- 抓全 room/PancreasCare **50 篇**（2026-04-12 ~ 08-25、50/50 有封面、唯一 ID 驗證）
- 其餘流程不變：更新 data-pancreas-kb.json + education.html 內嵌 → sync_vocus_kb.sh（cron a2eb3965a52c 每 6h）有變化才 commit/push + CF deploy

---

## v11.2.39（2026-08-26）— vocus 知識庫自動同步鏈路補齊
- **發現**：v11.2.30 CHANGELOG 宣稱的「cron 每 6 小時自動同步（sync_vocus_kb.sh）」**從未建立**——cron 只有 sync_pancadai.sh（每 5 分鐘 git push），sync_vocus_kb.sh 不存在，方格子發文後 pancad.ai 不會同步
- **補建** `~/.hermes/scripts/sync_vocus_kb.sh`（watchdog 模式）：
  - 跑 `sync_vocus_kb.py` → 更新 `data-pancreas-kb.json`＋education.html 內嵌 `window.__KB__`
  - **articles 內容快照比對**（排除 updated_at）：無變化 → 還原 updated_at 假變更、完全靜默；有變化 → commit+push（GH Pages 自動重建）＋ `wrangler pages deploy`（CF Pages / pancad.ai 主域）
- **cron**：`a2eb3965a52c`（every 6h、no_agent、deliver=local）——方格子發文後最長 6 小時內自動上線兩站
- ⚠️ **已知限制**：vocus `__NEXT_DATA__` 只內嵌部分文章列表（實抓 20 篇 vs 頁面 articleCount 93）——超過內嵌上限的新文章可能漏抓，需後續擴充分頁 API

---

## v11.2.38（2026-08-26）— RWD 手機版優化（首輪稽核＋修正，`?v=85`）
- **RWD 稽核方法**（Playwright 無頭瀏覽器，venv `~/venvs/rwd-audit`）：11 頁 × 375/768/1024 三斷點 → 水平溢出/文字裁剪/柵格單欄化/觸控目標/字級/互動（burger、carousel）全自動化檢查
- **稽核結果基線**：33/33 零水平溢出、11/11 零文字裁剪、柵格單欄化正確——v11 手機版底子良好
- **P0 修正**：
  - ① **手機版語言切換**：mobile menu 尾端加 `.mobile-lang` 三語按鈕（繁體中文/English/日本語，data-lang 綁定 i18n.js 自動生效）——原 ≤820px 隱藏 `.lang` 且 menu 無語言鈕，手機用戶完全無法切語言
  - ② **桌面 nav 補「產品介紹」首位**：全站 11 頁 `.nav-links` 補 `<a class="nav-a" href="product.html" data-i18n="nav_product">`（v11.2.19 並行子代理改 nav 結構時被弄丟，桌面只剩 footer/mobile 可達產品頁）
  - ③ **index mobile menu 補 deep-plan 連結**（其他頁都有，index 獨缺；`zh-only` 三語隱藏正確）
- **P1 觸控/可讀性**（≤640px 斷點）：`.burger` min-height 40px、`.nav-logo` padding、`.gate-cta`/`.pub-link`/`.ev-go` padding 加大（24px→≥34px 高）、`.car-dot` 9→12px；`.pub-tag` 11.5→12.5px、`.pub-journal`/`.ss-tag` 12.5→13px、`.pub-card p` 13.5px
- **P2**：Escape 關閉 mobile menu（main.js keydown）、語言切換後自動關閉 menu
- **驗證**：check_tags 11/11 平衡、node --check 過、33/33 溢出複查過、點 English→html lang=en＋menu 自動關閉、Escape 生效
- commit a984c6c（auto-sync）；**三處全上線**：GitHub Pages（health.yangkaichun.net 雙路徑）＋ CF Pages（wrangler deploy `62acc09c`，www.pancad.ai / pancadai-v11.pages.dev 皆 v85）

---

## v11.2.37（2026-08-26）— 全站 footer 地址 fallback 修正
- **地址 376 號定案**：10 頁 footer `data-i18n="foot_addr"` 靜態 fallback「台北市（依公司登記）」→ **「台北市大安區敦化南路一段376號11樓」**（JS 未執行也顯示完整地址）
- 三語對應：zh「台北市大安區敦化南路一段376號11樓」/ en「11F., No.376, Sec.1, Dunhua S. Rd., Taipei City, Taiwan」/ ja「台北市大安區敦化南路一段376号11階」
- JSON-LD（11 頁 PostalAddress）同步 376 號
- 版本 `?v=84`；commit `c175f6b`

---

## v11.2.36（2026-08-26）— 護胰大聯盟衛教知識庫＋語言系統定案

### 知識庫（vocus 自動同步，v11.2.30→36）
- **v11.2.30**：`sync_vocus_kb.py` 抓取 vocus 沙龍（`__NEXT_DATA__` 解析 title/_id/abstract）→ `assets/data-pancreas-kb.json`（20 篇）→ education 頁 kbList 卡片（標題→新視窗原文＋摘要）；cron 每 6 小時自動同步（`sync_vocus_kb.sh`——有變化才 commit/push/CF deploy，無變化靜默）
- **v11.2.31**：**方格子封面圖同步**（thumbnailUrl 20/20；卡片左圖右文；修正節點覆蓋——「優先保留含圖版本」）
- **v11.2.32**：noscript 靜態前 5 篇（無 JS 也可見＋SEO）
- **v11.2.33**：**資料內嵌 HTML**（`window.__KB__`——移除 fetch 依賴；pancad.ai 的 CF assets 保護下仍顯示——先前 fetch JSON 失敗為文章消失主因之一）
- **v11.2.35/36 兩個關鍵 bug 修復**：
  - ① `'zh-TW'.replace('-','')` = `'zhtw'` ≠ `'zh'` → 中文版知識庫被誤判不渲染 → 改 `indexOf('zh')===0`（首碼判斷）
  - ② 內嵌定義 `window.__KB__` 被 sync regex 弄丟（只剩使用）→ 標記機制 `/* __KB_EMBED__ */` 定位更新（sync 腳本同步改標記法）

### 語言系統（v11.2.34）
- **預設依 OS 語系**：navigator.language——zh→中文、ja→日文、**其他一律英文**（localStorage 手動記憶覆寫）
- **各語言分頁標題對應**：每頁字典 meta_title 三語齊全（11 頁 ×3）＋i18n.js 切換即更新 document.title/og:title
- **知識庫 zh-only**：CSS `html[lang="en"/"ja"] .kb-section{display:none}`＋JS lang 首碼檢查（雙保險——en/ja 不顯示方格子文章）

### 部署
- GitHub（多 commit）＋ Cloudflare Pages（?v=83 最終）

---

## v11.2.29（2026-08-24）— 三語配圖分流＋健康台灣深耕計畫＋效能收官

### 圖像與配圖
- **患者旅程 8 幕全部固定背景**（不再隨機池）：幕1 bike+sun_3（10 秒交替，新機制 data-bg-pair）、幕2 咖啡、幕3 CT、幕4 互動比較、幕5 醫師討論、幕6 sun_6、幕7 dinner_ja_2、幕8 新生成陽台星空圖
- **英文版配圖西歐化**：mflux **img2img**（--image-path + --image-strength 0.55）以 zh 圖為底換西歐人種（同場景構圖）——coffee_en/doctor_en/stars_en/bike_en/dinner_ja_en
- **三語背景分流機制**：data-bg-fixed / -en / -ja ＋ data-bg-hd-en/ja ＋ data-bg-pair-en（語言切換即換圖）
- **ip 頁三語擬真圖**（科技護城河意象：R&D 實驗室＋專利文件）moat_zh/en/ja＋固定
- **publications hero 擬真圖**：V1 研究圖書館＋V2 國際會議，**15 秒交替**（data-pair-ms）
- **AUC 章節**：改用論文實際 Figure 3（Radiology 220152——4150×6032 原始圖）＋來源標注（三語＋論文 URL）

### 文字與內容
- 判讀人次 **2156+ → 2000+** 且**移除自動遞增**（靜態）
- 「從實驗室到病床」→「從基礎研究到臨床照護」（三語）
- 里程碑修正：**2019→2016**（王偉仲＋廖偉智團隊啟動研究）、**2021→2019**（多中心驗證）——依新聞佐證（FDA Breakthrough 實為 2023/11 非 2024）
- hero 文案：「天亮之前的第一道光」→「影像診斷 AI…治療時機」；day_t「看似平常的一天…」；product「掃描剛結束，AI 已完成分析」
- **數字統一 logo 橘單色**（移除所有漸層：.hm b/.v622-num/.live-count/.stat b/.hero-title .hl 等 8 處）
- 服務時間 09:00–17:00（三語）
- 英文「台／美」→「Taiwan / US」（en p3_hx 補齊）

### 動態與效能
- 光子粒子慢速（上升 6-13s）、光束慢速（18-46s）、重生 3 秒 1 顆
- **所有文字背景色移除**（hero-badge/st-tag/ss-tag/pub-journal/pub-tag；含「不胰憾」殘留漸層）
- **語言偵測改回瀏覽器語言**（zh→中文、ja→日文、其他一律英文；localStorage 記憶覆寫）
- data-i18n HTML 值修正（flow2_d/ui_sub/ui_shot → data-i18n-html——sup® 亂碼修復）

### 健康台灣深耕計畫（中文版）
- **deep-plan 獨立頁**（deep-plan/index.html——完整複製 pancadai/index.html 架構與圖；「聯繫我們」改 mailto:info@pancad.ai；**加衛生福利部許可證：衛部醫器製字第007946號**）
- **3 個入口**（zh-only）：①首屏 CTA 橘色按鈕（btn-deep）②右下浮動按鈕（deep-float）③footer 網站導覽連結
- sitemap 加入 deep-plan/（12 URL）
- about 深耕區擴充為「三大核心精神」（痛點＋PanCAD 解方）

---

## v11.2.28（2026-08-14 15:40）— 12 項修改批次
- 文案 4 處（hero_sub/day_t/ph_h1）、數字單色、粒子/光束慢速、標題漸層移除、里程碑 2016/2019、服務時間 09:00–17:00

## v11.2.27（2026-08-21 14:39）— 2000+ 靜態＋文案
- 2156→2000 靜態（移除每秒 +1）、「從實驗室到臨床」、FAQ 修正（顯影劑＋高風險族群）

## v11.2.26（2026-08-21）— 手機效能＋AUC 圖
- hero 影片手機停用、光子減量、img srcset（480 webp -90%）、背景 640 webp（54 張）、LCP preload（fetchpriority=high）、CLS 修復（img 尺寸）、AUC 擬真圖（後改論文原圖）

## v11.2.25（2026-08-14 15:20）— 敘事性專利描述
- ip 頁「保護主題」改敘事性（無編號/無術語/無連結）——美 4 台 6 敘事段落

## v11.2.24（2026-08-17 08:46）— A16/D1 採用＋E1/E2 永久停用
- A16 男+女、D1 平躺無頭枕（2560 HD 採用）；E1/E2 多輪重生成不滿意→永久停用（存檔）

## v11.2.23（2026-08-14 15:41）— Cloudflare＋專利/FDA 連結＋聯絡統一
- Cloudflare Pages 部署（wrangler）、專利 10 件 Google Patents 深鏈（全驗證）、FDA Breakthrough 佐證連結、聯絡資訊統一公司登記

## v11.2.22（2026-08-14 14:30）— 全站無 pad 滿版
- 38 張第二批重生成（bike..yoga+C2+intl30）＋17 張 raw 轉換——全部無 pad cover

---

## 部署與 SEO 附錄
- **Cloudflare**：pancadai-v11.pages.dev（wrangler）＋主域 pancad.ai 綁定（API）
- **AI SEO**：llms.txt＋llms-full.txt（含 510(k)/聯新 50 例/90 萬 CT 量）、JSON-LD @graph（11 頁）、FAQPage（6 題）、GA4（G-8DNS20C93N）
- **效能**：PageSpeed 手機 <50→72、桌面 74→92
- **已知待辦**：CF `.html → 無擴展名` 308 規則待刪除（GSC「替代頁面/重新導向」根因——需 dashboard 操作）
