# Arabic, Indonesian, Vietnamese, Thai.
# Translations of the Turkish text; see texts_tr_en.py for the placeholders.

TEXTS = {}

TEXTS["ar"] = dict(
    name="العربية", dir="rtl", hl="ar", date="23 أكتوبر 2026",
    path="الإعدادات › الخصوصية والأمن › التتبع",
    terms="شروط الاستخدام (اتفاقية الترخيص القياسية من Apple)",
    privacy=dict(
        title="سياسة الخصوصية",
        updated="آخر تحديث: {DATE}",
        intro="توضّح هذه السياسة البيانات التي تُعالَج عند لعبك <b>Takanic</b> («Takanic» أو «اللعبة»)، وهي لعبة صيد سمك لجهاز iPhone. يطوّر Emre Hancızade («نحن») لعبة Takanic وينشرها.",
        summary_title="باختصار",
        summary=[
            "لا حسابات ولا تسجيل ولا مشتريات داخل التطبيق.",
            "يُحفَظ تقدّمك وإعداداتك على جهازك فقط، ولا تُرسَل إلينا أبدًا.",
            "لا نجمع أي بيانات شخصية عنك.",
            "تُعرَض الإعلانات عبر Google AdMob، الذي يجمع بيانات عن الجهاز والاستخدام. تطلب Apple إذنك قبل التتبّع، وفي المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا يُعرَض أيضًا نموذج الموافقة من Google.",
        ],
        sections=[
            ("1. المعلومات المحفوظة على جهازك", """
تُحفَظ عملاتك ومستويات تطويراتك وألبوم الأسماك (الأنواع التي اصطدتها وعدد كل منها) وأعمق غوصة لك والتلميحات التي عُرضت وإعدادات اللغة والصوت، إضافةً إلى العدّادات المستخدمة لتنظيم الفواصل بين الإعلانات (مثل مدة اللعب وعدد الرميات ووقت عرض آخر إعلان)، على جهازك فقط داخل مساحة التخزين الخاصة باللعبة. لا تُرسَل هذه المعلومات إلينا ولا إلى أي جهة أخرى، وليست لدينا أي نسخة منها. وعند حذف اللعبة تُحذَف هذه المعلومات أيضًا. وقد تُضمَّن في النسخ الاحتياطية لجهازك على iCloud أو على الكمبيوتر وفقًا لشروط Apple.
"""),
            ("2. الحسابات والمشتريات وأذونات الجهاز", """
لا تحتوي Takanic على حسابات أو تسجيل دخول أو مشتريات داخل التطبيق. ولا تطلب اللعبة الوصول إلى موقعك أو جهات الاتصال أو الصور أو الكاميرا أو الميكروفون. والإذن الوحيد الذي تطلبه هو إذن التتبّع الموضّح أدناه.
"""),
            ("3. الإعلانات (Google AdMob)", """
Takanic مجانية وتعرض إعلانات: إعلانًا بملء الشاشة من حين لآخر عند العودة إلى القارب بعد رمية (ولا تظهر أبدًا أثناء الرمية)، وإعلانات بمكافأة اختيارية يمكنك مشاهدتها في شاشة النتائج إن شئت لمضاعفة عملات تلك الرمية. تُقدَّم الإعلانات عبر خدمة AdMob من Google. وقد يجمع برنامج Google Mobile Ads المضمَّن في اللعبة البيانات التالية لعرض الإعلانات وقياسها ومنع الاحتيال وإساءة الاستخدام:

- معرّفات الجهاز: معرّف الإعلانات (IDFA، فقط إذا سمحت بالتتبّع) ومعرّفات أخرى للجهاز،
- عنوان IP والموقع التقريبي المستنتج منه،
- معلومات الجهاز (الطراز، إصدار نظام التشغيل، اللغة، الشاشة)،
- بيانات الاستخدام والتفاعل مع الإعلانات (الإعلانات المعروضة، النقرات، مرات فتح التطبيق)،
- بيانات التشخيص (سجلات الأعطال والأداء).

تعالج Google هذه البيانات وفقًا لسياسة الخصوصية الخاصة بها: {GP}. ويُشرح هنا كيف تستخدم Google المعلومات الواردة من التطبيقات التي تستخدم خدماتها: {PS}. لا تُنقَل هذه البيانات الأولية إلينا؛ فنحن لا نرى سوى تقارير مجمّعة (مثل عدد الإعلانات المعروضة والإيرادات المحققة).

يقتصر محتوى الإعلانات على ما يناسب الجمهور العام مع إرشاد الوالدين (PG).
"""),
            ("4. إذن التتبّع (App Tracking Transparency)", """
عند فتح اللعبة لأول مرة تظهر شاشة شرح قصيرة أعدّتها Google، ثم يظهر طلب Apple للإذن بالتتبّع. إذا لم تسمح بالتتبّع، فلن يُشارَك معرّف الإعلانات الخاص بك، ولن تُعرَض عليك إعلانات مخصّصة بناءً على نشاطك في تطبيقات ومواقع شركات أخرى؛ وستظل ترى إعلانات، لكنها قد تكون أقل صلة باهتماماتك. يمكنك تغيير اختيارك في أي وقت من {PATH}.
"""),
            ("5. الموافقة للمستخدمين في أوروبا", """
إذا كنت في المنطقة الاقتصادية الأوروبية أو المملكة المتحدة أو سويسرا، يُعرَض قبل تحميل الإعلانات نموذج موافقة من أداة إدارة الموافقة لدى Google ‏(User Messaging Platform). يمكنك في هذا النموذج الموافقة على الإعلانات المخصّصة واستخدامات البيانات المرتبطة بها أو رفضها. ويمكنك تغيير قرارك لاحقًا من زر {PBTN} في قائمة {SETBTN} في اللعبة (زر ⚙ في الشاشة الرئيسية)؛ ولا يظهر هذا الزر إلا في المناطق التي تُشترَط فيها الموافقة.
"""),
            ("6. الأطفال", """
Takanic لعبة موجّهة إلى الجمهور العام، وليست مصمَّمة خصيصًا للأطفال دون 13 عامًا.
"""),
            ("7. إذا راسلتنا بالبريد الإلكتروني", """
عندما تراسلنا طلبًا للدعم، نتلقّى عنوان بريدك الإلكتروني ومحتوى رسالتك. ونستخدمهما فقط للرد عليك، ونحتفظ بهما فقط للمدة اللازمة لذلك، ولا نشاركهما مع أي طرف ثالث.
"""),
            ("8. حقوقك", """
بموجب القانون التركي رقم 6698 لحماية البيانات الشخصية (KVKK) واللائحة العامة لحماية البيانات في الاتحاد الأوروبي (GDPR) والقوانين المماثلة، لك حقوق منها الاطلاع على بياناتك الشخصية، وطلب تصحيحها أو حذفها، والاعتراض على معالجتها. وبما أننا لا نحتفظ بأي بيانات شخصية عنك سوى الرسائل التي ترسلها إلينا، يمكنك أيضًا استخدام أدوات Google للطلبات المتعلقة ببيانات الإعلانات: {MAC}. ويمكنك التواصل معنا بشأن أي سؤال أو طلب عبر العنوان أدناه.
"""),
            ("9. التغييرات", """
قد نحدّث هذه السياسة. وتوجد النسخة الحالية دائمًا في هذه الصفحة، ويشير التاريخ في الأعلى إلى آخر تعديل.
"""),
            ("10. اللغة", """
حُرِّرت هذه السياسة باللغة التركية، والنسخ المتاحة بلغات أخرى هي ترجمات. وفي حال وجود اختلاف بينها، يُعتمَد {TR}النص التركي{/TR}.
"""),
            ("11. التواصل", ""),
        ],
    ),
    support=dict(
        title="الدعم",
        intro="هل تواجه مشكلة أو لديك فكرة؟ راسلنا على:",
        note="نردّ عادةً خلال بضعة أيام عمل. إذا أخبرتنا بطراز جهاز iPhone وإصدار iOS والشاشة أو العمق الذي تحدث فيه المشكلة، يمكننا مساعدتك بشكل أسرع.",
        faq_title="الأسئلة الشائعة",
        faq=[
            ("أين يُحفَظ تقدّمي؟",
             "تُحفَظ عملاتك وتطويراتك وألبوم الأسماك على هذا الـ iPhone فقط. لا يوجد حساب ولا حفظ سحابي. إذا حذفت اللعبة فسيُحذف تقدّمك أيضًا، ولا يمكننا استعادته. وعند الانتقال إلى iPhone جديد، فإن إعداده من نسخة iCloud الاحتياطية أو بالنقل من هاتفك القديم ينقل تقدّمك عادةً."),
            ("كيف ألعب؟",
             "اضغط على الشاشة لرمي الصنارة. أثناء النزول حرّك إصبعك يمينًا ويسارًا لتتفادى الأسماك: أول سمكة تلمسها تعلق بالخطاف، فيبدأ الخطاف بالصعود. وأثناء الصعود يحدث العكس: تصطاد كل سمكة تلمسها، بقدر ما يتّسع له خطافك. وعند السطح تطير صيدتك في الهواء؛ اضغط على الأسماك لتكسب ضعف العملات. احذر قناديل البحر: فهي تلسع وتهرب أسماكك."),
            ("ما فائدة التطويرات؟",
             "{UPLINE}: ينزل خطافك أعمق (حتى 1100 م). {UPHOOK}: تُخرج أسماكًا أكثر في الرمية الواحدة. {UPLAMP}: يضيء الماء المظلم حول الخطاف على عمق يزيد على 150 م. {UPSHIELD}: أثناء النزول يمكن أن يصطدم الخطاف ببضع سمكات دون أن يتوقف. عندما تكفي عملاتك، اضغط على البطاقة أسفل الشاشة الرئيسية لشراء المستوى التالي، ويظهر أيضًا شرح قصير."),
            ("كيف أغيّر اللغة؟",
             "تبدأ Takanic بلغة جهاز iPhone لديك (16 لغة). لتغييرها، اضغط على ⚙ في الشاشة الرئيسية، ثم على {LANGBTN}، واختر لغة من القائمة."),
            ("كيف أُوقف الصوت؟",
             "اضغط على ⚙ في الشاشة الرئيسية، ثم على {SON}؛ فيتحوّل الزر إلى {SOFF}."),
            ("لماذا أرى إعلانات؟",
             "Takanic مجانية وتُموَّل بالإعلانات. لا تظهر الإعلانات أبدًا أثناء الرمية، ولا تظهر إطلاقًا في رمياتك الأولى؛ وبعد ذلك قد يظهر إعلان بملء الشاشة مرة واحدة على الأكثر كل بضع رميات، عند العودة من شاشة النتائج إلى القارب. أما الإعلانات بمكافأة فاختيارية: في شاشة النتائج اضغط على {DOUBLE} وشاهد إعلانًا قصيرًا لمضاعفة عملات تلك الرمية. لا توجد مشتريات في اللعبة."),
            ("كيف أغيّر خياراتي المتعلقة بالإعلانات والخصوصية؟",
             "إذن التتبّع: {PATH}. وفي المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا يوجد أيضًا زر {PBTN} في قائمة {SETBTN} في اللعبة. التفاصيل في {PRIV}سياسة الخصوصية{/PRIV}."),
            ("رأيت إعلانًا غير لائق.",
             "يُرجى مراسلتنا بالبريد الإلكتروني بما عرضه الإعلان ومتى رأيته، مع لقطة شاشة إن أمكن."),
        ],
    ),
    index=dict(
        genre="لعبة صيد سمك",
        tagline="انزل إلى الأعماق واصطدها كلها!",
        desc="Takanic لعبة صيد سمك لجهاز iPhone. ارمِ صنارتك، وتفادَ الأسماك أثناء النزول، واجمعها كلها أثناء الصعود! أنفق عملاتك على خيط أطول وخطاف أكبر ومصباح ودرع، وانزل حتى عمق 1100 متر، وأكمل ألبومًا من 100 نوع. بـ16 لغة.",
        privacy_sub="البيانات التي تُعالَج وخيارات الإعلانات",
        support_sub="الأسئلة الشائعة والتواصل",
    ),
)

