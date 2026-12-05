# 島嶼旅伴

在舊地圖散策加入八種可選的臺灣動物旅伴。主地圖左下方的「旅伴」及漫遊畫面右上方的「旅伴」均可開啟角色圖鑑；玩家可取暱稱、搭配領巾及決定是否顯示旅伴。按「帶牠出發」儲存並進入漫遊。

## 角色與故事來源

角色圖為本功能的 SVG 向量造型，以圓頭、短肢與小比例身體呈現。動作與陪伴設定屬遊戲創作，故事依下列資料改寫，沒有使用來源照片。故事查閱日期：2026-12-01。

| 角色 | 漫遊動作 | 故事主題與來源 |
| --- | --- | --- |
| 石虎 | 交替小步、擺尾 | 耳背白斑與夜間活動。[臺北市立動物園](https://www.zoo.gov.taipei/News_Content.aspx?n=CC7DF0D6519201FD&s=327A85C2DDFE5057&sms=D5A439C2736D52BF) |
| 穿山甲 | 慢步、厚尾輕擺 | 沒有牙齒、以長舌食蟻。[臺北市立動物園](https://www.zoo.gov.taipei/News_Content.aspx?n=F18B015186A5F770&s=258D763750D741A3&sms=5B8197AA5783E7B9) |
| 臺灣黑熊 | 緩慢左右晃步 | 胸前新月與森林生活。[玉山國家公園](https://www.ysnp.gov.tw/StaticPage/Science) |
| 臺灣犬 | 輕快小跑、捲尾擺動 | 臺灣犬的正名歷程；不把所有米克斯視為同一犬種。[國史館臺灣文獻館](https://www.th.gov.tw/Epaper_Content/240/8099/) |
| 臺灣藍鵲 | 跳躍、曳動長尾 | 家族共同照顧幼鳥。[國家公園署](https://www.taiwan.nps.gov.tw/home/zh-tw/eco-gallery/21330.html) |
| 鳳頭蒼鷹 | 緩慢振翅、滑翔 | 校園與公園中的猛禽生活。[台灣猛禽研究會](https://raptor.org.tw/raptors/content/162) |
| 百步蛇 | S 形游移、點頭 | 排灣族祖先起源傳說的一種記載；有族群、版本說明，造型使用自然斑紋。[臺灣原住民族事典](https://indigenapedia-alcd.nccu.edu.tw/detail?cat=0&id=5404&race=0&search=&writer=) |
| 臺灣梅花鹿 | 輕躍踏步 | 墾丁復育與重返野外。[國家公園署](https://www.taiwan.nps.gov.tw/home/zh-tw/eco-gallery/21357.html) |

每種角色另有張望、招呼、休息與發現驚喜的動作，可切換正面及跟隨背影預覽。遊戲旅伴不表示這些動物都棲息於城市。

## 漫遊整合

- 沿用遊戲已取得的定位；沒有新增 GPS 訂閱或位置上傳。
- 漫遊原有的 4 公尺位移門檻更新目標點時，觸發 `taiwan-companion-move`。3.5 秒沒有新位移則休息。這是視覺狀態，不是精確步數偵測。
- 實際發現新明信片時，觸發 `taiwan-companion-discovery`，慶祝約 2.4 秒。
- 關閉漫遊或頁面進入背景時停止角色計時器。
- 暱稱、角色、領巾及顯示偏好保存在 `taiwanOldMaps.companion.v1`，也納入既有資料備份。損壞設定會使用預設值；儲存不可用時顯示提示。
- 支援鍵盤操作、Escape 關閉圖鑑、焦點返回原按鈕，以及 `prefers-reduced-motion`。

## 試玩與維護

直接開啟 `prototype/companions.html` 即可試玩選角、故事、五種動作及模擬漫遊。此頁不要求定位，也不記錄實際路線。

角色元件來源為 `tools/companions-fragment.html`。修改後執行：

```sh
python3 tools/sync-companions.py
python3 tools/make-beta.py
```

主站及 beta 仍為單檔應用；不增加建置依賴或外部美術請求。這次將主站快取升為 `v92-2026-12-01`、beta 升為 `beta20-2026-12-01`。目前角色圖鑑的介面與故事提供繁體中文；自訂範圍為暱稱與領巾，尚未提供任意上傳圖片或繪製角色。

## 驗證

- 根目錄、beta、原型的全部可執行 inline JavaScript 通過 Node 語法檢查。
- Chromium 試玩八種角色 × 五種動作，共 40 種選擇；故事與來源隨選角更新。
- 驗證背影、暱稱與領巾保存、重新載入、漫遊／休息／發現切換、Escape、隱藏旅伴及減少動態效果。
- 手機 390px 寬度下，圖鑑沒有橫向溢出；標題和操作列固定，內容可捲動。
- 以遊戲的 `onPosition` 注入測試座標，驗證漫遊輪詢的位移門檻與靜止回復；不代表已完成實機 GPS、iOS／Android 套殼測試。
