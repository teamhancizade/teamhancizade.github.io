"""Gravo version 1.0 has no ads (see the game's project.godot): this turns the
ad pages' texts into the ad-free ones, in place, for every language.

- the privacy summary's ad bullet is replaced,
- section 1 no longer lists the ad counters, section 2 says that no permission
  at all is asked, sections 3-5 (ads, tracking, consent) are left out and the
  rest are renumbered,
- section 8 drops the Google ad tools, section 9 promises an update before any
  version with ads,
- the support page drops its three ad questions, the home page's privacy card
  drops "ad choices", and the date moves to the day of the change.

build.py calls apply() while ADS is False. Each swap checks that the old text
is still there, so a changed ad text can't silently survive.
"""
import re

NOADS = {'tr': {'date': '19 Kasım 2026',
        'sum4': 'Oyunda reklam yoktur ve oyun hiçbir izin istemez. Ne biz ne de üçüncü bir taraf, oyun aracılığıyla sizinle ilgili veri toplar.',
        's1': ('ile reklamların sıklığını ayarlamak için tutulan sayaçlar (örneğin son reklamın ne zaman gösterildiği)',
               'ile birkaç oyun sayacı (örneğin biten oyun sayısı)'),
        's2': ('İstenen tek izin, aşağıda açıklanan takip iznidir.',
               'Takip izni de istemez. Oyunda reklam, analiz aracı veya veri toplayan başka bir üçüncü taraf yazılım yoktur; oyun internete bağlanmaz.'),
        's8': ('Bize gönderdiğiniz e-postalar dışında sizinle ilgili kişisel veri tutmadığımızdan, reklam verilerine ilişkin talepleriniz için Google’ın '
               'araçlarını da kullanabilirsiniz: {MAC}.',
               'Oyun sizinle ilgili veri toplamadığından, elimizde bulunabilecek tek kişisel veri bize gönderdiğiniz e-postalardır.'),
        's9': ' Oyunun ileriki bir sürümüne reklam eklenirse, bu politikayı o sürüm yayımlanmadan önce güncelleyeceğiz.',
        'privacy_sub': 'Hangi veriler işleniyor'},
 'en': {'date': '19 November 2026',
        'sum4': 'The game has no ads and asks for no permissions. Neither we nor any third party collect data about you through it.',
        's1': ('and the counters used to space out ads (for example, when the last ad was shown)',
               'and a few game counters (for example, the number of games finished)'),
        's2': ('The only permission it asks for is the tracking permission described below.',
               'It does not ask for tracking permission either. It contains no ads, no analytics and no other third-party software that collects data, and it '
               'does not connect to the internet.'),
        's8': ('Since we hold no personal data about you other than emails you send us, you can also use Google’s tools for requests about advertising data: '
               '{MAC}.',
               'The game collects no data about you, so the only personal data we may hold is the emails you send us.'),
        's9': ' If a future version of the game adds ads, we will update this policy before that version is released.',
        'privacy_sub': 'What data is processed'},
 'de': {'date': '19. November 2026',
        'sum4': 'Das Spiel enthält keine Werbung und fragt nach keinen Berechtigungen. Weder wir noch Dritte erheben über das Spiel Daten über Sie.',
        's1': ('sowie Zähler, mit denen der Abstand zwischen Anzeigen gesteuert wird (zum Beispiel, wann die letzte Anzeige gezeigt wurde)',
               'sowie einige Spielzähler (zum Beispiel die Zahl der beendeten Spiele)'),
        's2': ('Die einzige Erlaubnis, um die es bittet, ist die unten beschriebene Tracking-Erlaubnis.',
               'Auch eine Tracking-Erlaubnis wird nicht erfragt. Das Spiel enthält keine Werbung, keine Analysetools und keine andere Drittanbieter-Software, '
               'die Daten erhebt, und es stellt keine Internetverbindung her.'),
        's8': ('Da wir außer den E-Mails, die Sie uns senden, keine personenbezogenen Daten über Sie speichern, können Sie für Anliegen zu Werbedaten auch die '
               'Tools von Google nutzen: {MAC}.',
               'Das Spiel erhebt keine Daten über Sie; die einzigen personenbezogenen Daten, die wir haben können, sind die E-Mails, die Sie uns senden.'),
        's9': ' Falls eine künftige Version des Spiels Werbung enthält, aktualisieren wir diese Erklärung, bevor diese Version erscheint.',
        'privacy_sub': 'Welche Daten verarbeitet werden'},
 'fr': {'date': '19 novembre 2026',
        'sum4': 'Le jeu ne contient pas de publicité et ne demande aucune autorisation. Ni nous ni aucun tiers ne collectons de données vous concernant par '
                'son intermédiaire.',
        's1': ('ainsi que les compteurs servant à espacer les publicités (par exemple, le moment où la dernière publicité a été affichée)',
               'ainsi que quelques compteurs de jeu (par exemple, le nombre de parties terminées)'),
        's2': ('La seule autorisation demandée est l’autorisation de suivi décrite ci-dessous.',
               'Il ne demande pas non plus d’autorisation de suivi. Il ne contient ni publicité, ni outil d’analyse, ni aucun autre logiciel tiers qui '
               'collecte des données, et il ne se connecte pas à Internet.'),
        's8': ('Comme nous ne détenons aucune donnée personnelle vous concernant en dehors des e-mails que vous nous envoyez, vous pouvez aussi utiliser les '
               'outils de Google pour vos demandes relatives aux données publicitaires : {MAC}.',
               'Le jeu ne collecte aucune donnée vous concernant ; les seules données personnelles que nous pouvons détenir sont les e-mails que vous nous '
               'envoyez.'),
        's9': ' Si une future version du jeu ajoute de la publicité, nous mettrons à jour cette politique avant la sortie de cette version.',
        'privacy_sub': 'Données traitées'},
 'es': {'date': '19 de noviembre de 2026',
        'sum4': 'El juego no tiene anuncios y no pide ningún permiso. Ni nosotros ni ningún tercero recopilamos datos sobre ti a través de él.',
        's1': ('y los contadores que sirven para espaciar los anuncios (por ejemplo, cuándo se mostró el último anuncio)',
               'y algunos contadores del juego (por ejemplo, el número de partidas terminadas)'),
        's2': ('El único permiso que solicita es el permiso de rastreo descrito más abajo.',
               'Tampoco pide permiso de rastreo. No contiene anuncios, herramientas de análisis ni otro software de terceros que recopile datos, y no se '
               'conecta a internet.'),
        's8': ('Como no guardamos datos personales sobre ti aparte de los correos que nos envíes, también puedes usar las herramientas de Google para '
               'solicitudes sobre datos publicitarios: {MAC}.',
               'El juego no recopila datos sobre ti; los únicos datos personales que podemos tener son los correos que nos envíes.'),
        's9': ' Si una versión futura del juego añade anuncios, actualizaremos esta política antes de que se publique esa versión.',
        'privacy_sub': 'Qué datos se tratan'},
 'pt': {'date': '19 de novembro de 2026',
        'sum4': 'O jogo não tem anúncios e não pede nenhuma permissão. Nem nós nem terceiros coletamos dados sobre você por meio dele.',
        's1': ('e os contadores usados para espaçar os anúncios (por exemplo, quando o último anúncio foi exibido)',
               'e alguns contadores do jogo (por exemplo, o número de partidas concluídas)'),
        's2': ('A única permissão solicitada é a permissão de rastreamento descrita abaixo.',
               'Também não pede permissão de rastreamento. Ele não contém anúncios, ferramentas de análise nem outro software de terceiros que colete dados, e '
               'não se conecta à internet.'),
        's8': ('Como não mantemos dados pessoais sobre você além dos e-mails que você nos envia, você também pode usar as ferramentas do Google para '
               'solicitações sobre dados de publicidade: {MAC}.',
               'O jogo não coleta dados sobre você; os únicos dados pessoais que podemos ter são os e-mails que você nos envia.'),
        's9': ' Se uma versão futura do jogo incluir anúncios, atualizaremos esta política antes do lançamento dessa versão.',
        'privacy_sub': 'Quais dados são tratados'},
 'it': {'date': '19 novembre 2026',
        'sum4': 'Il gioco non ha pubblicità e non chiede alcuna autorizzazione. Né noi né terze parti raccogliamo dati su di te tramite il gioco.',
        's1': ('e i contatori usati per distanziare gli annunci (ad esempio, quando è stato mostrato l’ultimo annuncio)',
               'e alcuni contatori di gioco (ad esempio il numero di partite concluse)'),
        's2': ('L’unica autorizzazione richiesta è quella di tracciamento descritta di seguito.',
               'Non chiede nemmeno l’autorizzazione al tracciamento. Non contiene pubblicità, strumenti di analisi né altri software di terze parti che '
               'raccolgono dati, e non si connette a Internet.'),
        's8': ('Poiché non conserviamo dati personali che ti riguardano, a parte le e-mail che ci invii, per le richieste sui dati pubblicitari puoi usare '
               'anche gli strumenti di Google: {MAC}.',
               'Il gioco non raccoglie dati su di te; gli unici dati personali che possiamo avere sono le e-mail che ci invii.'),
        's9': ' Se una versione futura del gioco aggiungerà pubblicità, aggiorneremo questa informativa prima del rilascio di quella versione.',
        'privacy_sub': 'Quali dati vengono trattati'},
 'ru': {'date': '19 ноября 2026 г.',
        'sum4': 'В игре нет рекламы, и она не запрашивает никаких разрешений. Ни мы, ни третьи лица не собираем через неё данные о вас.',
        's1': ('а также счётчики, по которым регулируется частота рекламы (например, когда была показана последняя реклама)',
               'а также несколько игровых счётчиков (например, число завершённых игр)'),
        's2': ('Единственное разрешение, которое она запрашивает, — разрешение на отслеживание, описанное ниже.',
               'Разрешение на отслеживание она тоже не запрашивает. В игре нет рекламы, аналитики и другого стороннего ПО, собирающего данные, и она не '
               'подключается к интернету.'),
        's8': ('Поскольку мы не храним о вас персональных данных, кроме писем, которые вы нам отправляете, по вопросам рекламных данных вы также можете '
               'воспользоваться инструментами Google: {MAC}.',
               'Игра не собирает о вас никаких данных; единственные персональные данные, которые могут быть у нас, — это письма, которые вы нам отправляете.'),
        's9': ' Если в будущей версии игры появится реклама, мы обновим эту политику до выхода этой версии.',
        'privacy_sub': 'Какие данные обрабатываются'},
 'ja': {'date': '2026年11月19日',
        'sum4': '本ゲームには広告がなく、いかなる許可も求めません。当方も第三者も、本ゲームを通じてお客様に関するデータを収集しません。',
        's1': ('および広告の間隔を調整するためのカウンター（最後に広告が表示された時刻など）', 'およびゲーム内のカウンター（終了したゲームの回数など）'),
        's2': ('本ゲームが求める唯一の許可は、以下に説明するトラッキングの許可です。', 'トラッキングの許可も求めません。本ゲームには広告、分析ツール、その他データを収集する第三者のソフトウェアは含まれておらず、インターネットにも接続しません。'),
        's8': ('当方はお客様から送られたメール以外にお客様の個人データを保有していないため、広告データに関するご請求には Google のツールもご利用いただけます：{MAC}。', '本ゲームはお客様に関するデータを収集しないため、当方が保有しうる個人データはお客様から送られたメールのみです。'),
        's9': '今後のバージョンで広告を追加する場合は、そのバージョンの公開前に本ポリシーを更新します。',
        'privacy_sub': '処理されるデータ'},
 'ko': {'date': '2026년 11월 19일',
        'sum4': '게임에는 광고가 없으며 어떤 권한도 요청하지 않습니다. 당사도, 제3자도 게임을 통해 이용자에 관한 데이터를 수집하지 않습니다.',
        's1': ('그리고 광고 간격을 조절하기 위한 카운터(예: 마지막 광고가 표시된 시각)', '그리고 몇 가지 게임 카운터(예: 끝낸 게임 수)'),
        's2': ('요청하는 유일한 권한은 아래에 설명된 추적 허용입니다.', '추적 허용도 요청하지 않습니다. 게임에는 광고, 분석 도구 또는 데이터를 수집하는 기타 제3자 소프트웨어가 없으며, 인터넷에 연결하지 않습니다.'),
        's8': ('당사는 이용자가 보낸 이메일 외에는 이용자에 관한 개인정보를 보유하지 않으므로, 광고 데이터와 관련된 요청에는 Google의 도구도 이용할 수 있습니다: {MAC}.',
               '게임은 이용자에 관한 데이터를 수집하지 않으므로, 당사가 보유할 수 있는 개인정보는 이용자가 보낸 이메일뿐입니다.'),
        's9': ' 향후 버전에 광고가 추가되면, 해당 버전이 출시되기 전에 이 방침을 업데이트하겠습니다.',
        'privacy_sub': '처리되는 데이터'},
 'zh-Hans': {'date': '2026年11月19日',
             'sum4': '本游戏没有广告，也不请求任何权限。我们和任何第三方都不会通过本游戏收集关于您的数据。',
             's1': ('以及用于控制广告间隔的计数器（例如上一次显示广告的时间）', '以及一些游戏计数器（例如已完成的局数）'),
             's2': ('它唯一请求的权限是下文所述的跟踪许可。', '它也不会请求跟踪许可。本游戏不含广告、分析工具或其他收集数据的第三方软件，也不会连接互联网。'),
             's8': ('由于除您发给我们的电子邮件外，我们不持有关于您的任何个人数据，因此对于广告数据相关的请求，您也可以使用 Google 的工具：{MAC}。', '本游戏不收集关于您的任何数据，因此我们可能持有的唯一个人数据是您发给我们的电子邮件。'),
             's9': '如果游戏的未来版本加入广告，我们将在该版本发布前更新本政策。',
             'privacy_sub': '处理哪些数据'},
 'zh-Hant': {'date': '2026年11月19日',
             'sum4': '本遊戲沒有廣告，也不要求任何權限。我們與任何第三方都不會透過本遊戲蒐集關於您的資料。',
             's1': ('以及用來控制廣告間隔的計數器（例如上一次顯示廣告的時間）', '以及一些遊戲計數器（例如已完成的局數）'),
             's2': ('它唯一要求的權限是下文所述的追蹤許可。', '它也不會要求追蹤許可。本遊戲不含廣告、分析工具或其他蒐集資料的第三方軟體，也不會連線網際網路。'),
             's8': ('由於除了您寄給我們的電子郵件之外，我們並未持有關於您的任何個人資料，因此有關廣告資料的請求，您也可以使用 Google 的工具：{MAC}。', '本遊戲不會蒐集關於您的任何資料，因此我們可能持有的唯一個人資料是您寄給我們的電子郵件。'),
             's9': '如果遊戲的未來版本加入廣告，我們會在該版本推出前更新本政策。',
             'privacy_sub': '處理哪些資料'},
 'ar': {'date': '19 نوفمبر 2026',
        'sum4': 'لا تحتوي اللعبة على إعلانات ولا تطلب أي أذونات. ولا نجمع نحن ولا أي جهة خارجية بيانات عنك من خلالها.',
        's1': ('إضافةً إلى العدّادات المستخدمة لتنظيم الفواصل بين الإعلانات (مثل وقت عرض آخر إعلان)',
               'إضافةً إلى بعض عدّادات اللعبة (مثل عدد الجولات المكتملة)'),
        's2': ('والإذن الوحيد الذي تطلبه هو إذن التتبّع الموضّح أدناه.',
               'ولا تطلب إذن التتبّع كذلك. ولا تحتوي اللعبة على إعلانات أو أدوات تحليل أو أي برامج أخرى تابعة لجهات خارجية تجمع البيانات، ولا تتصل بالإنترنت.'),
        's8': ('وبما أننا لا نحتفظ بأي بيانات شخصية عنك سوى الرسائل التي ترسلها إلينا، يمكنك أيضًا استخدام أدوات Google للطلبات المتعلقة ببيانات الإعلانات: '
               '{MAC}.',
               'ولا تجمع اللعبة أي بيانات عنك، لذا فإن البيانات الشخصية الوحيدة التي قد تكون لدينا هي الرسائل التي ترسلها إلينا.'),
        's9': ' وإذا أُضيفت إعلانات إلى إصدار مستقبلي من اللعبة، فسنحدّث هذه السياسة قبل طرح ذلك الإصدار.',
        'privacy_sub': 'البيانات التي تُعالَج'},
 'id': {'date': '19 November 2026',
        'sum4': 'Game ini tidak memiliki iklan dan tidak meminta izin apa pun. Baik kami maupun pihak ketiga tidak mengumpulkan data tentang Anda melalui game '
                'ini.',
        's1': ('serta penghitung yang digunakan untuk mengatur jarak antariklan (misalnya kapan iklan terakhir ditampilkan)',
               'serta beberapa penghitung game (misalnya jumlah permainan yang selesai)'),
        's2': ('Satu-satunya izin yang diminta adalah izin pelacakan yang dijelaskan di bawah.',
               'Game ini juga tidak meminta izin pelacakan. Game ini tidak berisi iklan, alat analitik, atau perangkat lunak pihak ketiga lain yang '
               'mengumpulkan data, dan tidak terhubung ke internet.'),
        's8': ('Karena kami tidak menyimpan data pribadi tentang Anda selain email yang Anda kirimkan, untuk permintaan terkait data iklan Anda juga dapat '
               'menggunakan alat Google: {MAC}.',
               'Game ini tidak mengumpulkan data tentang Anda, sehingga satu-satunya data pribadi yang mungkin kami miliki adalah email yang Anda kirimkan.'),
        's9': ' Jika versi game berikutnya menambahkan iklan, kami akan memperbarui kebijakan ini sebelum versi tersebut dirilis.',
        'privacy_sub': 'Data apa yang diproses'},
 'vi': {'date': 'ngày 19 tháng 11 năm 2026',
        'sum4': 'Trò chơi không có quảng cáo và không yêu cầu bất kỳ quyền nào. Cả chúng tôi lẫn bên thứ ba đều không thu thập dữ liệu về bạn qua trò chơi.',
        's1': ('cùng các bộ đếm dùng để giãn cách quảng cáo (ví dụ: thời điểm quảng cáo gần nhất được hiển thị)',
               'cùng một vài bộ đếm trong trò chơi (ví dụ: số ván đã chơi xong)'),
        's2': ('Quyền duy nhất trò chơi yêu cầu là quyền theo dõi được mô tả bên dưới.',
               'Trò chơi cũng không yêu cầu quyền theo dõi. Trò chơi không chứa quảng cáo, công cụ phân tích hay phần mềm bên thứ ba nào khác thu thập dữ '
               'liệu, và không kết nối Internet.'),
        's8': ('Vì chúng tôi không lưu giữ dữ liệu cá nhân nào về bạn ngoài những email bạn gửi cho chúng tôi, bạn cũng có thể dùng các công cụ của Google cho '
               'những yêu cầu liên quan đến dữ liệu quảng cáo: {MAC}.',
               'Trò chơi không thu thập dữ liệu nào về bạn, vì vậy dữ liệu cá nhân duy nhất chúng tôi có thể có là những email bạn gửi cho chúng tôi.'),
        's9': ' Nếu một phiên bản sau của trò chơi có thêm quảng cáo, chúng tôi sẽ cập nhật chính sách này trước khi phát hành phiên bản đó.',
        'privacy_sub': 'Dữ liệu nào được xử lý'},
 'th': {'date': '19 พฤศจิกายน 2569',
        'sum4': 'เกมนี้ไม่มีโฆษณาและไม่ขอสิทธิ์ใด ๆ ทั้งเราและบุคคลที่สามไม่ได้เก็บรวบรวมข้อมูลเกี่ยวกับคุณผ่านเกมนี้',
        's1': ('รวมถึงตัวนับที่ใช้เว้นระยะการแสดงโฆษณา (เช่น เวลาที่แสดงโฆษณาครั้งล่าสุด)', 'รวมถึงตัวนับบางอย่างในเกม (เช่น จำนวนเกมที่เล่นจบ)'),
        's2': ('สิทธิ์เดียวที่เกมขอคือสิทธิ์ในการติดตามตามที่อธิบายไว้ด้านล่าง',
               'และไม่ขอสิทธิ์ในการติดตามด้วย เกมนี้ไม่มีโฆษณา เครื่องมือวิเคราะห์ หรือซอฟต์แวร์ของบุคคลที่สามอื่นใดที่เก็บรวบรวมข้อมูล '
               'และไม่เชื่อมต่ออินเทอร์เน็ต'),
        's8': ('เนื่องจากเราไม่ได้เก็บข้อมูลส่วนบุคคลใดเกี่ยวกับคุณนอกจากอีเมลที่คุณส่งถึงเรา คุณจึงใช้เครื่องมือของ Google '
               'สำหรับคำขอเกี่ยวกับข้อมูลโฆษณาได้ด้วย: {MAC}',
               'เกมไม่เก็บรวบรวมข้อมูลใดเกี่ยวกับคุณ ข้อมูลส่วนบุคคลเพียงอย่างเดียวที่เราอาจมีจึงเป็นอีเมลที่คุณส่งถึงเรา'),
        's9': ' หากเกมเวอร์ชันถัดไปมีการเพิ่มโฆษณา เราจะปรับปรุงนโยบายนี้ก่อนเปิดตัวเวอร์ชันนั้น',
        'privacy_sub': 'ข้อมูลที่มีการประมวลผล'}}