TEXTS["id"] = dict(
    name="Bahasa Indonesia", dir="ltr", hl="id", date="23 Oktober 2026",
    path="Pengaturan › Privasi &amp; Keamanan › Pelacakan",
    terms="Ketentuan penggunaan (perjanjian lisensi standar Apple)",
    privacy=dict(
        title="Kebijakan Privasi",
        updated="Terakhir diperbarui: {DATE}",
        intro="Kebijakan ini menjelaskan data apa saja yang diproses saat Anda memainkan <b>Takanic</b> (“Takanic” atau “game ini”), game memancing untuk iPhone. Takanic dikembangkan dan diterbitkan oleh Emre Hancızade (“kami”).",
        summary_title="Singkatnya",
        summary=[
            "Tidak ada akun, pendaftaran, maupun pembelian dalam aplikasi.",
            "Progres dan pengaturan Anda hanya disimpan di perangkat Anda dan tidak pernah dikirim kepada kami.",
            "Kami tidak mengumpulkan data pribadi tentang Anda.",
            "Iklan ditayangkan oleh Google AdMob, yang mengumpulkan data perangkat dan penggunaan. Apple meminta izin Anda untuk pelacakan, dan di Wilayah Ekonomi Eropa, Inggris, dan Swiss formulir persetujuan Google juga ditampilkan.",
        ],
        sections=[
            ("1. Informasi yang disimpan di perangkat Anda", """
Koin, level peningkatan, album ikan (spesies apa saja yang sudah Anda tangkap dan berapa banyak), rekor terdalam, tips yang sudah ditampilkan, pengaturan bahasa dan suara, serta penghitung yang digunakan untuk mengatur jarak antariklan (misalnya waktu bermain, jumlah lemparan, dan kapan iklan terakhir ditampilkan) hanya disimpan di perangkat Anda, di penyimpanan milik game ini. Informasi tersebut tidak dikirim kepada kami atau kepada siapa pun, dan kami tidak memiliki salinannya. Menghapus game juga akan menghapus informasi ini. Informasi tersebut dapat ikut tersimpan dalam cadangan iCloud atau cadangan komputer perangkat Anda, sesuai ketentuan Apple.
"""),
            ("2. Akun, pembelian, dan izin perangkat", """
Takanic tidak memiliki akun, login, maupun pembelian dalam aplikasi. Game ini tidak meminta akses ke lokasi, kontak, foto, kamera, atau mikrofon Anda. Satu-satunya izin yang diminta adalah izin pelacakan yang dijelaskan di bawah.
"""),
            ("3. Iklan (Google AdMob)", """
Takanic gratis dan menampilkan iklan: sesekali iklan layar penuh saat Anda kembali ke kapal setelah satu lemparan (tidak pernah saat lemparan berlangsung), serta iklan berhadiah opsional yang dapat Anda pilih untuk ditonton di layar hasil agar koin dari lemparan itu menjadi dua kali lipat. Iklan disediakan oleh layanan AdMob dari Google. Perangkat lunak Google Mobile Ads yang disertakan dalam game ini dapat mengumpulkan data berikut untuk menampilkan dan mengukur iklan serta mencegah penipuan dan penyalahgunaan:

- pengenal perangkat: pengenal iklan (IDFA, hanya jika Anda mengizinkan pelacakan) dan pengenal perangkat lainnya,
- alamat IP dan perkiraan lokasi yang diperoleh darinya,
- informasi perangkat (model, versi sistem operasi, bahasa, layar),
- data penggunaan dan interaksi iklan (iklan yang ditampilkan, ketukan, pembukaan aplikasi),
- data diagnostik (log kerusakan dan kinerja).

Google memproses data ini berdasarkan kebijakan privasinya sendiri: {GP}. Cara Google menggunakan informasi dari aplikasi yang memakai layanannya dijelaskan di sini: {PS}. Data mentah ini tidak diteruskan kepada kami; kami hanya melihat laporan gabungan (seperti jumlah iklan yang ditampilkan dan pendapatan yang diperoleh).

Konten iklan dibatasi pada materi yang sesuai untuk khalayak umum dengan bimbingan orang tua (PG).
"""),
            ("4. Izin pelacakan (App Tracking Transparency)", """
Saat Anda pertama kali membuka game ini, layar penjelasan singkat yang disiapkan Google akan ditampilkan, diikuti permintaan izin pelacakan dari Apple. Jika Anda tidak mengizinkan pelacakan, pengenal iklan Anda tidak dibagikan dan Anda tidak akan melihat iklan yang dipersonalisasi berdasarkan aktivitas Anda di aplikasi dan situs web perusahaan lain; Anda tetap akan melihat iklan, tetapi mungkin kurang relevan bagi Anda. Anda dapat mengubah pilihan Anda kapan saja di {PATH}.
"""),
            ("5. Persetujuan untuk pengguna di Eropa", """
Jika Anda berada di Wilayah Ekonomi Eropa, Inggris, atau Swiss, formulir persetujuan dari alat pengelola persetujuan Google (User Messaging Platform) akan ditampilkan sebelum iklan dimuat. Di formulir ini Anda dapat menyetujui atau menolak iklan yang dipersonalisasi dan penggunaan data terkait. Anda dapat mengubah keputusan Anda nanti melalui tombol {PBTN} di menu {SETBTN} game (tombol ⚙ di layar utama); tombol ini hanya muncul di wilayah yang memerlukan persetujuan.
"""),
            ("6. Anak-anak", """
Takanic adalah game untuk khalayak umum dan tidak dirancang khusus untuk anak-anak di bawah 13 tahun.
"""),
            ("7. Jika Anda mengirim email kepada kami", """
Saat Anda menulis kepada kami untuk meminta bantuan, kami menerima alamat email Anda dan isi pesan Anda. Kami menggunakannya hanya untuk membalas Anda, menyimpannya hanya selama diperlukan untuk tujuan itu, dan tidak membagikannya kepada pihak ketiga.
"""),
            ("8. Hak Anda", """
Berdasarkan Undang-Undang Turki No. 6698 tentang Perlindungan Data Pribadi (KVKK), Peraturan Perlindungan Data Umum Uni Eropa (GDPR), dan undang-undang serupa, Anda memiliki hak antara lain untuk mengakses data pribadi Anda, meminta perbaikan atau penghapusannya, dan menolak pemrosesannya. Karena kami tidak menyimpan data pribadi tentang Anda selain email yang Anda kirimkan, untuk permintaan terkait data iklan Anda juga dapat menggunakan alat Google: {MAC}. Anda dapat menghubungi kami untuk pertanyaan atau permintaan apa pun di alamat di bawah ini.
"""),
            ("9. Perubahan", """
Kami dapat memperbarui kebijakan ini. Versi terbaru selalu tersedia di halaman ini; tanggal di bagian atas menunjukkan perubahan terakhir.
"""),
            ("10. Bahasa", """
Kebijakan ini disusun dalam bahasa Turki; versi dalam bahasa lain merupakan terjemahan. Jika terdapat perbedaan, yang berlaku adalah {TR}teks bahasa Turki{/TR}.
"""),
            ("11. Kontak", ""),
        ],
    ),
    support=dict(
        title="Dukungan",
        intro="Mengalami masalah atau punya ide? Kirim email kepada kami:",
        note="Kami biasanya membalas dalam beberapa hari kerja. Beri tahu kami model iPhone, versi iOS, dan layar atau kedalaman tempat masalah terjadi agar kami dapat membantu lebih cepat.",
        faq_title="Pertanyaan umum",
        faq=[
            ("Di mana progres saya disimpan?",
             "Koin, peningkatan, dan album ikan Anda hanya disimpan di iPhone ini. Tidak ada akun maupun penyimpanan cloud. Jika Anda menghapus game, progres Anda juga terhapus dan kami tidak dapat memulihkannya. Saat pindah ke iPhone baru, menyiapkannya dari cadangan iCloud atau dengan mentransfer data dari ponsel lama biasanya ikut membawa progres Anda."),
            ("Bagaimana cara bermain?",
             "Ketuk layar untuk melempar kail. Saat turun, geser jari ke kiri dan kanan untuk menghindari ikan: ikan pertama yang tersentuh akan memakan umpan dan kail mulai naik. Saat naik justru sebaliknya: setiap ikan yang tersentuh akan tertangkap, sebanyak yang mampu dibawa kail Anda. Di permukaan, tangkapan Anda melayang ke udara; ketuk ikannya untuk mendapat koin dua kali lipat. Hati-hati dengan ubur-ubur: mereka menyengat dan ikan Anda kabur."),
            ("Apa gunanya peningkatan?",
             "{UPLINE}: kail Anda turun lebih dalam (hingga 1.100 m). {UPHOOK}: Anda membawa naik lebih banyak ikan dalam satu lemparan. {UPLAMP}: menerangi air gelap di sekitar kail di kedalaman lebih dari 150 m. {UPSHIELD}: saat turun, kail bisa menabrak beberapa ikan tanpa berhenti. Jika koin Anda cukup, ketuk kartu di bagian bawah layar utama untuk membeli level berikutnya; penjelasan singkat juga akan muncul."),
            ("Bagaimana cara mengganti bahasa?",
             "Takanic dimulai dalam bahasa iPhone Anda (16 bahasa). Untuk menggantinya, ketuk ⚙ di layar utama, lalu {LANGBTN}, dan pilih dari daftar."),
            ("Bagaimana cara mematikan suara?",
             "Ketuk ⚙ di layar utama, lalu {SON}; tombol akan berubah menjadi {SOFF}."),
            ("Mengapa saya melihat iklan?",
             "Takanic gratis dan didukung oleh iklan. Tidak pernah ada iklan saat lemparan berlangsung, dan sama sekali tidak ada di beberapa lemparan pertama Anda; setelah itu, iklan layar penuh paling banyak muncul sekali setiap beberapa lemparan, saat Anda kembali ke kapal dari layar hasil. Iklan berhadiah bersifat opsional: di layar hasil, ketuk {DOUBLE} dan tonton iklan singkat agar koin dari lemparan itu menjadi dua kali lipat. Tidak ada pembelian dalam game."),
            ("Bagaimana cara mengubah pilihan iklan dan privasi saya?",
             "Izin pelacakan: {PATH}. Di Wilayah Ekonomi Eropa, Inggris, dan Swiss, juga melalui tombol {PBTN} di menu {SETBTN} game. Detailnya ada di {PRIV}Kebijakan Privasi{/PRIV}."),
            ("Saya melihat iklan yang tidak pantas.",
             "Silakan kirim email kepada kami tentang isi iklan dan kapan Anda melihatnya, sertakan tangkapan layar jika bisa."),
        ],
    ),
    index=dict(
        genre="Game memancing",
        tagline="Turun ke dalam, tangkap semuanya!",
        desc="Takanic adalah game memancing untuk iPhone. Lempar kailmu, hindari ikan saat turun, dan tangkap semuanya saat naik! Pakai koinmu untuk meningkatkan senar, kail, lampu, dan perisai, turun hingga 1.100 meter, dan lengkapi album berisi 100 spesies. Dalam 16 bahasa.",
        privacy_sub="Data apa yang diproses, pilihan iklan",
        support_sub="Pertanyaan umum dan kontak",
    ),
)

