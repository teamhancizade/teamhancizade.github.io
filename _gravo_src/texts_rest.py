# Arabic, Indonesian, Vietnamese, Thai.
# Translations of the Turkish text; see texts_tr_en.py for the placeholders.

TEXTS = {}

TEXTS["ar"] = dict(
    name="العربية", dir="rtl", hl="ar", date="20 أكتوبر 2026",
    path="الإعدادات › الخصوصية والأمن › التتبع",
    terms="شروط الاستخدام (اتفاقية الترخيص القياسية من Apple)",
    privacy=dict(
        title="سياسة الخصوصية",
        updated="آخر تحديث: {DATE}",
        intro="توضّح هذه السياسة البيانات التي تُعالَج عند لعبك <b>Gravo: Block Puzzle</b> («Gravo» أو «اللعبة») على iPhone. يطوّر Emre Hancızade («نحن») لعبة Gravo وينشرها.",
        summary_title="باختصار",
        summary=[
            "لا حسابات ولا تسجيل ولا مشتريات داخل التطبيق.",
            "يُحفَظ تقدّمك وإعداداتك على جهازك فقط، ولا تُرسَل إلينا أبدًا.",
            "لا نجمع أي بيانات شخصية عنك.",
            "تُعرَض الإعلانات عبر Google AdMob، الذي يجمع بيانات عن الجهاز والاستخدام. تطلب Apple إذنك قبل التتبّع، وفي المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا يُعرَض أيضًا نموذج الموافقة من Google.",
        ],
        sections=[
            ("1. المعلومات المحفوظة على جهازك", """
يُحفَظ تقدّمك في المراحل ونجومك وأفضل نتيجة لك وإعدادات اللغة والصوت، إضافةً إلى العدّادات المستخدمة لتنظيم الفواصل بين الإعلانات (مثل وقت عرض آخر إعلان)، على جهازك فقط داخل مساحة التخزين الخاصة باللعبة. لا تُرسَل هذه المعلومات إلينا ولا إلى أي جهة أخرى، وليست لدينا أي نسخة منها. وعند حذف اللعبة تُحذَف هذه المعلومات أيضًا. وقد تُضمَّن في النسخ الاحتياطية لجهازك على iCloud أو على الكمبيوتر وفقًا لشروط Apple.
"""),
            ("2. الحسابات والمشتريات وأذونات الجهاز", """
لا تحتوي Gravo على حسابات أو تسجيل دخول أو مشتريات داخل التطبيق. ولا تطلب اللعبة الوصول إلى موقعك أو جهات الاتصال أو الصور أو الكاميرا أو الميكروفون. والإذن الوحيد الذي تطلبه هو إذن التتبّع الموضّح أدناه.
"""),
            ("3. الإعلانات (Google AdMob)", """
Gravo مجانية وتعرض إعلانات: إعلانات بملء الشاشة بعد بعض المراحل وعند انتهاء اللعب في الوضع اللانهائي، وإعلانات بمكافأة اختيارية يمكنك مشاهدتها إن شئت عندما تعلق. تُقدَّم الإعلانات عبر خدمة AdMob من Google. وقد يجمع برنامج Google Mobile Ads المضمَّن في اللعبة البيانات التالية لعرض الإعلانات وقياسها ومنع الاحتيال وإساءة الاستخدام:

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
إذا كنت في المنطقة الاقتصادية الأوروبية أو المملكة المتحدة أو سويسرا، يُعرَض قبل تحميل الإعلانات نموذج موافقة من أداة إدارة الموافقة لدى Google ‏(User Messaging Platform). يمكنك في هذا النموذج الموافقة على الإعلانات المخصّصة واستخدامات البيانات المرتبطة بها أو رفضها. ويمكنك تغيير قرارك لاحقًا من زر {PBTN} في القائمة الرئيسية للعبة؛ ولا يظهر هذا الزر إلا في المناطق التي تُشترَط فيها الموافقة.
"""),
            ("6. الأطفال", """
Gravo لعبة موجّهة إلى الجمهور العام، وليست مصمَّمة خصيصًا للأطفال دون 13 عامًا.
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
        note="نردّ عادةً خلال بضعة أيام عمل. إذا أخبرتنا بطراز جهاز iPhone وإصدار iOS والمرحلة أو الشاشة التي تحدث فيها المشكلة، يمكننا مساعدتك بشكل أسرع.",
        faq_title="الأسئلة الشائعة",
        faq=[
            ("أين يُحفَظ تقدّمي؟",
             "على هذا الـ iPhone فقط. لا يوجد حساب ولا حفظ سحابي. إذا حذفت اللعبة فسيُحذف تقدّمك أيضًا، ولا يمكننا استعادته. وعند الانتقال إلى iPhone جديد، فإن إعداده من نسخة iCloud الاحتياطية أو بالنقل من هاتفك القديم ينقل تقدّمك عادةً."),
            ("كيف أغيّر اللغة؟",
             "تبدأ Gravo بلغة جهاز iPhone لديك (16 لغة). لتغييرها، اضغط على {LANGBTN} في القائمة الرئيسية واختر لغة من القائمة."),
            ("كيف أُوقف الصوت؟",
             "اضغط على {SON} في القائمة الرئيسية؛ فيتحوّل الزر إلى {SOFF}."),
            ("ما هي الهزّة؟",
             "عندما تعلق، تهزّ الهزّة اللوحة: يسقط كل مكعّب إلى أسفل عموده، وتُمسَح الصفوف المكتملة. ومع مسح الصفوف يمتلئ الشريط في أعلى اليمين وتكسب هزّات. اضغط على الشارة البرتقالية لاستخدام واحدة."),
            ("لماذا أرى إعلانات؟",
             "Gravo مجانية وتُموَّل بالإعلانات. لا تظهر إعلانات أثناء اللعب؛ إذ تظهر الإعلانات بملء الشاشة فقط بعد بعض المراحل وعند انتهاء اللعب في الوضع اللانهائي. أما الإعلانات بمكافأة فاختيارية: عندما تنفد هزّاتك يمكنك مشاهدة إعلان قصير لتكسب هزّة. لا توجد مشتريات في اللعبة."),
            ("كيف أغيّر خياراتي المتعلقة بالإعلانات والخصوصية؟",
             "إذن التتبّع: {PATH}. وفي المنطقة الاقتصادية الأوروبية والمملكة المتحدة وسويسرا يوجد أيضًا زر {PBTN} في القائمة الرئيسية. التفاصيل في {PRIV}سياسة الخصوصية{/PRIV}."),
            ("رأيت إعلانًا غير لائق.",
             "يُرجى مراسلتنا بالبريد الإلكتروني بما عرضه الإعلان ومتى رأيته، مع لقطة شاشة إن أمكن."),
        ],
    ),
    index=dict(
        desc="Gravo لعبة ألغاز مكعّبات لجهاز iPhone. ضع المكعّبات وامسح الصفوف والأعمدة، وعندما تنفد حركاتك هزّ اللوحة ودع المكعّبات تسقط. 50 مرحلة ووضع لانهائي، بـ16 لغة.",
        privacy_sub="البيانات التي تُعالَج وخيارات الإعلانات",
        support_sub="الأسئلة الشائعة والتواصل",
    ),
)

TEXTS["id"] = dict(
    name="Bahasa Indonesia", dir="ltr", hl="id", date="20 Oktober 2026",
    path="Pengaturan › Privasi &amp; Keamanan › Pelacakan",
    terms="Ketentuan penggunaan (perjanjian lisensi standar Apple)",
    privacy=dict(
        title="Kebijakan Privasi",
        updated="Terakhir diperbarui: {DATE}",
        intro="Kebijakan ini menjelaskan data apa saja yang diproses saat Anda memainkan <b>Gravo: Block Puzzle</b> (“Gravo” atau “game ini”) di iPhone. Gravo dikembangkan dan diterbitkan oleh Emre Hancızade (“kami”).",
        summary_title="Singkatnya",
        summary=[
            "Tidak ada akun, pendaftaran, maupun pembelian dalam aplikasi.",
            "Progres dan pengaturan Anda hanya disimpan di perangkat Anda dan tidak pernah dikirim kepada kami.",
            "Kami tidak mengumpulkan data pribadi tentang Anda.",
            "Iklan ditayangkan oleh Google AdMob, yang mengumpulkan data perangkat dan penggunaan. Apple meminta izin Anda untuk pelacakan, dan di Wilayah Ekonomi Eropa, Inggris, dan Swiss formulir persetujuan Google juga ditampilkan.",
        ],
        sections=[
            ("1. Informasi yang disimpan di perangkat Anda", """
Progres level, bintang, skor terbaik, pengaturan bahasa dan suara, serta penghitung yang digunakan untuk mengatur jarak antariklan (misalnya kapan iklan terakhir ditampilkan) hanya disimpan di perangkat Anda, di penyimpanan milik game ini. Informasi tersebut tidak dikirim kepada kami atau kepada siapa pun, dan kami tidak memiliki salinannya. Menghapus game juga akan menghapus informasi ini. Informasi tersebut dapat ikut tersimpan dalam cadangan iCloud atau cadangan komputer perangkat Anda, sesuai ketentuan Apple.
"""),
            ("2. Akun, pembelian, dan izin perangkat", """
Gravo tidak memiliki akun, login, maupun pembelian dalam aplikasi. Game ini tidak meminta akses ke lokasi, kontak, foto, kamera, atau mikrofon Anda. Satu-satunya izin yang diminta adalah izin pelacakan yang dijelaskan di bawah.
"""),
            ("3. Iklan (Google AdMob)", """
Gravo gratis dan menampilkan iklan: iklan layar penuh setelah beberapa level dan saat permainan mode tanpa akhir selesai, serta iklan berhadiah opsional yang dapat Anda pilih untuk ditonton saat buntu. Iklan disediakan oleh layanan AdMob dari Google. Perangkat lunak Google Mobile Ads yang disertakan dalam game ini dapat mengumpulkan data berikut untuk menampilkan dan mengukur iklan serta mencegah penipuan dan penyalahgunaan:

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
Jika Anda berada di Wilayah Ekonomi Eropa, Inggris, atau Swiss, formulir persetujuan dari alat pengelola persetujuan Google (User Messaging Platform) akan ditampilkan sebelum iklan dimuat. Di formulir ini Anda dapat menyetujui atau menolak iklan yang dipersonalisasi dan penggunaan data terkait. Anda dapat mengubah keputusan Anda nanti melalui tombol {PBTN} di menu utama game; tombol ini hanya muncul di wilayah yang memerlukan persetujuan.
"""),
            ("6. Anak-anak", """
Gravo adalah game untuk khalayak umum dan tidak dirancang khusus untuk anak-anak di bawah 13 tahun.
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
        note="Kami biasanya membalas dalam beberapa hari kerja. Beri tahu kami model iPhone, versi iOS, dan level atau layar tempat masalah terjadi agar kami dapat membantu lebih cepat.",
        faq_title="Pertanyaan umum",
        faq=[
            ("Di mana progres saya disimpan?",
             "Hanya di iPhone ini. Tidak ada akun maupun penyimpanan cloud. Jika Anda menghapus game, progres Anda juga terhapus dan kami tidak dapat memulihkannya. Saat pindah ke iPhone baru, menyiapkannya dari cadangan iCloud atau dengan mentransfer data dari ponsel lama biasanya ikut membawa progres Anda."),
            ("Bagaimana cara mengganti bahasa?",
             "Gravo dimulai dalam bahasa iPhone Anda (16 bahasa). Untuk menggantinya, ketuk {LANGBTN} di menu utama lalu pilih dari daftar."),
            ("Bagaimana cara mematikan suara?",
             "Ketuk {SON} di menu utama; tombol akan berubah menjadi {SOFF}."),
            ("Apa itu goyang?",
             "Saat Anda buntu, goyang akan mengguncang papan: setiap blok jatuh ke bawah di kolomnya dan baris yang penuh terhapus. Menghapus baris mengisi bilah di kanan atas dan memberi Anda goyang. Ketuk lencana oranye untuk menggunakannya."),
            ("Mengapa saya melihat iklan?",
             "Gravo gratis dan didukung oleh iklan. Tidak ada iklan saat bermain; iklan layar penuh hanya muncul setelah beberapa level dan saat permainan mode tanpa akhir selesai. Iklan berhadiah bersifat opsional: saat goyang Anda habis, Anda dapat menonton iklan singkat untuk mendapatkan satu. Tidak ada pembelian dalam game."),
            ("Bagaimana cara mengubah pilihan iklan dan privasi saya?",
             "Izin pelacakan: {PATH}. Di Wilayah Ekonomi Eropa, Inggris, dan Swiss, juga melalui tombol {PBTN} di menu utama. Detailnya ada di {PRIV}Kebijakan Privasi{/PRIV}."),
            ("Saya melihat iklan yang tidak pantas.",
             "Silakan kirim email kepada kami tentang isi iklan dan kapan Anda melihatnya, sertakan tangkapan layar jika bisa."),
        ],
    ),
    index=dict(
        desc="Gravo adalah game puzzle balok untuk iPhone. Letakkan balok, hapus baris dan kolom, dan saat langkah habis, goyangkan papan dan biarkan balok berjatuhan. 50 level dan mode tanpa akhir, dalam 16 bahasa.",
        privacy_sub="Data apa yang diproses, pilihan iklan",
        support_sub="Pertanyaan umum dan kontak",
    ),
)

TEXTS["vi"] = dict(
    name="Tiếng Việt", dir="ltr", hl="vi", date="ngày 20 tháng 10 năm 2026",
    path="Cài đặt › Quyền riêng tư &amp; Bảo mật › Theo dõi",
    terms="Điều khoản sử dụng (thỏa thuận cấp phép tiêu chuẩn của Apple)",
    privacy=dict(
        title="Chính sách quyền riêng tư",
        updated="Cập nhật lần cuối: {DATE}",
        intro="Chính sách này giải thích những dữ liệu nào được xử lý khi bạn chơi <b>Gravo: Block Puzzle</b> (“Gravo” hoặc “trò chơi”) trên iPhone. Gravo do Emre Hancızade (“chúng tôi”) phát triển và phát hành.",
        summary_title="Tóm tắt",
        summary=[
            "Không có tài khoản, không cần đăng ký và không có mua hàng trong ứng dụng.",
            "Tiến trình và cài đặt của bạn chỉ được lưu trên thiết bị của bạn và không bao giờ được gửi cho chúng tôi.",
            "Chúng tôi không thu thập dữ liệu cá nhân về bạn.",
            "Quảng cáo do Google AdMob cung cấp; AdMob thu thập dữ liệu thiết bị và dữ liệu sử dụng. Apple sẽ xin phép bạn trước khi theo dõi, và tại Khu vực Kinh tế Châu Âu, Vương quốc Anh và Thụy Sĩ, biểu mẫu đồng ý của Google cũng được hiển thị.",
        ],
        sections=[
            ("1. Thông tin được lưu trên thiết bị của bạn", """
Tiến trình các màn chơi, số sao, điểm cao nhất, cài đặt ngôn ngữ và âm thanh, cùng các bộ đếm dùng để giãn cách quảng cáo (ví dụ: thời điểm quảng cáo gần nhất được hiển thị) chỉ được lưu trên thiết bị của bạn, trong bộ nhớ riêng của trò chơi. Chúng không được gửi cho chúng tôi hay bất kỳ ai khác, và chúng tôi không giữ bản sao nào. Khi bạn xóa trò chơi, các thông tin này cũng bị xóa. Chúng có thể nằm trong bản sao lưu iCloud hoặc bản sao lưu trên máy tính của thiết bị, theo các điều khoản của Apple.
"""),
            ("2. Tài khoản, mua hàng và quyền truy cập thiết bị", """
Gravo không có tài khoản, đăng nhập hay mua hàng trong ứng dụng. Trò chơi không yêu cầu quyền truy cập vị trí, danh bạ, ảnh, camera hay micrô của bạn. Quyền duy nhất trò chơi yêu cầu là quyền theo dõi được mô tả bên dưới.
"""),
            ("3. Quảng cáo (Google AdMob)", """
Gravo miễn phí và có hiển thị quảng cáo: quảng cáo toàn màn hình sau một số màn chơi và khi kết thúc một ván ở chế độ vô tận, cùng quảng cáo có thưởng không bắt buộc mà bạn có thể chọn xem khi bị bí. Quảng cáo được cung cấp bởi dịch vụ AdMob của Google. Phần mềm Google Mobile Ads tích hợp trong trò chơi có thể thu thập các dữ liệu sau để hiển thị, đo lường quảng cáo và ngăn chặn gian lận, lạm dụng:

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
Nếu bạn ở Khu vực Kinh tế Châu Âu, Vương quốc Anh hoặc Thụy Sĩ, trước khi tải quảng cáo, một biểu mẫu đồng ý từ công cụ quản lý sự đồng ý của Google (User Messaging Platform) sẽ được hiển thị. Trong biểu mẫu này, bạn có thể đồng ý hoặc từ chối quảng cáo được cá nhân hóa và các cách sử dụng dữ liệu liên quan. Bạn có thể thay đổi quyết định sau này bằng nút {PBTN} trong menu chính của trò chơi; nút này chỉ xuất hiện ở những khu vực yêu cầu sự đồng ý.
"""),
            ("6. Trẻ em", """
Gravo là trò chơi dành cho khán giả phổ thông và không được thiết kế riêng cho trẻ em dưới 13 tuổi.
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
        note="Chúng tôi thường trả lời trong vài ngày làm việc. Cho chúng tôi biết kiểu iPhone, phiên bản iOS và màn chơi hoặc màn hình xảy ra sự cố sẽ giúp chúng tôi hỗ trợ bạn nhanh hơn.",
        faq_title="Câu hỏi thường gặp",
        faq=[
            ("Tiến trình của tôi được lưu ở đâu?",
             "Chỉ trên chiếc iPhone này. Không có tài khoản và không có lưu trữ đám mây. Nếu bạn xóa trò chơi, tiến trình cũng bị xóa và chúng tôi không thể khôi phục. Khi chuyển sang iPhone mới, thiết lập máy từ bản sao lưu iCloud hoặc chuyển dữ liệu từ điện thoại cũ thường sẽ giữ lại tiến trình của bạn."),
            ("Làm sao để đổi ngôn ngữ?",
             "Gravo khởi động bằng ngôn ngữ của iPhone (16 ngôn ngữ). Để đổi, hãy chạm vào {LANGBTN} trong menu chính rồi chọn trong danh sách."),
            ("Làm sao để tắt âm thanh?",
             "Chạm vào {SON} trong menu chính; nút sẽ chuyển thành {SOFF}."),
            ("Lắc là gì?",
             "Khi bạn bị bí, lắc sẽ rung bàn chơi: mọi khối rơi xuống theo cột của nó và các hàng đầy sẽ bị xóa. Xóa hàng sẽ làm đầy thanh ở góc trên bên phải và giúp bạn kiếm thêm lượt lắc. Chạm vào huy hiệu màu cam để dùng một lượt."),
            ("Vì sao tôi thấy quảng cáo?",
             "Gravo miễn phí và được duy trì nhờ quảng cáo. Không có quảng cáo trong lúc chơi; quảng cáo toàn màn hình chỉ xuất hiện sau một số màn chơi và khi kết thúc một ván ở chế độ vô tận. Quảng cáo có thưởng là tùy chọn: khi hết lượt lắc, bạn có thể xem một quảng cáo ngắn để nhận một lượt. Trò chơi không có mua hàng."),
            ("Làm sao để thay đổi lựa chọn quảng cáo và quyền riêng tư?",
             "Quyền theo dõi: {PATH}. Tại Khu vực Kinh tế Châu Âu, Vương quốc Anh và Thụy Sĩ, còn có nút {PBTN} trong menu chính. Chi tiết có trong {PRIV}Chính sách quyền riêng tư{/PRIV}."),
            ("Tôi thấy một quảng cáo không phù hợp.",
             "Vui lòng email cho chúng tôi biết quảng cáo hiển thị gì và bạn thấy nó khi nào, kèm ảnh chụp màn hình nếu có thể."),
        ],
    ),
    index=dict(
        desc="Gravo là trò chơi xếp khối trên iPhone. Đặt khối, xóa hàng và cột, khi hết nước đi thì lắc bàn chơi cho các khối rơi xuống. 50 màn chơi và chế độ vô tận, hỗ trợ 16 ngôn ngữ.",
        privacy_sub="Dữ liệu nào được xử lý, lựa chọn quảng cáo",
        support_sub="Câu hỏi thường gặp và liên hệ",
    ),
)

TEXTS["th"] = dict(
    name="ไทย", dir="ltr", hl="th", date="20 ตุลาคม 2569",
    path="การตั้งค่า › ความเป็นส่วนตัวและความปลอดภัย › การติดตาม",
    terms="ข้อกำหนดการใช้งาน (สัญญาอนุญาตใช้งานมาตรฐานของ Apple)",
    privacy=dict(
        title="นโยบายความเป็นส่วนตัว",
        updated="อัปเดตล่าสุด: {DATE}",
        intro="นโยบายนี้อธิบายว่ามีการประมวลผลข้อมูลใดบ้างเมื่อคุณเล่น <b>Gravo: Block Puzzle</b> (“Gravo” หรือ “เกม”) บน iPhone โดย Gravo พัฒนาและเผยแพร่โดย Emre Hancızade (“เรา”)",
        summary_title="สรุปสั้น ๆ",
        summary=[
            "ไม่มีบัญชี ไม่ต้องลงทะเบียน และไม่มีการซื้อภายในแอป",
            "ความคืบหน้าและการตั้งค่าของคุณจะถูกเก็บไว้ในอุปกรณ์ของคุณเท่านั้น และจะไม่ถูกส่งมาให้เรา",
            "เราไม่เก็บรวบรวมข้อมูลส่วนบุคคลเกี่ยวกับคุณ",
            "โฆษณาแสดงโดย Google AdMob ซึ่งเก็บรวบรวมข้อมูลอุปกรณ์และข้อมูลการใช้งาน Apple จะขออนุญาตคุณก่อนการติดตาม และในเขตเศรษฐกิจยุโรป สหราชอาณาจักร และสวิตเซอร์แลนด์ จะแสดงแบบฟอร์มขอความยินยอมของ Google ด้วย",
        ],
        sections=[
            ("1. ข้อมูลที่เก็บไว้ในอุปกรณ์ของคุณ", """
ความคืบหน้าของด่าน ดาว คะแนนสูงสุด การตั้งค่าภาษาและเสียง รวมถึงตัวนับที่ใช้เว้นระยะการแสดงโฆษณา (เช่น เวลาที่แสดงโฆษณาครั้งล่าสุด) จะถูกเก็บไว้ในอุปกรณ์ของคุณเท่านั้น ภายในพื้นที่จัดเก็บของเกม ข้อมูลเหล่านี้จะไม่ถูกส่งมาให้เราหรือผู้อื่น และเราไม่มีสำเนาของข้อมูลดังกล่าว เมื่อคุณลบเกม ข้อมูลเหล่านี้จะถูกลบไปด้วย ทั้งนี้ข้อมูลอาจรวมอยู่ในข้อมูลสำรองของอุปกรณ์บน iCloud หรือบนคอมพิวเตอร์ ตามข้อกำหนดของ Apple
"""),
            ("2. บัญชี การซื้อ และสิทธิ์การเข้าถึงอุปกรณ์", """
Gravo ไม่มีบัญชี การเข้าสู่ระบบ หรือการซื้อภายในแอป เกมไม่ขอเข้าถึงตำแหน่ง รายชื่อติดต่อ รูปภาพ กล้อง หรือไมโครโฟนของคุณ สิทธิ์เดียวที่เกมขอคือสิทธิ์ในการติดตามตามที่อธิบายไว้ด้านล่าง
"""),
            ("3. โฆษณา (Google AdMob)", """
Gravo เล่นได้ฟรีและแสดงโฆษณา ได้แก่ โฆษณาเต็มหน้าจอหลังจบบางด่านและเมื่อจบเกมในโหมดไม่รู้จบ และโฆษณาแบบมีรางวัลซึ่งคุณเลือกดูได้ตามต้องการเมื่อเล่นต่อไม่ได้ โฆษณาให้บริการโดย AdMob ของ Google ซอฟต์แวร์ Google Mobile Ads ที่รวมอยู่ในเกมอาจเก็บรวบรวมข้อมูลต่อไปนี้เพื่อแสดงและวัดผลโฆษณา รวมถึงป้องกันการฉ้อโกงและการใช้งานในทางที่ผิด:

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
หากคุณอยู่ในเขตเศรษฐกิจยุโรป สหราชอาณาจักร หรือสวิตเซอร์แลนด์ ก่อนโหลดโฆษณาจะมีแบบฟอร์มขอความยินยอมจากเครื่องมือจัดการความยินยอมของ Google (User Messaging Platform) แสดงขึ้น ในแบบฟอร์มนี้คุณสามารถให้ความยินยอมหรือปฏิเสธโฆษณาที่ปรับให้เหมาะกับคุณและการใช้ข้อมูลที่เกี่ยวข้อง คุณเปลี่ยนการตัดสินใจภายหลังได้ด้วยปุ่ม {PBTN} ในเมนูหลักของเกม โดยปุ่มนี้จะปรากฏเฉพาะในภูมิภาคที่ต้องขอความยินยอม
"""),
            ("6. เด็ก", """
Gravo เป็นเกมสำหรับผู้ใช้ทั่วไป และไม่ได้ออกแบบมาสำหรับเด็กอายุต่ำกว่า 13 ปีโดยเฉพาะ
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
        note="โดยปกติเราจะตอบกลับภายในไม่กี่วันทำการ หากคุณแจ้งรุ่น iPhone เวอร์ชัน iOS และด่านหรือหน้าจอที่เกิดปัญหา เราจะช่วยคุณได้เร็วขึ้น",
        faq_title="คำถามที่พบบ่อย",
        faq=[
            ("ความคืบหน้าของฉันถูกบันทึกไว้ที่ไหน",
             "เฉพาะใน iPhone เครื่องนี้ ไม่มีบัญชีและไม่มีการบันทึกบนคลาวด์ หากคุณลบเกม ความคืบหน้าจะถูกลบไปด้วยและเราไม่สามารถกู้คืนได้ เมื่อย้ายไป iPhone เครื่องใหม่ การตั้งค่าจากข้อมูลสำรอง iCloud หรือการถ่ายโอนข้อมูลจากเครื่องเดิมมักจะนำความคืบหน้าของคุณมาด้วย"),
            ("จะเปลี่ยนภาษาได้อย่างไร",
             "Gravo จะเริ่มต้นด้วยภาษาของ iPhone ของคุณ (16 ภาษา) หากต้องการเปลี่ยน ให้แตะ {LANGBTN} ในเมนูหลักแล้วเลือกจากรายการ"),
            ("จะปิดเสียงได้อย่างไร",
             "แตะ {SON} ในเมนูหลัก ปุ่มจะเปลี่ยนเป็น {SOFF}"),
            ("การเขย่าคืออะไร",
             "เมื่อคุณเล่นต่อไม่ได้ การเขย่าจะทำให้กระดานสั่น บล็อกทุกก้อนจะตกลงตามคอลัมน์ของตัวเอง และแถวที่เต็มจะถูกลบออก การลบแถวจะเติมแถบที่มุมขวาบนและทำให้คุณได้สิทธิ์เขย่า แตะเหรียญตราสีส้มเพื่อใช้"),
            ("ทำไมจึงเห็นโฆษณา",
             "Gravo เล่นได้ฟรีและอยู่ได้ด้วยโฆษณา ระหว่างเล่นจะไม่มีโฆษณา โฆษณาเต็มหน้าจอจะแสดงเฉพาะหลังจบบางด่านและเมื่อจบเกมในโหมดไม่รู้จบเท่านั้น โฆษณาแบบมีรางวัลเป็นตัวเลือก เมื่อสิทธิ์เขย่าหมด คุณสามารถดูโฆษณาสั้น ๆ เพื่อรับสิทธิ์เขย่า 1 ครั้ง ในเกมไม่มีการซื้อใด ๆ"),
            ("จะเปลี่ยนตัวเลือกโฆษณาและความเป็นส่วนตัวได้อย่างไร",
             "การอนุญาตให้ติดตาม: {PATH} ในเขตเศรษฐกิจยุโรป สหราชอาณาจักร และสวิตเซอร์แลนด์ ยังมีปุ่ม {PBTN} ในเมนูหลักด้วย ดูรายละเอียดได้ใน{PRIV}นโยบายความเป็นส่วนตัว{/PRIV}"),
            ("ฉันเห็นโฆษณาที่ไม่เหมาะสม",
             "โปรดส่งอีเมลบอกเราว่าโฆษณานั้นแสดงอะไรและคุณเห็นเมื่อใด พร้อมภาพหน้าจอหากทำได้"),
        ],
    ),
    index=dict(
        desc="Gravo เป็นเกมพัซเซิลบล็อกสำหรับ iPhone วางบล็อก ลบแถวและคอลัมน์ และเมื่อไม่มีตาให้เดินแล้ว ก็เขย่ากระดานให้บล็อกร่วงลงมา 50 ด่านพร้อมโหมดไม่รู้จบ รองรับ 16 ภาษา",
        privacy_sub="ข้อมูลที่มีการประมวลผล ตัวเลือกโฆษณา",
        support_sub="คำถามที่พบบ่อยและการติดต่อ",
    ),
)
