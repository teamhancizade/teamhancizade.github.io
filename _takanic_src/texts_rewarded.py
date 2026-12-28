"""Takanic 1.1 has one kind of ad: the optional rewarded ad behind "2x COINS" on
the results screen (the game's scripts/ads.gd). The ad pages' texts were written
in October 2026 for a version that also had full-screen ads between dives and a
Google explainer before Apple's tracking prompt; that version never shipped.
This turns them into the 1.1 texts, in place, for every language:

- section 1 no longer lists the counters that spaced out ads (texts_noads.py s1),
- section 3 opens with the rewarded ad only,
- section 4 names only Apple's tracking prompt,
- the support answer to "Why do I see ads?" matches, and the date moves.

build.py calls apply() while ADS is True. Each entry of s3 and s4 is (the start
of the old text that stays, the new text put before it), so a changed original
can't silently survive.
"""
import texts_noads

REWARDED = {
    "tr": dict(
        date="28 Aralık 2026",
        s3=("Reklamlar Google’ın AdMob hizmetiyle sunulur.",
            "Takanic ücretsizdir. Oyunda tek tür reklam vardır ve isteğe bağlıdır: sonuç ekranında, dilerseniz ödüllü bir reklam izleyip o dalışta kazandığınız parayı ikiye katlayabilirsiniz. Hiçbir reklam kendiliğinden açılmaz."),
        s4=("İzin vermezseniz", "Oyunu ilk açtığınızda Apple’ın takip izni penceresi gösterilir."),
        faq="Takanic ücretsizdir ve isteğe bağlı reklamlarla desteklenir. Hiçbir reklam kendiliğinden çıkmaz: sonuç ekranında {DOUBLE} düğmesine dokunup kısa bir reklam izlerseniz o dalışta kazandığınız para ikiye katlanır. İstemezseniz hiç reklam izlemeden oynayabilirsiniz. Oyunda satın alma yoktur."),
    "en": dict(
        date="28 December 2026",
        s3=("Ads are provided by Google’s AdMob service.",
            "Takanic is free. It has one kind of ad, and it is optional: on the results screen you can choose to watch a rewarded ad to double the coins from that dive. No ad ever plays by itself."),
        s4=("If you do not allow tracking", "When you first open the game, Apple’s tracking permission prompt is shown."),
        faq="Takanic is free and supported by optional ads. No ad ever plays by itself: on the results screen, tap {DOUBLE} and watch a short ad to double the coins from that dive. If you prefer, you can play without watching any ads. There are no purchases in the game."),
    "de": dict(
        date="28. Dezember 2026",
        s3=("Die Werbung wird über den Dienst AdMob",
            "Takanic ist kostenlos. Es gibt nur eine Art von Werbung, und sie ist freiwillig: Auf dem Ergebnisbildschirm können Sie eine Prämienanzeige ansehen, um die Münzen dieses Tauchgangs zu verdoppeln. Keine Anzeige startet von selbst."),
        s4=("Wenn Sie das Tracking nicht erlauben", "Wenn Sie das Spiel zum ersten Mal öffnen, erscheint die Abfrage von Apple zur Tracking-Erlaubnis."),
        faq="Takanic ist kostenlos und wird durch freiwillige Werbung unterstützt. Keine Anzeige startet von selbst: Tippen Sie auf dem Ergebnisbildschirm auf {DOUBLE} und sehen Sie eine kurze Anzeige an, um die Münzen dieses Tauchgangs zu verdoppeln. Wenn Sie möchten, können Sie ganz ohne Werbung spielen. Im Spiel gibt es keine Käufe."),
    "fr": dict(
        date="28 décembre 2026",
        s3=("Les publicités sont fournies par le service AdMob",
            "Takanic est gratuit. Il ne contient qu’un seul type de publicité, et elle est facultative : sur l’écran des résultats, vous pouvez choisir de regarder une publicité avec récompense pour doubler les pièces de cette plongée. Aucune publicité ne se lance d’elle-même."),
        s4=("Si vous n’autorisez pas le suivi", "À la première ouverture du jeu, la demande d’autorisation de suivi d’Apple s’affiche."),
        faq="Takanic est gratuit et soutenu par des publicités facultatives. Aucune publicité ne se lance d’elle-même : sur l’écran des résultats, touchez {DOUBLE} et regardez une courte publicité pour doubler les pièces de cette plongée. Si vous préférez, vous pouvez jouer sans regarder de publicité. Le jeu ne propose aucun achat."),
    "es": dict(
        date="28 de diciembre de 2026",
        s3=("Los anuncios los proporciona el servicio AdMob",
            "Takanic es gratuito. Solo tiene un tipo de anuncio y es opcional: en la pantalla de resultados puedes elegir ver un anuncio bonificado para duplicar las monedas de esa inmersión. Ningún anuncio se reproduce por sí solo."),
        s4=("Si no permites el rastreo", "La primera vez que abres el juego se muestra la solicitud de permiso de rastreo de Apple."),
        faq="Takanic es gratuito y se apoya en anuncios opcionales. Ningún anuncio se reproduce por sí solo: en la pantalla de resultados, toca {DOUBLE} y mira un anuncio corto para duplicar las monedas de esa inmersión. Si lo prefieres, puedes jugar sin ver ningún anuncio. El juego no tiene compras."),
    "pt": dict(
        date="28 de dezembro de 2026",
        s3=("Os anúncios são fornecidos pelo serviço AdMob",
            "O Takanic é gratuito. Ele tem um único tipo de anúncio, que é opcional: na tela de resultados, você pode escolher assistir a um anúncio premiado para dobrar as moedas daquele mergulho. Nenhum anúncio é exibido por conta própria."),
        s4=("Se você não permitir o rastreamento", "Quando você abre o jogo pela primeira vez, aparece o pedido de permissão de rastreamento da Apple."),
        faq="O Takanic é gratuito e mantido por anúncios opcionais. Nenhum anúncio é exibido por conta própria: na tela de resultados, toque em {DOUBLE} e assista a um anúncio curto para dobrar as moedas daquele mergulho. Se preferir, você pode jogar sem assistir a nenhum anúncio. O jogo não tem compras."),
    "it": dict(
        date="28 dicembre 2026",
        s3=("Gli annunci sono forniti dal servizio AdMob",
            "Takanic è gratuito. C’è un solo tipo di annuncio ed è facoltativo: nella schermata dei risultati puoi scegliere di guardare un annuncio con premio per raddoppiare le monete di quell’immersione. Nessun annuncio parte da solo."),
        s4=("Se non consenti il tracciamento", "Alla prima apertura del gioco viene mostrata la richiesta di autorizzazione al tracciamento di Apple."),
        faq="Takanic è gratuito ed è sostenuto da annunci facoltativi. Nessun annuncio parte da solo: nella schermata dei risultati tocca {DOUBLE} e guarda un breve annuncio per raddoppiare le monete di quell’immersione. Se preferisci, puoi giocare senza guardare annunci. Nel gioco non ci sono acquisti."),
    "ru": dict(
        date="28 декабря 2026 г.",
        s3=("Рекламу предоставляет сервис Google AdMob.",
            "Takanic бесплатна. В ней есть только один вид рекламы, и он необязателен: на экране результатов можно посмотреть рекламу с вознаграждением, чтобы удвоить монеты за этот заброс. Сама по себе реклама никогда не запускается."),
        s4=("Если вы не разрешите отслеживание", "При первом запуске игры появляется запрос Apple на разрешение отслеживания."),
        faq="Takanic бесплатна и существует за счёт необязательной рекламы. Сама по себе реклама никогда не запускается: на экране результатов нажмите {DOUBLE} и посмотрите короткий ролик, чтобы удвоить монеты за этот заброс. При желании можно играть вообще без рекламы. Покупок в игре нет."),
    "ja": dict(
        date="2026年12月28日",
        s3=("広告は Google の AdMob サービスにより提供されます。",
            "Takanic は無料です。広告は1種類だけで、視聴は任意です。結果画面でリワード広告を見ることを選ぶと、その回のコインが2倍になります。広告が自動的に再生されることはありません。"),
        s4=("トラッキングを許可しない場合", "本ゲームを初めて起動すると、Apple のトラッキング許可の確認が表示されます。"),
        faq="Takanic は無料で、任意の広告によって支えられています。広告が自動的に再生されることはありません。結果画面で {DOUBLE} をタップして短い広告を見ると、その回のコインが2倍になります。広告を一切見ずに遊ぶこともできます。ゲーム内での購入はありません。"),
    "ko": dict(
        date="2026년 12월 28일",
        s3=("광고는 Google의 AdMob 서비스가 제공합니다.",
            "Takanic은 무료입니다. 광고는 한 종류뿐이며 선택 사항입니다. 결과 화면에서 원하면 보상형 광고를 시청해 그 판의 코인을 두 배로 받을 수 있습니다. 광고가 저절로 재생되는 일은 없습니다."),
        s4=("추적을 허용하지 않으면", "게임을 처음 실행하면 Apple의 추적 허용 요청이 표시됩니다."),
        faq="Takanic은 무료이며 선택형 광고로 운영됩니다. 광고가 저절로 재생되는 일은 없습니다. 결과 화면에서 {DOUBLE} 버튼을 탭하고 짧은 광고를 보면 그 판의 코인이 두 배가 됩니다. 원하면 광고를 전혀 보지 않고 플레이할 수도 있습니다. 게임 내 구매는 없습니다."),
    "zh-Hans": dict(
        date="2026年12月28日",
        s3=("广告由 Google 的 AdMob 服务提供。",
            "Takanic 是免费的。游戏中只有一种广告，而且是可选的：在结算页面，您可以自愿选择观看激励广告，使该轮的金币翻倍。任何广告都不会自动播放。"),
        s4=("如果您不允许跟踪", "首次打开游戏时，会显示 Apple 的跟踪许可请求。"),
        faq="Takanic 是免费的，靠可选广告支持。任何广告都不会自动播放：在结算页面轻点 {DOUBLE} 并观看一段简短广告，即可让该轮的金币翻倍。您也可以完全不看广告来玩。游戏中没有任何购买项目。"),
    "zh-Hant": dict(
        date="2026年12月28日",
        s3=("廣告由 Google 的 AdMob 服務提供。",
            "Takanic 是免費的。遊戲中只有一種廣告，而且可自由選擇：在結算畫面，您可以自行選擇觀看獎勵廣告，讓該輪的金幣加倍。任何廣告都不會自動播放。"),
        s4=("如果您不允許追蹤", "第一次開啟遊戲時，會顯示 Apple 的追蹤許可要求。"),
        faq="Takanic 是免費的，由可自由選擇的廣告支持。任何廣告都不會自動播放：在結算畫面點一下 {DOUBLE} 並觀看一段簡短廣告，即可讓該輪的金幣加倍。您也可以完全不看廣告來玩。遊戲中沒有任何購買項目。"),
    "ar": dict(
        date="28 ديسمبر 2026",
        s3=("تُقدَّم الإعلانات عبر خدمة AdMob",
            "Takanic مجانية. وفيها نوع واحد فقط من الإعلانات، وهو اختياري: في شاشة النتائج يمكنك أن تختار مشاهدة إعلان بمكافأة لمضاعفة عملات تلك الرمية. ولا يعمل أي إعلان من تلقاء نفسه."),
        s4=("إذا لم تسمح بالتتبّع", "عند فتح اللعبة لأول مرة يظهر طلب Apple للإذن بالتتبّع."),
        faq="Takanic مجانية وتدعمها إعلانات اختيارية. لا يعمل أي إعلان من تلقاء نفسه: في شاشة النتائج اضغط على {DOUBLE} وشاهد إعلانًا قصيرًا لمضاعفة عملات تلك الرمية. ويمكنك اللعب دون مشاهدة أي إعلان إن شئت. لا توجد مشتريات في اللعبة."),
    "id": dict(
        date="28 Desember 2026",
        s3=("Iklan disediakan oleh layanan AdMob",
            "Takanic gratis. Hanya ada satu jenis iklan, dan sifatnya opsional: di layar hasil, Anda dapat memilih menonton iklan berhadiah agar koin dari lemparan itu menjadi dua kali lipat. Tidak ada iklan yang diputar dengan sendirinya."),
        s4=("Jika Anda tidak mengizinkan pelacakan", "Saat Anda pertama kali membuka game ini, permintaan izin pelacakan dari Apple akan ditampilkan."),
        faq="Takanic gratis dan didukung oleh iklan opsional. Tidak ada iklan yang diputar dengan sendirinya: di layar hasil, ketuk {DOUBLE} dan tonton iklan singkat agar koin dari lemparan itu menjadi dua kali lipat. Jika mau, Anda dapat bermain tanpa menonton iklan sama sekali. Tidak ada pembelian dalam game."),
    "vi": dict(
        date="ngày 28 tháng 12 năm 2026",
        s3=("Quảng cáo được cung cấp bởi dịch vụ AdMob",
            "Takanic miễn phí. Trò chơi chỉ có một loại quảng cáo và không bắt buộc: ở màn hình kết quả, bạn có thể chọn xem quảng cáo có thưởng để nhân đôi số xu của lần câu đó. Không có quảng cáo nào tự phát."),
        s4=("Nếu bạn không cho phép theo dõi", "Khi bạn mở trò chơi lần đầu, yêu cầu cấp quyền theo dõi của Apple sẽ xuất hiện."),
        faq="Takanic miễn phí và được duy trì nhờ quảng cáo không bắt buộc. Không có quảng cáo nào tự phát: ở màn hình kết quả, chạm {DOUBLE} và xem một quảng cáo ngắn để nhân đôi số xu của lần câu đó. Nếu muốn, bạn có thể chơi mà không xem quảng cáo nào. Trò chơi không có mua hàng."),
    "th": dict(
        date="28 ธันวาคม 2569",
        s3=("โฆษณาให้บริการโดย AdMob",
            "Takanic เล่นได้ฟรี ในเกมมีโฆษณาเพียงประเภทเดียวและเป็นทางเลือก คือที่หน้าจอสรุปผล คุณเลือกดูโฆษณาแบบมีรางวัลเพื่อรับเหรียญของรอบนั้นเป็นสองเท่าได้ ไม่มีโฆษณาใดเล่นขึ้นมาเอง"),
        s4=("หากคุณไม่อนุญาตให้ติดตาม", "เมื่อคุณเปิดเกมเป็นครั้งแรก คำขออนุญาตให้ติดตามของ Apple จะปรากฏขึ้น"),
        faq="Takanic เล่นได้ฟรีและอยู่ได้ด้วยโฆษณาที่เลือกดูได้ ไม่มีโฆษณาใดเล่นขึ้นมาเอง ที่หน้าจอสรุปผล แตะ {DOUBLE} แล้วดูโฆษณาสั้น ๆ เพื่อรับเหรียญของรอบนั้นเป็นสองเท่า หากต้องการ คุณเล่นโดยไม่ดูโฆษณาเลยก็ได้ ในเกมไม่มีการซื้อใด ๆ"),
}

NO_SPACE = ("ja", "zh-Hans", "zh-Hant")


def _lead(text, keep_new, lang, where):
    keep, new = keep_new
    assert text.count(keep) == 1, "%s %s: the old text changed" % (lang, where)
    i = text.index(keep)
    assert "\n\n" not in text[:i].strip(), (lang, where)
    return "\n" + new + ("" if lang in NO_SPACE else " ") + text[i:]


def apply(T):
    assert sorted(REWARDED) == sorted(T), sorted(set(REWARDED) ^ set(T))
    for lang, r in REWARDED.items():
        t = T[lang]
        t["date"] = r["date"]
        secs = [list(s) for s in t["privacy"]["sections"]]
        assert len(secs) == 11, lang
        secs[0][1] = texts_noads._swap(secs[0][1], texts_noads.NOADS[lang]["s1"], lang + " s1")
        secs[2][1] = _lead(secs[2][1], r["s3"], lang, "s3")
        secs[3][1] = _lead(secs[3][1], r["s4"], lang, "s4")
        t["privacy"]["sections"] = [tuple(s) for s in secs]
        faq = t["support"]["faq"]
        assert len(faq) == 8 and "{DOUBLE}" in faq[5][1], lang
        faq[5] = (faq[5][0], r["faq"])