TEXTS["vi"] = dict(
    name="Tiếng Việt", dir="ltr", hl="vi", date="ngày 23 tháng 10 năm 2026",
    path="Cài đặt › Quyền riêng tư &amp; Bảo mật › Theo dõi",
    terms="Điều khoản sử dụng (thỏa thuận cấp phép tiêu chuẩn của Apple)",
    privacy=dict(
        title="Chính sách quyền riêng tư",
        updated="Cập nhật lần cuối: {DATE}",
        intro="Chính sách này giải thích những dữ liệu nào được xử lý khi bạn chơi <b>Takanic</b> (“Takanic” hoặc “trò chơi”), một trò chơi câu cá trên iPhone. Takanic do Emre Hancızade (“chúng tôi”) phát triển và phát hành.",
        summary_title="Tóm tắt",
        summary=[
            "Không có tài khoản, không cần đăng ký và không có mua hàng trong ứng dụng.",
            "Tiến trình và cài đặt của bạn chỉ được lưu trên thiết bị của bạn và không bao giờ được gửi cho chúng tôi.",
            "Chúng tôi không thu thập dữ liệu cá nhân về bạn.",
            "Quảng cáo do Google AdMob cung cấp; AdMob thu thập dữ liệu thiết bị và dữ liệu sử dụng. Apple sẽ xin phép bạn trước khi theo dõi, và tại Khu vực Kinh tế Châu Âu, Vương quốc Anh và Thụy Sĩ, biểu mẫu đồng ý của Google cũng được hiển thị.",
        ],
        sections=[
            ("1. Thông tin được lưu trên thiết bị của bạn", """
Số xu, cấp nâng cấp, sổ tay cá (bạn đã câu được những loài nào và bao nhiêu con), độ sâu kỷ lục, các mẹo đã hiển thị, cài đặt ngôn ngữ và âm thanh, cùng các bộ đếm dùng để giãn cách quảng cáo (ví dụ: thời gian chơi, số lần thả câu và thời điểm quảng cáo gần nhất được hiển thị) chỉ được lưu trên thiết bị của bạn, trong bộ nhớ riêng của trò chơi. Chúng không được gửi cho chúng tôi hay bất kỳ ai khác, và chúng tôi không giữ bản sao nào. Khi bạn xóa trò chơi, các thông tin này cũng bị xóa. Chúng có thể nằm trong bản sao lưu iCloud hoặc bản sao lưu trên máy tính của thiết bị, theo các điều khoản của Apple.
"""),
            ("2. Tài khoản, mua hàng và quyền truy cập thiết bị", """
Takanic không có tài khoản, đăng nhập hay mua hàng trong ứng dụng. Trò chơi không yêu cầu quyền truy cập vị trí, danh bạ, ảnh, camera hay micrô của bạn. Quyền duy nhất trò chơi yêu cầu là quyền theo dõi được mô tả bên dưới.
"""),
            ("3. Quảng cáo (Google AdMob)", """
Takanic miễn phí và có hiển thị quảng cáo: thỉnh thoảng có quảng cáo toàn màn hình khi bạn quay về thuyền sau một lần thả câu (không bao giờ trong lúc đang câu), cùng quảng cáo có thưởng không bắt buộc mà bạn có thể chọn xem ở màn hình kết quả để nhân đôi số xu của lần câu đó. Quảng cáo được cung cấp bởi dịch vụ AdMob của Google. Phần mềm Google Mobile Ads tích hợp trong trò chơi có thể thu thập các dữ liệu sau để hiển thị, đo lường quảng cáo và ngăn chặn gian lận, lạm dụng:

- mã định danh thiết bị: mã định danh quảng cáo (IDFA, chỉ khi bạn cho phép theo dõi) và các mã định danh thiết bị khác,
- địa chỉ IP và vị trí gần đúng suy ra từ địa chỉ đó,
- thông tin thiết bị (kiểu máy, phiên bản hệ điều hành, ngôn ngữ, màn hình),
- dữ liệu sử dụng và tương tác với quảng cáo (quảng cáo đã hiển thị, lượt chạm, lượt mở ứng dụng),
- dữ liệu chẩn đoán (nhật ký sự cố và hiệu năng).

Google xử lý các dữ liệu này theo chính sách quyền riêng tư của riêng Google: {GP}. Cách Google sử dụng thông tin từ các ứng dụng dùng dịch vụ của Google được giải thích tại đây: {PS}. Dữ liệu thô này không được chuyển cho chúng tôi; chúng tôi chỉ xem được các báo cáo tổng hợp (chẳng hạn số quảng cáo đã hiển thị và doanh thu thu được).

Nội dung quảng cáo được giới hạn ở những nội dung phù hợp với khán giả phổ thông có sự hướng dẫn của cha mẹ (PG).
"""),
            ("4. Quyền theo dõi (App Tracking Transparency)", """
Khi bạn mở trò chơi lần đầu, một màn hình giải thích ngắn do Google chuẩn bị sẽ xuất hiện, tiếp theo là yêu cầu cấp quyền theo dõi của Apple. Nếu bạn không cho phép theo dõi, mã định danh quảng cáo của bạn sẽ không được chia sẻ và bạn sẽ không thấy quảng cáo được cá nhân hóa dựa trên hoạt động của bạn trong ứng dụng và trang web của các công ty khác; bạn vẫn sẽ thấy quảng cáo, nhưng chúng có thể ít phù hợp với bạn hơn. Bạn có thể thay đổi lựa chọn bất cứ lúc nào trong {PATH}.
"""),
            ("5. Sự đồng ý của người dùng tại Châu Âu", """
Nếu bạn ở Khu vực Kinh tế Châu Âu, Vương quốc Anh hoặc Thụy Sĩ, trước khi tải quảng cáo, một biểu mẫu đồng ý từ công cụ quản lý sự đồng ý của Google (User Messaging Platform) sẽ được hiển thị. Trong biểu mẫu này, bạn có thể đồng ý hoặc từ chối quảng cáo được cá nhân hóa và các cách sử dụng dữ liệu liên quan. Bạn có thể thay đổi quyết định sau này bằng nút {PBTN} trong menu {SETBTN} của trò chơi (nút ⚙ ở màn hình chính); nút này chỉ xuất hiện ở những khu vực yêu cầu sự đồng ý.
"""),
            ("6. Trẻ em", """
Takanic là trò chơi dành cho khán giả phổ thông và không được thiết kế riêng cho trẻ em dưới 13 tuổi.
"""),
            ("7. Nếu bạn gửi email cho chúng tôi", """
Khi bạn viết thư cho chúng tôi để được hỗ trợ, chúng tôi nhận được địa chỉ email và nội dung thư của bạn. Chúng tôi chỉ dùng chúng để trả lời bạn, chỉ lưu giữ trong thời gian cần thiết cho mục đích đó và không chia sẻ với bên thứ ba.
"""),
            ("8. Quyền của bạn", """
Theo Luật Bảo vệ Dữ liệu Cá nhân số 6698 của Thổ Nhĩ Kỳ (KVKK), Quy định chung về bảo vệ dữ liệu của EU (GDPR) và các luật tương tự, bạn có các quyền như truy cập dữ liệu cá nhân của mình, yêu cầu sửa hoặc xóa dữ liệu đó và phản đối việc xử lý dữ liệu. Vì chúng tôi không lưu giữ dữ liệu cá nhân nào về bạn ngoài những email bạn gửi cho chúng tôi, bạn cũng có thể dùng các công cụ của Google cho những yêu cầu liên quan đến dữ liệu quảng cáo: {MAC}. Bạn có thể liên hệ với chúng tôi về mọi câu hỏi hoặc yêu cầu theo địa chỉ bên dưới.
"""),
            ("9. Thay đổi", """
Chúng tôi có thể cập nhật chính sách này. Phiên bản hiện hành luôn có trên trang này; ngày ở đầu trang cho biết lần thay đổi gần nhất.
"""),
            ("10. Ngôn ngữ", """
Chính sách này được soạn bằng tiếng Thổ Nhĩ Kỳ; các phiên bản bằng ngôn ngữ khác là bản dịch. Nếu có khác biệt, {TR}văn bản tiếng Thổ Nhĩ Kỳ{/TR} được ưu tiên áp dụng.
"""),
            ("11. Liên hệ", ""),
        ],
    ),
    support=dict(
        title="Hỗ trợ",
        intro="Bạn gặp sự cố hay có ý tưởng? Hãy viết cho chúng tôi:",
        note="Chúng tôi thường trả lời trong vài ngày làm việc. Cho chúng tôi biết kiểu iPhone, phiên bản iOS và màn hình hoặc độ sâu xảy ra sự cố sẽ giúp chúng tôi hỗ trợ bạn nhanh hơn.",
        faq_title="Câu hỏi thường gặp",
        faq=[
            ("Tiến trình của tôi được lưu ở đâu?",
             "Xu, các nâng cấp và sổ tay cá của bạn chỉ được lưu trên chiếc iPhone này. Không có tài khoản và không có lưu trữ đám mây. Nếu bạn xóa trò chơi, tiến trình cũng bị xóa và chúng tôi không thể khôi phục. Khi chuyển sang iPhone mới, thiết lập máy từ bản sao lưu iCloud hoặc chuyển dữ liệu từ điện thoại cũ thường sẽ giữ lại tiến trình của bạn."),
            ("Chơi như thế nào?",
             "Chạm vào màn hình để quăng cần. Khi lưỡi câu chìm xuống, hãy vuốt ngón tay sang trái và phải để né cá: con cá đầu tiên bạn chạm vào sẽ cắn câu và lưỡi câu bắt đầu kéo lên. Khi kéo lên thì ngược lại: bạn bắt được mọi con cá chạm vào, nhiều nhất bằng sức chứa của lưỡi câu. Lên đến mặt nước, mẻ cá bay lên không trung; chạm vào cá để nhận gấp đôi xu. Coi chừng sứa: chúng chích và cá của bạn sẽ thoát mất."),
            ("Các nâng cấp có tác dụng gì?",
             "{UPLINE}: lưỡi câu xuống sâu hơn (tối đa 1.100 m). {UPHOOK}: mỗi lần câu kéo lên được nhiều cá hơn. {UPLAMP}: chiếu sáng vùng nước tối quanh lưỡi câu ở độ sâu hơn 150 m. {UPSHIELD}: khi chìm xuống, lưỡi câu có thể va vào vài con cá mà không dừng lại. Khi đủ xu, chạm vào thẻ ở cuối màn hình chính để mua cấp tiếp theo; một lời giải thích ngắn cũng sẽ hiện ra."),
            ("Làm sao để đổi ngôn ngữ?",
             "Takanic khởi động bằng ngôn ngữ của iPhone (16 ngôn ngữ). Để đổi, hãy chạm vào ⚙ ở màn hình chính, rồi chạm {LANGBTN} và chọn trong danh sách."),
            ("Làm sao để tắt âm thanh?",
             "Chạm vào ⚙ ở màn hình chính, rồi chạm {SON}; nút sẽ chuyển thành {SOFF}."),
            ("Vì sao tôi thấy quảng cáo?",
             "Takanic miễn phí và được duy trì nhờ quảng cáo. Không bao giờ có quảng cáo trong lúc đang câu, và hoàn toàn không có ở vài lần câu đầu tiên; sau đó, quảng cáo toàn màn hình chỉ xuất hiện tối đa một lần sau vài lần câu, khi bạn từ màn hình kết quả quay về thuyền. Quảng cáo có thưởng là tùy chọn: ở màn hình kết quả, chạm {DOUBLE} và xem một quảng cáo ngắn để nhân đôi số xu của lần câu đó. Trò chơi không có mua hàng."),
            ("Làm sao để thay đổi lựa chọn quảng cáo và quyền riêng tư?",
             "Quyền theo dõi: {PATH}. Tại Khu vực Kinh tế Châu Âu, Vương quốc Anh và Thụy Sĩ, còn có nút {PBTN} trong menu {SETBTN} của trò chơi. Chi tiết có trong {PRIV}Chính sách quyền riêng tư{/PRIV}."),
            ("Tôi thấy một quảng cáo không phù hợp.",
             "Vui lòng email cho chúng tôi biết quảng cáo hiển thị gì và bạn thấy nó khi nào, kèm ảnh chụp màn hình nếu có thể."),
        ],
    ),
    index=dict(
        genre="Trò chơi câu cá",
        tagline="Xuống thật sâu, câu hết về!",
        desc="Takanic là trò chơi câu cá trên iPhone. Quăng cần, né cá khi lưỡi câu chìm xuống và gom hết chúng khi kéo lên! Dùng xu để nâng cấp dây câu, lưỡi câu, đèn và khiên, xuống sâu tới 1.100 mét và hoàn thành sổ tay 100 loài cá. Hỗ trợ 16 ngôn ngữ.",
        privacy_sub="Dữ liệu nào được xử lý, lựa chọn quảng cáo",
        support_sub="Câu hỏi thường gặp và liên hệ",
    ),
)

