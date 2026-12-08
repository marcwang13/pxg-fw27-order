/* PXG FW27 季節商品資訊（來源：原廠展示間 ZONE 1–5 說明頁、FW27 PXG CONVENTION / GTM UPDATE 簡報（2026-12-08）、FW27 Partner order management list 的 Drop／品項資料）
   只放商品本身的資訊（配色、材質、版型、搭配）。不放價格、銷售目標、款數、折扣、內部時程。
   season＝右上「季節商品資訊」面板。sx＝series/ 圖（l1–l7＝原廠簡報形象穿搭娃娃圖原檔、ykk＝無壓條拉鍊說明）；pick＝'分頁|' 自動帶該 Drop 有圖的商品。 */
window.PXG_STORY = {
  season: {
    title: 'FW27 季節商品資訊',
    lead: '本季方向 NEWNESS, REFINED：新意放在細節，做工、材質一路講究到最後一針。FW27 分六波，從夏末輕薄款一路接到冬季保暖款。前三波是 Pre-Fall 和 Black Denim，白、灰、黑為主，用網眼、泡泡紗、丹寧感布料做出表面變化；後三波是本季主題 Cymatics Precision，從秋季喀什米爾、無壓條外套，到初冬防風混材、深冬羽絨與保暖套裝。',
    sections: [
      {
        h: '六波 Drop',
        table: {
          head: ['Drop', '原廠波段', '主題', '重點'],
          rows: [
            ['Drop 1', 'FALL 0｜Summer', 'Pre-Fall（Mesh Mix）', '白灰配色、紅色滾邊；女網眼上衣＋裙套裝，男泡泡紗外套＋短褲套裝'],
            ['Drop 2', 'FALL 1｜Autumn', 'Black Denim（Denim Texture）', '黑白為主，丹寧感布料；男霧粉、女淡粉點色'],
            ['Drop 3', 'FALL 1｜Autumn', 'Black Denim（Layered）', '換季疊穿：長袖 POLO、底層衣、針織背心、假兩件毛衣'],
            ['Drop 5', 'FALL 2｜DO GOLF / 送禮', 'Cymatics Precision（Fall Active）', '配色故事、喀什米爾擴充、新套裝、假兩件、麂皮觸感、無壓條外套，深紅是本季重點色'],
            ['Drop 6', 'WINTER 1｜初冬輕保暖', 'Cymatics Precision（Early Winter）', '針織混材、再生羊毛填充、紋理針織、染色針織、雙色針織；薄鋪棉、防風、刷毛，冬季帽款與耳罩'],
            ['Drop 7', 'WINTER 2｜輕羽絨、深冬單品', 'Cymatics Precision（Winter Core）', 'ZERO-G 系列、梭織混材、厚磅羽絨、羽絨＋針織混材；貼合保暖長褲']
          ]
        }
      },
      {
        h: '各波系列',
        cards: [
          { t: 'Drop 1｜Pre-Fall（Mesh Mix）', sx: ['l1'], b: [
            '白與灰為底，滾邊和 LOGO 用紅色點綴，男女裝放在一起看很一致。',
            '女裝主推網眼上衣配裙子的套裝，天熱打球也透氣。',
            '男裝是泡泡紗防風外套＋短褲套裝，泡泡紗的凹凸紋理讓白、灰色更有層次，夏末好穿。'
          ]},
          { t: 'Drop 2｜Black Denim（Denim Texture）', sx: ['l2'], b: [
            '黑白為主，在 PXG 招牌黑上用丹寧感布料，光靠布面紋理就讓黑色有新鮮感。',
            '男裝加入霧粉、女裝用淡粉，跟黑白放在一起也不突兀。',
            '女裝有針織和梭織兩種套裝，上下身布料與顏色接得起來，整套穿最完整。'
          ]},
          { t: 'Drop 3｜Black Denim（Layered）', pick: ['D3 BLACK DENIM LAYERED|'], b: [
            '延續 Black Denim 的黑白灰，重點是換季疊穿。',
            '男裝：經典長袖 POLO、長袖底層衣、圓領毛衣、假兩件翻領毛衣、雙色錐形長褲。',
            '女裝：經典防風外套、紋理背心、拉鍊針織背心、百褶裙與 A 字裙、寬版長褲。'
          ]},
          { t: 'Drop 5｜Cymatics Precision（Fall Active）', sx: ['l5'], b: [
            '本季主題 Cymatics Precision：把看不見的振動，用布料質感、織紋、光澤和多種染色表現出來。',
            '男女都有喀什米爾單品，搭假兩件細節和寬褲，高爾夫穿搭更現代。',
            '無壓條外套（No-Tape Outerwear）用 YKK AiryString® 無壓條拉鍊和特殊車縫取代壓條，輕、軟、好活動，是本季代表單品。',
            '深紅是本季重點色，放在黑灰之間把整組串起來。'
          ]},
          { t: 'Drop 6｜Cymatics Precision（Early Winter）', sx: ['l6'], b: [
            '給初冬下場用：以薄鋪棉混材和防風單品為主，天冷時好疊穿。',
            '刷毛單品加強保暖；長褲用有紋理的布料，簡單搭配也有層次。',
            '冬季帽款這一波開始：毛帽、毛球護耳帽、護耳漁夫帽、耳罩、防風脖圍。'
          ]},
          { t: 'Drop 7｜Cymatics Precision（Winter Core）', sx: ['l7'], b: [
            '深冬打球需要的保暖和活動性：多款針織混材和保暖單品，冷天保住體溫，揮桿不卡。',
            '女裝主推冬季套裝，整套穿完整，分開單穿也好搭。',
            '羽絨：D.O. 中量／厚磅、ZERO-G 輕量背心、縮褶厚磅、毛領針織混材等。'
          ]}
        ]
      },
      {
        h: '本季設計方向',
        cards: [
          { t: 'Cymatics Precision', b: [
            '設計靈感來自 PXG 球桿裡精密的振動控制：把看不見的「頻率」，用提花、壓紋、雷射切割、絎縫和立體結構做在衣服上。',
            '一句話：看不見的能量，變成看得見的精準。'
          ]},
          { t: '本季配色', b: [
            '主色：黑、炭灰、灰、白，整季的單色骨架。',
            '本季代表色：深紅（Dark Red），重點點綴。',
            '限量點綴色：淡粉、深咖啡、灰藍。'
          ]},
          { t: '商品升級', b: [
            '用料、輔料、科技全面升級：男裝長褲與外套內裡規格統一、無壓條拉鍊、五金升級、喀什米爾款擴充。',
            '提早開季：FW 第一波加入更多夏季薄款，到貨就能穿。',
            '商品分三種角色：形象款（Pinnacle）、強化款（Elevated）、基本款（Foundation）。'
          ]}
        ]
      },
      {
        h: 'FRANCHISE 命名系列',
        note: '三個名字代表 PXG 的核心外套，每季升級。',
        cards: [
          { t: 'ZERO-G｜男／女｜輕量羽絨背心', pick: ['D7 WINTER CORE|ZERO-G'], b: [
            'PXG 招牌輕量羽絨背心，本季男款 ZEROG 輕量羽絨背心、ZEROG 混材針織外套。'
          ]},
          { t: 'ZEN-O｜男／女｜PXG MA-1', pick: ['D5 FALL ACTIVE|ZEN-O'], b: [
            'PXG 招牌 MA-1 飛行外套，本季 GENO MA-1 飛行外套男女款。'
          ]},
          { t: 'RICON｜男｜袖線設計', pick: ['D5 FALL ACTIVE|RICON', 'D7 WINTER CORE|RICON'], b: [
            '招牌袖線設計（Sleeve line detail），本季染色拼接防風毛衣、拼接針織混材長袖 POLO 衫。'
          ]}
        ]
      },
      {
        h: '喀什米爾擴充',
        note: '用頂級針織拉高品牌質感，也帶動本季銷售：質感升級、上下身成套、價格帶更完整。',
        cards: [
          { t: '四種角色', pick: ['D5 FALL ACTIVE|喀什米爾', 'D7 WINTER CORE|喀什米爾'], b: [
            '招牌針織（Signature Knit）：一眼就看得出來的喀什米爾主打款。',
            '疊穿（Layering）：細針距，穿得久、好搭配。',
            '成套（Outer）：上下身搭配，帶動件數。',
            '混材背心（Hybrid Vest）：梭織前片＋針織後片。'
          ]}
        ]
      },
      {
        h: '無壓條拉鍊',
        cards: [
          { t: 'YKK AiryString®｜TAPELESS ZIPPER', sx: ['ykk'], pick: ['D5 FALL ACTIVE|無壓條拉鍊'], b: [
            '拿掉拉鍊布帶，更輕、活動更自在。',
            '更輕（LIGHTER）、更柔軟好活動（FLEXIBLE）、外觀俐落有辨識度（CLEAN DESIGN）。'
          ]}
        ]
      },
      {
        h: 'DARKNESS 新副線',
        note: '原廠另開 spot 訂單，不在本訂單內。',
        cards: [
          { t: 'DARKNESS｜Rebellious Luxury', b: [
            '比現有系列高一階的副線：用料、細節、做工再升級，定位更高。',
            '石墨、黑、灰配色，冷調都會感，視覺存在感強。'
          ]}
        ]
      },
      {
        h: '配件',
        cards: [
          { t: '球袋與包款', pick: ['D2 BLACK DENIM|球袋', 'D1 PRE-FALL|包款'], b: [
            '腳架球袋三款：8.5 吋 HYBRID、8.0 吋 LITE、女款 8.0 吋輕量。',
            '波士頓衣物袋兩款（雙材質、都會機能），COMFY 托特包、收納包、女款腰包與水桶包。'
          ]},
          { t: '帽款與襪子', pick: ['D6 EARLY WINTER|毛帽', 'D1 PRE-FALL|球帽'], b: [
            '夏末到秋季：Core Fit 球帽、軟頂球帽、遮陽帽、漁夫帽。',
            '入冬：燈芯絨、刷舊 LOGO、毛帽、護耳帽款，以及耳罩、脖圍。',
            '襪子從短襪到及膝襪，女款有條紋、緞帶、撞色和羊毛紗冬季款。'
          ]}
        ]
      }
    ],
    foot: '內容整理自原廠展示間說明頁、FW27 GTM 簡報與訂單表，只放商品資訊。形象穿搭圖取自原廠簡報，僅供陳列與搭配參考。'
  }
};
