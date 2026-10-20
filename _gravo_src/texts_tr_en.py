# Turkish (the original, binding text) and English.
# Placeholders: {GP} {PS} {MAC} Google links, {PATH} iOS tracking settings path,
# {PBTN} {LANGBTN} {SON} {SOFF} in-game button labels (from game_labels.json),
# {TR}..{/TR} link to the Turkish text, {PRIV}..{/PRIV} link to the privacy page,
# {DATE} the date below. In section bodies a blank line starts a new paragraph
# and lines starting with "- " form a list.

TEXTS = {}

TEXTS["tr"] = dict(
    name="Türkçe", dir="ltr", hl="tr", date="20 Ekim 2026",
    path="Ayarlar › Gizlilik ve Güvenlik › Takip",
    terms="Kullanım koşulları (Apple standart lisans sözleşmesi)",
    privacy=dict(
        title="Gizlilik Politikası",
        updated="Son güncelleme: {DATE}",
        intro="Bu metin, iPhone için geliştirilen <b>Gravo: Block Puzzle</b> oyununu (“Gravo” veya “oyun”) oynarken hangi verilerin işlendiğini açıklar. Gravo, Emre Hancızade (“biz”) tarafından geliştirilmekte ve yayımlanmaktadır.",
        summary_title="Kısaca",
        summary=[
            "Hesap, üyelik ve uygulama içi satın alma yoktur.",
            "İlerlemeniz ve ayarlarınız yalnızca cihazınızda saklanır; bize gönderilmez.",
            "Biz sizinle ilgili kişisel veri toplamayız.",
            "Reklamları Google AdMob gösterir ve cihaz ile kullanım verisi toplar. Takip için Apple’ın izin penceresi; Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre’de ayrıca Google’ın onay formu gösterilir.",
        ],
        sections=[
            ("1. Cihazınızda saklanan bilgiler", """
Bölüm ilerlemeniz, yıldızlarınız, en iyi skorunuz, dil ve ses tercihiniz ile reklamların sıklığını ayarlamak için tutulan sayaçlar (örneğin son reklamın ne zaman gösterildiği) yalnızca cihazınızda, oyunun kendi depolama alanında saklanır. Bu bilgiler bize veya başka birine gönderilmez; bizde bir kopyası bulunmaz. Oyunu sildiğinizde bu bilgiler de silinir. Cihazınızın iCloud veya bilgisayar yedeklerine, Apple’ın koşulları çerçevesinde dahil olabilirler.
"""),
            ("2. Hesap, satın alma ve cihaz izinleri", """
Gravo’da hesap açma, giriş yapma veya uygulama içi satın alma yoktur. Oyun konum, kişiler, fotoğraflar, kamera veya mikrofon erişimi istemez. İstenen tek izin, aşağıda açıklanan takip iznidir.
"""),
            ("3. Reklamlar (Google AdMob)", """
Gravo ücretsizdir ve reklam gösterir: bazı bölüm sonlarında ve sonsuz modda oyun bittiğinde tam ekran reklam; takıldığınızda isterseniz izleyebileceğiniz ödüllü reklam. Reklamlar Google’ın AdMob hizmetiyle sunulur. Oyuna eklenen Google Mobile Ads yazılımı; reklamları göstermek, ölçmek ve sahte tıklama ile kötüye kullanımı önlemek için şu verileri toplayabilir:

- cihaz tanımlayıcıları: reklam kimliği (IDFA; yalnızca takibe izin verirseniz) ve diğer cihaz tanımlayıcıları,
- IP adresi ve buradan çıkarılan yaklaşık konum,
- cihaz bilgileri (model, işletim sistemi sürümü, dil, ekran),
- kullanım ve reklam etkileşimi verileri (gösterilen reklamlar, dokunmalar, uygulamanın açılması),
- teşhis verileri (çökme ve performans kayıtları).

Bu veriler Google tarafından Google’ın kendi gizlilik politikası kapsamında işlenir: {GP}. Google’ın, hizmetlerini kullanan uygulamalardan gelen bilgileri nasıl kullandığı burada açıklanır: {PS}. Bu ham veriler bize iletilmez; biz yalnızca toplu raporlar görürüz (örneğin gösterilen reklam sayısı ve elde edilen gelir).

Reklam içeriği, genel izleyici kitlesine ebeveyn rehberliğiyle uygun (PG) içerikle sınırlandırılmıştır.
"""),
            ("4. Takip izni (App Tracking Transparency)", """
Oyunu ilk açtığınızda Google’ın hazırladığı kısa bir açıklama ekranı, ardından Apple’ın takip izni penceresi gösterilir. İzin vermezseniz reklam kimliğiniz paylaşılmaz ve diğer şirketlerin uygulama ve web sitelerindeki etkinliğinize dayalı kişiselleştirilmiş reklam gösterilmez; reklamlar yine gösterilir, ancak ilginize daha az uygun olabilir. Tercihinizi istediğiniz zaman {PATH} menüsünden değiştirebilirsiniz.
"""),
            ("5. Avrupa’daki kullanıcılar için onay", """
Avrupa Ekonomik Alanı, Birleşik Krallık veya İsviçre’deyseniz reklamlar yüklenmeden önce Google’ın onay yönetim aracıyla (User Messaging Platform) bir onay formu gösterilir. Bu formda kişiselleştirilmiş reklamlara ve ilgili veri kullanımlarına onay verebilir veya bunları reddedebilirsiniz. Kararınızı daha sonra oyunun ana menüsündeki {PBTN} düğmesiyle değiştirebilirsiniz; bu düğme yalnızca onayın gerektiği bölgelerde görünür.
"""),
            ("6. Çocuklar", """
Gravo genel kitleye yönelik bir oyundur ve özellikle 13 yaşından küçük çocuklara yönelik olarak tasarlanmamıştır.
"""),
            ("7. Bize e-posta gönderirseniz", """
Destek için bize yazdığınızda e-posta adresiniz ve mesajınızın içeriği bize ulaşır. Bunları yalnızca size yanıt vermek için kullanır, bu amaç için gerekli olduğu sürece saklar ve üçüncü kişilerle paylaşmayız.
"""),
            ("8. Haklarınız", """
6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK), Avrupa Birliği Genel Veri Koruma Tüzüğü (GDPR) ve benzeri mevzuat kapsamında; kişisel verilerinize erişme, bunların düzeltilmesini veya silinmesini isteme ve işlenmesine itiraz etme gibi haklarınız bulunmaktadır. Bize gönderdiğiniz e-postalar dışında sizinle ilgili kişisel veri tutmadığımızdan, reklam verilerine ilişkin talepleriniz için Google’ın araçlarını da kullanabilirsiniz: {MAC}. Her türlü soru ve talebiniz için bize aşağıdaki adresten ulaşabilirsiniz.
"""),
            ("9. Değişiklikler", """
Bu politikayı güncelleyebiliriz. Güncel metin her zaman bu sayfada yer alır; en üstteki tarih son değişikliği gösterir.
"""),
            ("10. Dil", """
Bu politika Türkçe olarak hazırlanmıştır; diğer dillerdeki metinler çeviridir. Metinler arasında farklılık olması halinde Türkçe metin esas alınır.
"""),
            ("11. İletişim", ""),
        ],
    ),
    support=dict(
        title="Destek",
        intro="Bir sorun mu yaşıyorsunuz, bir öneriniz mi var? Bize yazın:",
        note="Genellikle birkaç iş günü içinde yanıt veririz. iPhone modelinizi, iOS sürümünüzü ve sorunun hangi bölümde ya da ekranda olduğunu yazarsanız size daha hızlı yardımcı olabiliriz.",
        faq_title="Sık sorulan sorular",
        faq=[
            ("İlerlemem nerede saklanıyor?",
             "Yalnızca bu iPhone’da. Hesap veya bulut kaydı yoktur. Oyunu silerseniz ilerlemeniz de silinir ve biz geri getiremeyiz. Yeni bir iPhone’a geçerken iCloud yedeğinden ya da eski telefondan aktarımla kurulum yaparsanız ilerlemeniz genellikle birlikte gelir."),
            ("Oyunun dilini nasıl değiştiririm?",
             "Gravo ilk açılışta iPhone’unuzun dilini kullanır (16 dil). Değiştirmek için ana menüde {LANGBTN} düğmesine dokunup listeden seçin."),
            ("Sesi nasıl kapatırım?",
             "Ana menüde {SON} düğmesine dokunun; düğme {SOFF} olur."),
            ("Sarsıntı nedir?",
             "Takıldığınızda tahtayı sallar: bütün bloklar kendi sütununda aşağı düşer ve dolan satırlar silinir. Satır sildikçe sağ üstteki çubuk dolar ve sarsıntı hakkı kazanırsınız. Kullanmak için turuncu rozete dokunun."),
            ("Neden reklam görüyorum?",
             "Gravo ücretsizdir ve reklamlarla desteklenir. Oyun sırasında reklam çıkmaz; tam ekran reklamlar yalnızca bazı bölüm sonlarında ve sonsuz modda oyun bittiğinde gösterilir. Ödüllü reklamlar isteğe bağlıdır: sarsıntı hakkınız bittiğinde kısa bir reklam izleyip bir sarsıntı kazanabilirsiniz. Oyunda satın alma yoktur."),
            ("Reklam ve gizlilik tercihlerimi nasıl değiştiririm?",
             "Takip izni: {PATH}. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre’de ayrıca ana menüdeki {PBTN} düğmesi. Ayrıntılar {PRIV}Gizlilik Politikası{/PRIV}’nda."),
            ("Uygunsuz bir reklam gördüm.",
             "Lütfen reklamı ve ne zaman gördüğünüzü, mümkünse bir ekran görüntüsüyle birlikte bize e-postayla bildirin."),
        ],
    ),
    index=dict(
        desc="Gravo, iPhone için bir blok bulmaca oyunu. Blokları yerleştir, satır ve sütunları sil; hamlen kalmayınca tahtayı salla, bloklar aşağı düşsün. 50 bölüm ve sonsuz mod, 16 dilde.",
        privacy_sub="Hangi veriler işleniyor, reklam tercihleri",
        support_sub="Sık sorulan sorular ve iletişim",
    ),
)