TEXTS["th"] = dict(
    name="ไทย", dir="ltr", hl="th", date="23 ตุลาคม 2569",
    path="การตั้งค่า › ความเป็นส่วนตัวและความปลอดภัย › การติดตาม",
    terms="ข้อกำหนดการใช้งาน (สัญญาอนุญาตใช้งานมาตรฐานของ Apple)",
    privacy=dict(
        title="นโยบายความเป็นส่วนตัว",
        updated="อัปเดตล่าสุด: {DATE}",
        intro="นโยบายนี้อธิบายว่ามีการประมวลผลข้อมูลใดบ้างเมื่อคุณเล่น <b>Takanic</b> (“Takanic” หรือ “เกม”) ซึ่งเป็นเกมตกปลาบน iPhone โดย Takanic พัฒนาและเผยแพร่โดย Emre Hancızade (“เรา”)",
        summary_title="สรุปสั้น ๆ",
        summary=[
            "ไม่มีบัญชี ไม่ต้องลงทะเบียน และไม่มีการซื้อภายในแอป",
            "ความคืบหน้าและการตั้งค่าของคุณจะถูกเก็บไว้ในอุปกรณ์ของคุณเท่านั้น และจะไม่ถูกส่งมาให้เรา",
            "เราไม่เก็บรวบรวมข้อมูลส่วนบุคคลเกี่ยวกับคุณ",
            "โฆษณาแสดงโดย Google AdMob ซึ่งเก็บรวบรวมข้อมูลอุปกรณ์และข้อมูลการใช้งาน Apple จะขออนุญาตคุณก่อนการติดตาม และในเขตเศรษฐกิจยุโรป สหราชอาณาจักร และสวิตเซอร์แลนด์ จะแสดงแบบฟอร์มขอความยินยอมของ Google ด้วย",
        ],
        sections=[
            ("1. ข้อมูลที่เก็บไว้ในอุปกรณ์ของคุณ", """
เหรียญ ระดับการอัปเกรด สมุดภาพปลา (ปลาชนิดใดที่คุณจับได้และจับได้กี่ตัว) สถิติความลึกสูงสุด คำแนะนำที่แสดงไปแล้ว การตั้งค่าภาษาและเสียง รวมถึงตัวนับที่ใช้เว้นระยะการแสดงโฆษณา (เช่น เวลาเล่น จำนวนครั้งที่หย่อนเบ็ด และเวลาที่แสดงโฆษณาครั้งล่าสุด) จะถูกเก็บไว้ในอุปกรณ์ของคุณเท่านั้น ภายในพื้นที่จัดเก็บของเกม ข้อมูลเหล่านี้จะไม่ถูกส่งมาให้เราหรือผู้อื่น และเราไม่มีสำเนาของข้อมูลดังกล่าว เมื่อคุณลบเกม ข้อมูลเหล่านี้จะถูกลบไปด้วย ทั้งนี้ข้อมูลอาจรวมอยู่ในข้อมูลสำรองของอุปกรณ์บน iCloud หรือบนคอมพิวเตอร์ ตามข้อกำหนดของ Apple
"""),
            ("2. บัญชี การซื้อ และสิทธิ์การเข้าถึงอุปกรณ์", """
Takanic ไม่มีบัญชี การเข้าสู่ระบบ หรือการซื้อภายในแอป เกมไม่ขอเข้าถึงตำแหน่ง รายชื่อติดต่อ รูปภาพ กล้อง หรือไมโครโฟนของคุณ สิทธิ์เดียวที่เกมขอคือสิทธิ์ในการติดตามตามที่อธิบายไว้ด้านล่าง
"""),
            ("3. โฆษณา (Google AdMob)", """
Takanic เล่นได้ฟรีและแสดงโฆษณา ได้แก่ โฆษณาเต็มหน้าจอเป็นครั้งคราวเมื่อคุณกลับขึ้นเรือหลังหย่อนเบ็ดแต่ละรอบ (ไม่แสดงระหว่างหย่อนเบ็ดเลย) และโฆษณาแบบมีรางวัลซึ่งคุณเลือกดูได้ตามต้องการที่หน้าจอสรุปผล เพื่อรับเหรียญของรอบนั้นเป็นสองเท่า โฆษณาให้บริการโดย AdMob ของ Google ซอฟต์แวร์ Google Mobile Ads ที่รวมอยู่ในเกมอาจเก็บรวบรวมข้อมูลต่อไปนี้เพื่อแสดงและวัดผลโฆษณา รวมถึงป้องกันการฉ้อโกงและการใช้งานในทางที่ผิด:

- ตัวระบุอุปกรณ์: ตัวระบุสำหรับโฆษณา (IDFA เฉพาะเมื่อคุณอนุญาตให้ติดตาม) และตัวระบุอุปกรณ์อื่น ๆ
- ที่อยู่ IP และตำแหน่งโดยประมาณที่ได้จากที่อยู่ดังกล่าว
- ข้อมูลอุปกรณ์ (รุ่น เวอร์ชันระบบปฏิบัติการ ภาษา หน้าจอ)
- ข้อมูลการใช้งานและการโต้ตอบกับโฆษณา (โฆษณาที่แสดง การแตะ การเปิดแอป)
- ข้อมูลการวินิจฉัย (บันทึกการขัดข้องและประสิทธิภาพ)

Google ประมวลผลข้อมูลเหล่านี้ตามนโยบายความเป็นส่วนตัวของ Google เอง: {GP} วิธีที่ Google ใช้ข้อมูลจากแอปที่ใช้บริการของ Google อธิบายไว้ที่นี่: {PS} ข้อมูลดิบเหล่านี้จะไม่ถูกส่งต่อมาให้เรา เราเห็นเพียงรายงานแบบสรุปรวม (เช่น จำนวนโฆษณาที่แสดงและรายได้ที่ได้รับ)

เนื้อหาโฆษณาถูกจำกัดไว้เฉพาะเนื้อหาที่เหมาะสำหรับผู้ชมทั่วไปภายใต้คำแนะนำของผู้ปกครอง (PG)
"""),
            ("4. การอนุญาตให้ติดตาม (App Tracking Transparency)", """
เมื่อคุณเปิดเกมเป็นครั้งแรก จะมีหน้าจอคำอธิบายสั้น ๆ ที่ Google จัดเตรียมไว้ ตามด้วยคำขออนุญาตให้ติดตามของ Apple หากคุณไม่อนุญาตให้ติดตาม ตัวระบุสำหรับโฆษณาของคุณจะไม่ถูกแชร์ และคุณจะไม่เห็นโฆษณาที่ปรับให้เหมาะกับคุณตามกิจกรรมในแอปและเว็บไซต์ของบริษัทอื่น คุณจะยังคงเห็นโฆษณา แต่อาจตรงกับความสนใจของคุณน้อยลง คุณเปลี่ยนตัวเลือกได้ทุกเมื่อที่ {PATH}
"""),
            ("5. ความยินยอมสำหรับผู้ใช้ในยุโรป", """
หากคุณอยู่ในเขตเศรษฐกิจยุโรป สหราชอาณาจักร หรือสวิตเซอร์แลนด์ ก่อนโหลดโฆษณาจะมีแบบฟอร์มขอความยินยอมจากเครื่องมือจัดการความยินยอมของ Google (User Messaging Platform) แสดงขึ้น ในแบบฟอร์มนี้คุณสามารถให้ความยินยอมหรือปฏิเสธโฆษณาที่ปรับให้เหมาะกับคุณและการใช้ข้อมูลที่เกี่ยวข้อง คุณเปลี่ยนการตัดสินใจภายหลังได้ด้วยปุ่ม {PBTN} ในเมนู {SETBTN} ของเกม (ปุ่ม ⚙ บนหน้าจอหลัก) โดยปุ่มนี้จะปรากฏเฉพาะในภูมิภาคที่ต้องขอความยินยอม
"""),
            ("6. เด็ก", """
Takanic เป็นเกมสำหรับผู้ใช้ทั่วไป และไม่ได้ออกแบบมาสำหรับเด็กอายุต่ำกว่า 13 ปีโดยเฉพาะ
"""),
            ("7. หากคุณส่งอีเมลถึงเรา", """
เมื่อคุณเขียนถึงเราเพื่อขอความช่วยเหลือ เราจะได้รับที่อยู่อีเมลและเนื้อหาข้อความของคุณ เราใช้ข้อมูลเหล่านี้เพื่อตอบกลับคุณเท่านั้น เก็บไว้เท่าที่จำเป็นสำหรับวัตถุประสงค์นั้น และไม่เปิดเผยแก่บุคคลภายนอก
"""),
            ("8. สิทธิของคุณ", """
ตามกฎหมายคุ้มครองข้อมูลส่วนบุคคลของตุรกี ฉบับที่ 6698 (KVKK) กฎระเบียบทั่วไปว่าด้วยการคุ้มครองข้อมูลของสหภาพยุโรป (GDPR) และกฎหมายที่คล้ายคลึงกัน คุณมีสิทธิต่าง ๆ เช่น สิทธิในการเข้าถึงข้อมูลส่วนบุคคลของคุณ ขอให้แก้ไขหรือลบข้อมูล และคัดค้านการประมวลผลข้อมูล เนื่องจากเราไม่ได้เก็บข้อมูลส่วนบุคคลใดเกี่ยวกับคุณนอกจากอีเมลที่คุณส่งถึงเรา คุณจึงใช้เครื่องมือของ Google สำหรับคำขอเกี่ยวกับข้อมูลโฆษณาได้ด้วย: {MAC} คุณติดต่อเราได้ทุกคำถามและคำขอที่ที่อยู่ด้านล่าง
"""),
            ("9. การเปลี่ยนแปลง", """
เราอาจปรับปรุงนโยบายนี้ ฉบับปัจจุบันจะอยู่ในหน้านี้เสมอ และวันที่ด้านบนแสดงการเปลี่ยนแปลงครั้งล่าสุด
"""),
            ("10. ภาษา", """
นโยบายนี้จัดทำขึ้นเป็นภาษาตุรกี ฉบับภาษาอื่นเป็นคำแปล หากมีข้อความที่แตกต่างกัน ให้ถือ{TR}ฉบับภาษาตุรกี{/TR}เป็นหลัก
"""),
            ("11. ติดต่อเรา", ""),
        ],
    ),
    support=dict(
        title="ความช่วยเหลือ",
        intro="พบปัญหาหรือมีไอเดีย? เขียนถึงเราได้ที่:",
        note="โดยปกติเราจะตอบกลับภายในไม่กี่วันทำการ หากคุณแจ้งรุ่น iPhone เวอร์ชัน iOS และหน้าจอหรือความลึกที่เกิดปัญหา เราจะช่วยคุณได้เร็วขึ้น",
        faq_title="คำถามที่พบบ่อย",
        faq=[
            ("ความคืบหน้าของฉันถูกบันทึกไว้ที่ไหน",
             "เหรียญ การอัปเกรด และสมุดภาพปลาของคุณจะถูกบันทึกไว้เฉพาะใน iPhone เครื่องนี้ ไม่มีบัญชีและไม่มีการบันทึกบนคลาวด์ หากคุณลบเกม ความคืบหน้าจะถูกลบไปด้วยและเราไม่สามารถกู้คืนได้ เมื่อย้ายไป iPhone เครื่องใหม่ การตั้งค่าจากข้อมูลสำรอง iCloud หรือการถ่ายโอนข้อมูลจากเครื่องเดิมมักจะนำความคืบหน้าของคุณมาด้วย"),
            ("เล่นอย่างไร",
             "แตะหน้าจอเพื่อเหวี่ยงเบ็ด ขณะเบ็ดจมลง ให้เลื่อนนิ้วไปทางซ้ายและขวาเพื่อหลบปลา ปลาตัวแรกที่แตะโดนจะติดเบ็ด แล้วเบ็ดจะเริ่มลอยขึ้น ขาขึ้นจะกลับกัน คุณจะจับปลาทุกตัวที่แตะโดน ได้มากเท่าที่ตะขอรับไหว เมื่อถึงผิวน้ำ ปลาที่จับได้จะลอยขึ้นกลางอากาศ แตะปลาเพื่อรับเหรียญสองเท่า ระวังแมงกะพรุน พวกมันต่อยแล้วปลาของคุณจะหลุดหนีไป"),
            ("การอัปเกรดมีประโยชน์อย่างไร",
             "{UPLINE}: เบ็ดลงไปได้ลึกขึ้น (สูงสุด 1,100 ม.) {UPHOOK}: ดึงปลาขึ้นมาได้มากขึ้นในแต่ละรอบ {UPLAMP}: ส่องสว่างน้ำมืดรอบตะขอเมื่อลึกกว่า 150 ม. {UPSHIELD}: ขณะจมลง ตะขอชนปลาได้สองสามตัวโดยไม่หยุด เมื่อมีเหรียญพอ ให้แตะการ์ดที่ด้านล่างของหน้าจอหลักเพื่อซื้อระดับถัดไป และจะมีคำอธิบายสั้น ๆ แสดงขึ้นด้วย"),
            ("จะเปลี่ยนภาษาได้อย่างไร",
             "Takanic จะเริ่มต้นด้วยภาษาของ iPhone ของคุณ (16 ภาษา) หากต้องการเปลี่ยน ให้แตะ ⚙ บนหน้าจอหลัก แล้วแตะ {LANGBTN} และเลือกจากรายการ"),
            ("จะปิดเสียงได้อย่างไร",
             "แตะ ⚙ บนหน้าจอหลัก แล้วแตะ {SON} ปุ่มจะเปลี่ยนเป็น {SOFF}"),
            ("ทำไมจึงเห็นโฆษณา",
             "Takanic เล่นได้ฟรีและอยู่ได้ด้วยโฆษณา ระหว่างหย่อนเบ็ดจะไม่มีโฆษณาเลย และในไม่กี่รอบแรกก็ไม่มีโฆษณาเลยเช่นกัน หลังจากนั้นโฆษณาเต็มหน้าจออาจแสดงไม่เกินหนึ่งครั้งในทุก ๆ สองสามรอบ เมื่อคุณกลับจากหน้าจอสรุปผลขึ้นเรือ โฆษณาแบบมีรางวัลเป็นตัวเลือก ที่หน้าจอสรุปผล แตะ {DOUBLE} แล้วดูโฆษณาสั้น ๆ เพื่อรับเหรียญของรอบนั้นเป็นสองเท่า ในเกมไม่มีการซื้อใด ๆ"),
            ("จะเปลี่ยนตัวเลือกโฆษณาและความเป็นส่วนตัวได้อย่างไร",
             "การอนุญาตให้ติดตาม: {PATH} ในเขตเศรษฐกิจยุโรป สหราชอาณาจักร และสวิตเซอร์แลนด์ ยังมีปุ่ม {PBTN} ในเมนู {SETBTN} ของเกมด้วย ดูรายละเอียดได้ใน{PRIV}นโยบายความเป็นส่วนตัว{/PRIV}"),
            ("ฉันเห็นโฆษณาที่ไม่เหมาะสม",
             "โปรดส่งอีเมลบอกเราว่าโฆษณานั้นแสดงอะไรและคุณเห็นเมื่อใด พร้อมภาพหน้าจอหากทำได้"),
        ],
    ),
    index=dict(
        genre="เกมตกปลา",
        tagline="ดำให้ลึก ตกให้หมด!",
        desc="Takanic เป็นเกมตกปลาสำหรับ iPhone เหวี่ยงเบ็ด หลบปลาขาลง แล้วกวาดจับให้หมดขาขึ้น! ใช้เหรียญอัปเกรดสายเบ็ด ตะขอ ไฟฉาย และโล่ ดำดิ่งลงไปถึง 1,100 เมตร และสะสมสมุดภาพปลาให้ครบ 100 ชนิด รองรับ 16 ภาษา",
        privacy_sub="ข้อมูลที่มีการประมวลผล ตัวเลือกโฆษณา",
        support_sub="คำถามที่พบบ่อยและการติดต่อ",
    ),
)