# privacy sections by position: 0 stored data, 1 permissions, 2 ads, 3 tracking,
# 4 consent, 5 children, 6 email, 7 rights, 8 changes, 9 language, 10 contact
AD_SECTIONS = (2, 3, 4)
# support questions by position: 4 why ads, 5 ad and privacy choices, 6 bad ad
AD_FAQ = (4, 5, 6)


def _swap(text, old_new, where):
    old, new = old_new
    assert old in text, "%s: the ad text to replace is gone" % where
    return text.replace(old, new)


def apply(T):
    assert sorted(NOADS) == sorted(T), sorted(set(NOADS) ^ set(T))
    for lang, n in NOADS.items():
        t = T[lang]
        t["date"] = n["date"]
        p = t["privacy"]
        assert len(p["sections"]) == 11 and len(p["summary"]) == 4, lang
        p["summary"] = p["summary"][:3] + [n["sum4"]]
        secs = [list(s) for s in p["sections"]]
        secs[0][1] = _swap(secs[0][1], n["s1"], lang + " s1")
        secs[1][1] = _swap(secs[1][1], n["s2"], lang + " s2")
        secs[7][1] = _swap(secs[7][1], n["s8"], lang + " s8")
        secs[8][1] = secs[8][1].rstrip() + n["s9"] + "\n"
        kept = [s for i, s in enumerate(secs) if i not in AD_SECTIONS]
        for i, s in enumerate(kept, 1):
            s[0] = re.sub(r"^\d+\.", "%d." % i, s[0])
        p["sections"] = [tuple(s) for s in kept]
        faq = t["support"]["faq"]
        assert len(faq) == 7, lang
        t["support"]["faq"] = [q for i, q in enumerate(faq) if i not in AD_FAQ]
        t["index"]["privacy_sub"] = n["privacy_sub"]