TEXTS["en"] = dict(
    name="English", dir="ltr", hl="en", date="20 October 2026",
    path="Settings › Privacy &amp; Security › Tracking",
    terms="Terms of use (Apple’s standard licence agreement)",
    privacy=dict(
        title="Privacy Policy",
        updated="Last updated: {DATE}",
        intro="This policy explains what data is processed when you play <b>Gravo: Block Puzzle</b> (“Gravo” or “the game”) on iPhone. Gravo is developed and published by Emre Hancızade (“we”, “us”).",
        summary_title="In short",
        summary=[
            "No accounts, no sign-up and no in-app purchases.",
            "Your progress and settings are stored only on your device and are never sent to us.",
            "We do not collect personal data about you.",
            "Ads are served by Google AdMob, which collects device and usage data. Apple’s tracking prompt asks for your permission, and in the European Economic Area, the UK and Switzerland Google’s consent form is shown as well.",
        ],
        sections=[
            ("1. Information stored on your device", """
Your level progress, stars, best score, language and sound settings, and the counters used to space out ads (for example, when the last ad was shown) are stored only on your device, in the game’s own storage. They are not sent to us or to anyone else, and we have no copy of them. Deleting the game deletes this information. It may be included in your device’s iCloud or computer backups, under Apple’s terms.
"""),
            ("2. Accounts, purchases and device permissions", """
Gravo has no accounts, no log-in and no in-app purchases. The game does not ask for access to your location, contacts, photos, camera or microphone. The only permission it asks for is the tracking permission described below.
"""),
            ("3. Advertising (Google AdMob)", """
Gravo is free and shows ads: full-screen ads after some levels and when an endless game ends, and optional rewarded ads you can choose to watch when you are stuck. Ads are provided by Google’s AdMob service. The Google Mobile Ads software included in the game may collect the following data to show and measure ads and to prevent fraud and abuse:

- device identifiers: the advertising identifier (IDFA, only if you allow tracking) and other device identifiers,
- IP address and the approximate location derived from it,
- device information (model, operating system version, language, screen),
- usage and ad interaction data (ads shown, taps, app launches),
- diagnostic data (crash and performance logs).

Google processes this data under its own privacy policy: {GP}. How Google uses information from apps that use its services is explained here: {PS}. This raw data is not passed on to us; we only see aggregated reports (such as the number of ads shown and the revenue earned).

Ad content is limited to material suitable for general audiences with parental guidance (PG).
"""),
            ("4. Tracking permission (App Tracking Transparency)", """
When you first open the game, a short explanation screen prepared by Google is shown, followed by Apple’s tracking permission prompt. If you do not allow tracking, your advertising identifier is not shared and you will not see ads personalised based on your activity in other companies’ apps and websites; you will still see ads, but they may be less relevant to you. You can change your choice at any time in {PATH}.
"""),
            ("5. Consent for users in Europe", """
If you are in the European Economic Area, the United Kingdom or Switzerland, a consent form from Google’s consent management tool (User Messaging Platform) is shown before any ads are loaded. In this form you can consent to, or refuse, personalised ads and related uses of data. You can change your decision later with the {PBTN} button in the game’s main menu; this button appears only in regions where consent is required.
"""),
            ("6. Children", """
Gravo is a game for a general audience and is not specifically designed for children under 13.
"""),
            ("7. If you email us", """
When you write to us for support, we receive your email address and the content of your message. We use them only to reply to you, keep them only as long as needed for that purpose, and do not share them with third parties.
"""),
            ("8. Your rights", """
Under the Turkish Personal Data Protection Law No. 6698 (KVKK), the EU General Data Protection Regulation (GDPR) and similar laws, you have rights such as to access your personal data, to ask for it to be corrected or deleted, and to object to its processing. Since we hold no personal data about you other than emails you send us, you can also use Google’s tools for requests about advertising data: {MAC}. You can contact us with any question or request at the address below.
"""),
            ("9. Changes", """
We may update this policy. The current version is always on this page; the date at the top shows the latest change.
"""),
            ("10. Language", """
This policy was written in Turkish; versions in other languages are translations. If they differ, the {TR}Turkish text{/TR} prevails.
"""),
            ("11. Contact", ""),
        ],
    ),
    support=dict(
        title="Support",
        intro="Having a problem, or have an idea? Write to us:",
        note="We usually reply within a few business days. Telling us your iPhone model, your iOS version and the level or screen where the problem happens helps us help you faster.",
        faq_title="Frequently asked questions",
        faq=[
            ("Where is my progress saved?",
             "Only on this iPhone. There is no account and no cloud save. If you delete the game, your progress is deleted too, and we cannot bring it back. When you move to a new iPhone, setting it up from an iCloud backup or by transferring from your old phone usually brings your progress along."),
            ("How do I change the language?",
             "Gravo starts in your iPhone’s language (16 languages). To change it, tap {LANGBTN} in the main menu and pick one from the list."),
            ("How do I turn the sound off?",
             "Tap {SON} in the main menu; it changes to {SOFF}."),
            ("What is a shake?",
             "When you are stuck, a shake rattles the board: every block falls down its column and full lines are cleared. Clearing lines fills the bar in the top right and earns you shakes. Tap the orange badge to use one."),
            ("Why do I see ads?",
             "Gravo is free and supported by ads. There are no ads during play; full-screen ads appear only after some levels and when an endless game ends. Rewarded ads are optional: when you are out of shakes, you can watch a short ad to earn one. There are no purchases in the game."),
            ("How do I change my ad and privacy choices?",
             "Tracking permission: {PATH}. In the European Economic Area, the UK and Switzerland, also the {PBTN} button in the main menu. Details are in the {PRIV}Privacy Policy{/PRIV}."),
            ("I saw an inappropriate ad.",
             "Please email us what the ad showed and when you saw it, with a screenshot if you can."),
        ],
    ),
    index=dict(
        desc="Gravo is a block puzzle game for iPhone. Place blocks, clear rows and columns, and when you run out of moves, shake the board and let the blocks fall. 50 levels plus an endless mode, in 16 languages.",
        privacy_sub="What data is processed, ad choices",
        support_sub="Frequently asked questions and contact",
    ),
)
