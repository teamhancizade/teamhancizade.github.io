# German, French, Spanish, Portuguese (Brazil), Italian, Russian.
# Translations of the Turkish text; see texts_tr_en.py for the placeholders.

TEXTS = {}

TEXTS["de"] = dict(
    name="Deutsch", dir="ltr", hl="de", date="20. Oktober 2026",
    path="Einstellungen › Datenschutz &amp; Sicherheit › Tracking",
    terms="Nutzungsbedingungen (Standard-Lizenzvertrag von Apple)",
    privacy=dict(
        title="Datenschutzerklärung",
        updated="Zuletzt aktualisiert: {DATE}",
        intro="Diese Erklärung beschreibt, welche Daten verarbeitet werden, wenn Sie <b>Gravo: Block Puzzle</b> („Gravo“ oder „das Spiel“) auf dem iPhone spielen. Gravo wird von Emre Hancızade („wir“) entwickelt und veröffentlicht.",
        summary_title="Kurz gesagt",
        summary=[
            "Keine Konten, keine Registrierung und keine In-App-Käufe.",
            "Ihr Spielfortschritt und Ihre Einstellungen werden nur auf Ihrem Gerät gespeichert und nie an uns gesendet.",
            "Wir erheben keine personenbezogenen Daten über Sie.",
            "Die Werbung stammt von Google AdMob, das Geräte- und Nutzungsdaten erhebt. Apple fragt Sie um Erlaubnis für das Tracking; im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz wird zusätzlich das Einwilligungsformular von Google angezeigt.",
        ],
        sections=[
            ("1. Auf Ihrem Gerät gespeicherte Informationen", """
Ihr Level-Fortschritt, Ihre Sterne, Ihr Highscore, Ihre Sprach- und Toneinstellungen sowie Zähler, mit denen der Abstand zwischen Anzeigen gesteuert wird (zum Beispiel, wann die letzte Anzeige gezeigt wurde), werden nur auf Ihrem Gerät im Speicher des Spiels abgelegt. Sie werden weder an uns noch an andere gesendet, und wir haben keine Kopie davon. Wenn Sie das Spiel löschen, werden auch diese Informationen gelöscht. Sie können gemäß den Bedingungen von Apple in iCloud- oder Computer-Backups Ihres Geräts enthalten sein.
"""),
            ("2. Konten, Käufe und Geräteberechtigungen", """
Gravo hat keine Konten, keine Anmeldung und keine In-App-Käufe. Das Spiel fragt nicht nach Zugriff auf Standort, Kontakte, Fotos, Kamera oder Mikrofon. Die einzige Erlaubnis, um die es bittet, ist die unten beschriebene Tracking-Erlaubnis.
"""),
            ("3. Werbung (Google AdMob)", """
Gravo ist kostenlos und zeigt Werbung: Vollbildanzeigen nach manchen Levels und am Ende eines Endlosspiels sowie freiwillige Prämienanzeigen, die Sie ansehen können, wenn Sie nicht weiterkommen. Die Werbung wird über den Dienst AdMob von Google bereitgestellt. Die im Spiel enthaltene Google-Mobile-Ads-Software kann folgende Daten erheben, um Anzeigen auszuliefern und zu messen sowie Betrug und Missbrauch zu verhindern:

- Gerätekennungen: die Werbe-ID (IDFA, nur wenn Sie Tracking erlauben) und andere Gerätekennungen,
- IP-Adresse und der daraus abgeleitete ungefähre Standort,
- Geräteinformationen (Modell, Betriebssystemversion, Sprache, Bildschirm),
- Nutzungs- und Anzeigeninteraktionsdaten (gezeigte Anzeigen, Tippen, App-Starts),
- Diagnosedaten (Absturz- und Leistungsprotokolle).

Google verarbeitet diese Daten gemäß seiner eigenen Datenschutzerklärung: {GP}. Wie Google Informationen aus Apps verwendet, die seine Dienste nutzen, wird hier erklärt: {PS}. Diese Rohdaten werden nicht an uns weitergegeben; wir sehen nur zusammengefasste Berichte (etwa die Zahl der gezeigten Anzeigen und die erzielten Einnahmen).

Werbeinhalte sind auf Material beschränkt, das für ein allgemeines Publikum unter elterlicher Begleitung geeignet ist (PG).
"""),
            ("4. Tracking-Erlaubnis (App Tracking Transparency)", """
Wenn Sie das Spiel zum ersten Mal öffnen, erscheint ein kurzer, von Google erstellter Erklärungsbildschirm und danach die Abfrage von Apple zur Tracking-Erlaubnis. Wenn Sie das Tracking nicht erlauben, wird Ihre Werbe-ID nicht weitergegeben, und Sie sehen keine Anzeigen, die anhand Ihrer Aktivität in Apps und auf Websites anderer Unternehmen personalisiert sind; Sie sehen weiterhin Werbung, die für Sie aber weniger relevant sein kann. Sie können Ihre Wahl jederzeit unter {PATH} ändern.
"""),
            ("5. Einwilligung für Nutzer in Europa", """
Wenn Sie sich im Europäischen Wirtschaftsraum, im Vereinigten Königreich oder in der Schweiz befinden, wird vor dem Laden von Anzeigen ein Einwilligungsformular des Einwilligungstools von Google (User Messaging Platform) angezeigt. Darin können Sie personalisierter Werbung und damit verbundenen Datennutzungen zustimmen oder sie ablehnen. Ihre Entscheidung können Sie später über die Schaltfläche {PBTN} im Hauptmenü des Spiels ändern; diese Schaltfläche erscheint nur in Regionen, in denen eine Einwilligung erforderlich ist.
"""),
            ("6. Kinder", """
Gravo ist ein Spiel für ein allgemeines Publikum und nicht speziell für Kinder unter 13 Jahren konzipiert.
"""),
            ("7. Wenn Sie uns eine E-Mail schreiben", """
Wenn Sie uns wegen Support schreiben, erhalten wir Ihre E-Mail-Adresse und den Inhalt Ihrer Nachricht. Wir verwenden sie nur, um Ihnen zu antworten, bewahren sie nur so lange auf, wie es dafür nötig ist, und geben sie nicht an Dritte weiter.
"""),
            ("8. Ihre Rechte", """
Nach dem türkischen Gesetz Nr. 6698 zum Schutz personenbezogener Daten (KVKK), der EU-Datenschutz-Grundverordnung (DSGVO) und ähnlichen Gesetzen haben Sie unter anderem das Recht, Auskunft über Ihre personenbezogenen Daten zu verlangen, deren Berichtigung oder Löschung zu verlangen und ihrer Verarbeitung zu widersprechen. Da wir außer den E-Mails, die Sie uns senden, keine personenbezogenen Daten über Sie speichern, können Sie für Anliegen zu Werbedaten auch die Tools von Google nutzen: {MAC}. Bei allen Fragen und Anliegen erreichen Sie uns unter der unten genannten Adresse.
"""),
            ("9. Änderungen", """
Wir können diese Erklärung aktualisieren. Die aktuelle Fassung steht immer auf dieser Seite; das Datum oben zeigt die letzte Änderung.
"""),
            ("10. Sprache", """
Diese Erklärung wurde auf Türkisch verfasst; die Fassungen in anderen Sprachen sind Übersetzungen. Bei Abweichungen ist der {TR}türkische Text{/TR} maßgeblich.
"""),
            ("11. Kontakt", ""),
        ],
    ),
    support=dict(
        title="Support",
        intro="Haben Sie ein Problem oder eine Idee? Schreiben Sie uns:",
        note="Wir antworten in der Regel innerhalb weniger Werktage. Wenn Sie uns Ihr iPhone-Modell, Ihre iOS-Version und das Level oder den Bildschirm nennen, auf dem das Problem auftritt, können wir schneller helfen.",
        faq_title="Häufige Fragen",
        faq=[
            ("Wo wird mein Fortschritt gespeichert?",
             "Nur auf diesem iPhone. Es gibt kein Konto und keine Cloud-Speicherung. Wenn Sie das Spiel löschen, wird auch Ihr Fortschritt gelöscht, und wir können ihn nicht wiederherstellen. Wenn Sie ein neues iPhone aus einem iCloud-Backup einrichten oder die Daten von Ihrem alten Telefon übertragen, kommt Ihr Fortschritt in der Regel mit."),
            ("Wie ändere ich die Sprache?",
             "Gravo startet in der Sprache Ihres iPhones (16 Sprachen). Zum Ändern tippen Sie im Hauptmenü auf {LANGBTN} und wählen eine Sprache aus der Liste."),
            ("Wie schalte ich den Ton aus?",
             "Tippen Sie im Hauptmenü auf {SON}; die Schaltfläche wechselt zu {SOFF}."),
            ("Was ist Schütteln?",
             "Wenn Sie nicht weiterkommen, rüttelt Schütteln das Spielfeld durch: Alle Blöcke fallen in ihrer Spalte nach unten, und volle Reihen werden gelöscht. Wenn Sie Reihen löschen, füllt sich die Leiste oben rechts und Sie verdienen Schüttel-Züge. Tippen Sie auf das orangefarbene Abzeichen, um einen zu verwenden."),
            ("Warum sehe ich Werbung?",
             "Gravo ist kostenlos und wird durch Werbung finanziert. Während des Spielens gibt es keine Werbung; Vollbildanzeigen erscheinen nur nach manchen Levels und am Ende eines Endlosspiels. Prämienanzeigen sind freiwillig: Wenn Sie keine Schüttel-Züge mehr haben, können Sie eine kurze Anzeige ansehen und einen verdienen. Im Spiel gibt es keine Käufe."),
            ("Wie ändere ich meine Werbe- und Datenschutzeinstellungen?",
             "Tracking-Erlaubnis: {PATH}. Im Europäischen Wirtschaftsraum, im Vereinigten Königreich und in der Schweiz zusätzlich die Schaltfläche {PBTN} im Hauptmenü. Einzelheiten finden Sie in der {PRIV}Datenschutzerklärung{/PRIV}."),
            ("Ich habe eine unangemessene Anzeige gesehen.",
             "Bitte schreiben Sie uns per E-Mail, was die Anzeige zeigte und wann Sie sie gesehen haben, wenn möglich mit einem Screenshot."),
        ],
    ),
    index=dict(
        desc="Gravo ist ein Block-Puzzle-Spiel für das iPhone. Setze Blöcke, räume Reihen und Spalten ab – und wenn keine Züge mehr gehen, schüttle das Spielfeld und lass die Blöcke fallen. 50 Levels und ein Endlosmodus, in 16 Sprachen.",
        privacy_sub="Welche Daten verarbeitet werden, Werbeeinstellungen",
        support_sub="Häufige Fragen und Kontakt",
    ),
)

TEXTS["fr"] = dict(
    name="Français", dir="ltr", hl="fr", date="20 octobre 2026",
    path="Réglages › Confidentialité et sécurité › Suivi",
    terms="Conditions d’utilisation (contrat de licence standard d’Apple)",
    privacy=dict(
        title="Politique de confidentialité",
        updated="Dernière mise à jour : {DATE}",
        intro="Cette politique explique quelles données sont traitées lorsque vous jouez à <b>Gravo: Block Puzzle</b> (« Gravo » ou « le jeu ») sur iPhone. Gravo est développé et publié par Emre Hancızade (« nous »).",
        summary_title="En bref",
        summary=[
            "Pas de compte, pas d’inscription et pas d’achats intégrés.",
            "Votre progression et vos réglages sont enregistrés uniquement sur votre appareil et ne nous sont jamais envoyés.",
            "Nous ne collectons aucune donnée personnelle vous concernant.",
            "Les publicités sont fournies par Google AdMob, qui collecte des données sur l’appareil et son utilisation. Apple vous demande votre autorisation pour le suivi ; dans l’Espace économique européen, au Royaume-Uni et en Suisse, le formulaire de consentement de Google s’affiche également.",
        ],
        sections=[
            ("1. Informations enregistrées sur votre appareil", """
Votre progression dans les niveaux, vos étoiles, votre meilleur score, vos réglages de langue et de son, ainsi que les compteurs servant à espacer les publicités (par exemple, le moment où la dernière publicité a été affichée) sont enregistrés uniquement sur votre appareil, dans l’espace de stockage du jeu. Ils ne sont envoyés ni à nous ni à personne d’autre, et nous n’en avons aucune copie. Supprimer le jeu supprime ces informations. Elles peuvent figurer dans les sauvegardes iCloud ou sur ordinateur de votre appareil, selon les conditions d’Apple.
"""),
            ("2. Comptes, achats et autorisations de l’appareil", """
Gravo n’a ni compte, ni connexion, ni achats intégrés. Le jeu ne demande pas l’accès à votre position, à vos contacts, à vos photos, à l’appareil photo ou au micro. La seule autorisation demandée est l’autorisation de suivi décrite ci-dessous.
"""),
            ("3. Publicité (Google AdMob)", """
Gravo est gratuit et affiche des publicités : des publicités plein écran après certains niveaux et à la fin d’une partie en mode infini, ainsi que des publicités avec récompense facultatives que vous pouvez choisir de regarder lorsque vous êtes bloqué. Les publicités sont fournies par le service AdMob de Google. Le logiciel Google Mobile Ads intégré au jeu peut collecter les données suivantes pour afficher et mesurer les publicités et pour prévenir la fraude et les abus :

- identifiants de l’appareil : l’identifiant publicitaire (IDFA, uniquement si vous autorisez le suivi) et d’autres identifiants de l’appareil,
- adresse IP et localisation approximative qui en est déduite,
- informations sur l’appareil (modèle, version du système d’exploitation, langue, écran),
- données d’utilisation et d’interaction avec les publicités (publicités affichées, touchers, lancements de l’app),
- données de diagnostic (journaux de plantage et de performances).

Google traite ces données conformément à sa propre politique de confidentialité : {GP}. La manière dont Google utilise les informations provenant des applications qui utilisent ses services est expliquée ici : {PS}. Ces données brutes ne nous sont pas transmises ; nous ne voyons que des rapports agrégés (comme le nombre de publicités affichées et les revenus générés).

Le contenu publicitaire est limité à des contenus adaptés à un public général avec accord parental (PG).
"""),
            ("4. Autorisation de suivi (App Tracking Transparency)", """
À la première ouverture du jeu, un court écran d’explication préparé par Google s’affiche, suivi de la demande d’autorisation de suivi d’Apple. Si vous n’autorisez pas le suivi, votre identifiant publicitaire n’est pas partagé et vous ne verrez pas de publicités personnalisées en fonction de votre activité dans les apps et sites web d’autres sociétés ; vous verrez toujours des publicités, mais elles pourront être moins pertinentes pour vous. Vous pouvez modifier votre choix à tout moment dans {PATH}.
"""),
            ("5. Consentement des utilisateurs en Europe", """
Si vous vous trouvez dans l’Espace économique européen, au Royaume-Uni ou en Suisse, un formulaire de consentement de l’outil de gestion du consentement de Google (User Messaging Platform) s’affiche avant le chargement des publicités. Vous pouvez y accepter ou refuser les publicités personnalisées et les utilisations de données associées. Vous pouvez modifier votre décision plus tard avec le bouton {PBTN} du menu principal du jeu ; ce bouton n’apparaît que dans les régions où le consentement est requis.
"""),
            ("6. Enfants", """
Gravo est un jeu destiné à un public général et n’est pas spécialement conçu pour les enfants de moins de 13 ans.
"""),
            ("7. Si vous nous écrivez", """
Lorsque vous nous écrivez pour obtenir de l’aide, nous recevons votre adresse e-mail et le contenu de votre message. Nous les utilisons uniquement pour vous répondre, ne les conservons que le temps nécessaire à cette fin et ne les partageons pas avec des tiers.
"""),
            ("8. Vos droits", """
En vertu de la loi turque n° 6698 sur la protection des données personnelles (KVKK), du règlement général sur la protection des données de l’UE (RGPD) et de lois similaires, vous disposez notamment du droit d’accéder à vos données personnelles, d’en demander la rectification ou l’effacement et de vous opposer à leur traitement. Comme nous ne détenons aucune donnée personnelle vous concernant en dehors des e-mails que vous nous envoyez, vous pouvez aussi utiliser les outils de Google pour vos demandes relatives aux données publicitaires : {MAC}. Pour toute question ou demande, contactez-nous à l’adresse ci-dessous.
"""),
            ("9. Modifications", """
Nous pouvons mettre à jour cette politique. La version en vigueur figure toujours sur cette page ; la date en haut indique la dernière modification.
"""),
            ("10. Langue", """
Cette politique a été rédigée en turc ; les versions dans d’autres langues sont des traductions. En cas de divergence, le {TR}texte turc{/TR} fait foi.
"""),
            ("11. Contact", ""),
        ],
    ),
    support=dict(
        title="Assistance",
        intro="Un problème ou une idée ? Écrivez-nous :",
        note="Nous répondons généralement sous quelques jours ouvrés. Indiquer votre modèle d’iPhone, votre version d’iOS et le niveau ou l’écran où le problème se produit nous aide à vous aider plus vite.",
        faq_title="Questions fréquentes",
        faq=[
            ("Où ma progression est-elle enregistrée ?",
             "Uniquement sur cet iPhone. Il n’y a ni compte ni sauvegarde dans le cloud. Si vous supprimez le jeu, votre progression est supprimée aussi, et nous ne pouvons pas la récupérer. Lorsque vous passez à un nouvel iPhone, le configurer à partir d’une sauvegarde iCloud ou par transfert depuis votre ancien téléphone conserve généralement votre progression."),
            ("Comment changer la langue ?",
             "Gravo démarre dans la langue de votre iPhone (16 langues). Pour la changer, touchez {LANGBTN} dans le menu principal et choisissez une langue dans la liste."),
            ("Comment couper le son ?",
             "Touchez {SON} dans le menu principal ; le bouton devient {SOFF}."),
            ("Qu’est-ce qu’une secousse ?",
             "Quand vous êtes bloqué, une secousse fait trembler le plateau : chaque bloc tombe dans sa colonne et les lignes complètes sont effacées. Effacer des lignes remplit la barre en haut à droite et vous fait gagner des secousses. Touchez le badge orange pour en utiliser une."),
            ("Pourquoi y a-t-il des publicités ?",
             "Gravo est gratuit et financé par la publicité. Il n’y a pas de publicité pendant le jeu ; les publicités plein écran n’apparaissent qu’après certains niveaux et à la fin d’une partie en mode infini. Les publicités avec récompense sont facultatives : quand vous n’avez plus de secousses, vous pouvez regarder une courte publicité pour en gagner une. Le jeu ne propose aucun achat."),
            ("Comment modifier mes choix publicitaires et de confidentialité ?",
             "Autorisation de suivi : {PATH}. Dans l’Espace économique européen, au Royaume-Uni et en Suisse, également le bouton {PBTN} du menu principal. Les détails figurent dans la {PRIV}politique de confidentialité{/PRIV}."),
            ("J’ai vu une publicité inappropriée.",
             "Écrivez-nous ce que montrait la publicité et quand vous l’avez vue, avec une capture d’écran si possible."),
        ],
    ),
    index=dict(
        desc="Gravo est un jeu de puzzle de blocs pour iPhone. Place des blocs, efface lignes et colonnes, et quand tu n’as plus de coups, secoue le plateau pour faire tomber les blocs. 50 niveaux et un mode infini, en 16 langues.",
        privacy_sub="Données traitées, choix publicitaires",
        support_sub="Questions fréquentes et contact",
    ),
)

TEXTS["es"] = dict(
    name="Español", dir="ltr", hl="es", date="20 de octubre de 2026",
    path="Ajustes › Privacidad y seguridad › Rastreo",
    terms="Condiciones de uso (contrato de licencia estándar de Apple)",
    privacy=dict(
        title="Política de privacidad",
        updated="Última actualización: {DATE}",
        intro="Esta política explica qué datos se tratan cuando juegas a <b>Gravo: Block Puzzle</b> («Gravo» o «el juego») en iPhone. Gravo está desarrollado y publicado por Emre Hancızade («nosotros»).",
        summary_title="En resumen",
        summary=[
            "Sin cuentas, sin registro y sin compras dentro de la app.",
            "Tu progreso y tus ajustes se guardan solo en tu dispositivo y nunca se nos envían.",
            "No recopilamos datos personales sobre ti.",
            "Los anuncios los sirve Google AdMob, que recopila datos del dispositivo y de uso. Apple te pide permiso para el rastreo y, en el Espacio Económico Europeo, el Reino Unido y Suiza, también se muestra el formulario de consentimiento de Google.",
        ],
        sections=[
            ("1. Información guardada en tu dispositivo", """
Tu progreso en los niveles, tus estrellas, tu mejor puntuación, tus ajustes de idioma y sonido, y los contadores que sirven para espaciar los anuncios (por ejemplo, cuándo se mostró el último anuncio) se guardan solo en tu dispositivo, en el almacenamiento del propio juego. No se envían ni a nosotros ni a nadie más, y no tenemos ninguna copia. Al eliminar el juego se elimina esta información. Puede incluirse en las copias de seguridad de iCloud o del ordenador de tu dispositivo, según las condiciones de Apple.
"""),
            ("2. Cuentas, compras y permisos del dispositivo", """
Gravo no tiene cuentas, inicio de sesión ni compras dentro de la app. El juego no pide acceso a tu ubicación, contactos, fotos, cámara ni micrófono. El único permiso que solicita es el permiso de rastreo descrito más abajo.
"""),
            ("3. Publicidad (Google AdMob)", """
Gravo es gratuito y muestra anuncios: anuncios a pantalla completa después de algunos niveles y al terminar una partida del modo infinito, y anuncios bonificados opcionales que puedes elegir ver cuando te atascas. Los anuncios los proporciona el servicio AdMob de Google. El software Google Mobile Ads incluido en el juego puede recopilar los siguientes datos para mostrar y medir anuncios y para prevenir el fraude y el abuso:

- identificadores del dispositivo: el identificador de publicidad (IDFA, solo si permites el rastreo) y otros identificadores del dispositivo,
- dirección IP y la ubicación aproximada que se deduce de ella,
- información del dispositivo (modelo, versión del sistema operativo, idioma, pantalla),
- datos de uso y de interacción con anuncios (anuncios mostrados, toques, aperturas de la app),
- datos de diagnóstico (registros de fallos y de rendimiento).

Google trata estos datos conforme a su propia política de privacidad: {GP}. Aquí se explica cómo usa Google la información de las apps que utilizan sus servicios: {PS}. Estos datos en bruto no se nos transmiten; solo vemos informes agregados (como el número de anuncios mostrados y los ingresos obtenidos).

El contenido de los anuncios se limita a material apto para todos los públicos con orientación parental (PG).
"""),
            ("4. Permiso de rastreo (App Tracking Transparency)", """
La primera vez que abres el juego se muestra una breve pantalla explicativa preparada por Google y, después, la solicitud de permiso de rastreo de Apple. Si no permites el rastreo, tu identificador de publicidad no se comparte y no verás anuncios personalizados según tu actividad en apps y sitios web de otras empresas; seguirás viendo anuncios, pero pueden ser menos relevantes para ti. Puedes cambiar tu elección en cualquier momento en {PATH}.
"""),
            ("5. Consentimiento para usuarios en Europa", """
Si te encuentras en el Espacio Económico Europeo, el Reino Unido o Suiza, antes de cargar anuncios se muestra un formulario de consentimiento de la herramienta de gestión del consentimiento de Google (User Messaging Platform). En él puedes aceptar o rechazar los anuncios personalizados y los usos de datos relacionados. Puedes cambiar tu decisión más adelante con el botón {PBTN} del menú principal del juego; este botón solo aparece en las regiones donde se requiere consentimiento.
"""),
            ("6. Menores", """
Gravo es un juego para todos los públicos y no está diseñado específicamente para menores de 13 años.
"""),
            ("7. Si nos escribes", """
Cuando nos escribes para pedir ayuda, recibimos tu dirección de correo electrónico y el contenido de tu mensaje. Los usamos solo para responderte, los conservamos solo el tiempo necesario para ello y no los compartimos con terceros.
"""),
            ("8. Tus derechos", """
En virtud de la Ley turca n.º 6698 de Protección de Datos Personales (KVKK), del Reglamento General de Protección de Datos de la UE (RGPD) y de leyes similares, tienes derechos como acceder a tus datos personales, pedir que se corrijan o eliminen y oponerte a su tratamiento. Como no guardamos datos personales sobre ti aparte de los correos que nos envíes, también puedes usar las herramientas de Google para solicitudes sobre datos publicitarios: {MAC}. Puedes contactarnos con cualquier pregunta o solicitud en la dirección de abajo.
"""),
            ("9. Cambios", """
Podemos actualizar esta política. La versión vigente está siempre en esta página; la fecha de arriba indica el último cambio.
"""),
            ("10. Idioma", """
Esta política se redactó en turco; las versiones en otros idiomas son traducciones. En caso de discrepancia, prevalece el {TR}texto en turco{/TR}.
"""),
            ("11. Contacto", ""),
        ],
    ),
    support=dict(
        title="Soporte",
        intro="¿Tienes un problema o una idea? Escríbenos:",
        note="Normalmente respondemos en unos pocos días hábiles. Si nos indicas tu modelo de iPhone, tu versión de iOS y el nivel o la pantalla donde ocurre el problema, podremos ayudarte más rápido.",
        faq_title="Preguntas frecuentes",
        faq=[
            ("¿Dónde se guarda mi progreso?",
             "Solo en este iPhone. No hay cuenta ni guardado en la nube. Si eliminas el juego, también se elimina tu progreso y no podemos recuperarlo. Al cambiar a un iPhone nuevo, configurarlo desde una copia de seguridad de iCloud o transfiriendo los datos desde tu teléfono anterior normalmente conserva tu progreso."),
            ("¿Cómo cambio el idioma?",
             "Gravo se abre en el idioma de tu iPhone (16 idiomas). Para cambiarlo, toca {LANGBTN} en el menú principal y elige uno de la lista."),
            ("¿Cómo quito el sonido?",
             "Toca {SON} en el menú principal; cambiará a {SOFF}."),
            ("¿Qué es una sacudida?",
             "Cuando te atascas, una sacudida agita el tablero: cada bloque cae por su columna y las líneas completas se borran. Al borrar líneas se llena la barra de arriba a la derecha y ganas sacudidas. Toca la insignia naranja para usar una."),
            ("¿Por qué veo anuncios?",
             "Gravo es gratuito y se financia con anuncios. No hay anuncios mientras juegas; los anuncios a pantalla completa solo aparecen después de algunos niveles y al terminar una partida del modo infinito. Los anuncios bonificados son opcionales: cuando te quedas sin sacudidas, puedes ver un anuncio corto para ganar una. El juego no tiene compras."),
            ("¿Cómo cambio mis opciones de anuncios y privacidad?",
             "Permiso de rastreo: {PATH}. En el Espacio Económico Europeo, el Reino Unido y Suiza, también el botón {PBTN} del menú principal. Encontrarás los detalles en la {PRIV}Política de privacidad{/PRIV}."),
            ("He visto un anuncio inapropiado.",
             "Escríbenos qué mostraba el anuncio y cuándo lo viste, con una captura de pantalla si puedes."),
        ],
    ),
    index=dict(
        desc="Gravo es un juego de puzles de bloques para iPhone. Coloca bloques, borra filas y columnas y, cuando te quedes sin movimientos, sacude el tablero y deja caer los bloques. 50 niveles y un modo infinito, en 16 idiomas.",
        privacy_sub="Qué datos se tratan, opciones de anuncios",
        support_sub="Preguntas frecuentes y contacto",
    ),
)

TEXTS["pt"] = dict(
    name="Português", dir="ltr", hl="pt-BR", date="20 de outubro de 2026",
    path="Ajustes › Privacidade e Segurança › Rastreamento",
    terms="Termos de uso (contrato de licença padrão da Apple)",
    privacy=dict(
        title="Política de Privacidade",
        updated="Última atualização: {DATE}",
        intro="Esta política explica quais dados são tratados quando você joga <b>Gravo: Block Puzzle</b> (“Gravo” ou “o jogo”) no iPhone. O Gravo é desenvolvido e publicado por Emre Hancızade (“nós”).",
        summary_title="Em resumo",
        summary=[
            "Sem contas, sem cadastro e sem compras no app.",
            "Seu progresso e suas configurações ficam salvos apenas no seu dispositivo e nunca são enviados para nós.",
            "Não coletamos dados pessoais sobre você.",
            "Os anúncios são exibidos pelo Google AdMob, que coleta dados do dispositivo e de uso. A Apple pede sua permissão para o rastreamento e, no Espaço Econômico Europeu, no Reino Unido e na Suíça, o formulário de consentimento do Google também é exibido.",
        ],
        sections=[
            ("1. Informações salvas no seu dispositivo", """
Seu progresso nos níveis, suas estrelas, sua melhor pontuação, suas preferências de idioma e som e os contadores usados para espaçar os anúncios (por exemplo, quando o último anúncio foi exibido) ficam salvos apenas no seu dispositivo, no armazenamento do próprio jogo. Eles não são enviados para nós nem para ninguém, e não temos nenhuma cópia deles. Ao apagar o jogo, essas informações também são apagadas. Elas podem estar incluídas nos backups do iCloud ou do computador do seu dispositivo, conforme os termos da Apple.
"""),
            ("2. Contas, compras e permissões do dispositivo", """
O Gravo não tem contas, login nem compras no app. O jogo não pede acesso à sua localização, contatos, fotos, câmera ou microfone. A única permissão solicitada é a permissão de rastreamento descrita abaixo.
"""),
            ("3. Publicidade (Google AdMob)", """
O Gravo é gratuito e exibe anúncios: anúncios em tela cheia depois de alguns níveis e ao fim de uma partida no modo infinito, e anúncios premiados opcionais que você pode escolher assistir quando estiver travado. Os anúncios são fornecidos pelo serviço AdMob do Google. O software Google Mobile Ads incluído no jogo pode coletar os seguintes dados para exibir e medir anúncios e para evitar fraudes e abusos:

- identificadores do dispositivo: o identificador de publicidade (IDFA, somente se você permitir o rastreamento) e outros identificadores do dispositivo,
- endereço IP e a localização aproximada derivada dele,
- informações do dispositivo (modelo, versão do sistema operacional, idioma, tela),
- dados de uso e de interação com anúncios (anúncios exibidos, toques, aberturas do app),
- dados de diagnóstico (registros de falhas e de desempenho).

O Google trata esses dados de acordo com a própria política de privacidade: {GP}. A forma como o Google usa informações de apps que utilizam seus serviços é explicada aqui: {PS}. Esses dados brutos não são repassados para nós; vemos apenas relatórios agregados (como o número de anúncios exibidos e a receita obtida).

O conteúdo dos anúncios é limitado a material adequado para o público em geral com orientação dos pais (PG).
"""),
            ("4. Permissão de rastreamento (App Tracking Transparency)", """
Quando você abre o jogo pela primeira vez, aparece uma breve tela de explicação preparada pelo Google e, em seguida, o pedido de permissão de rastreamento da Apple. Se você não permitir o rastreamento, seu identificador de publicidade não é compartilhado e você não verá anúncios personalizados com base na sua atividade em apps e sites de outras empresas; você continuará vendo anúncios, mas eles podem ser menos relevantes para você. Você pode mudar sua escolha a qualquer momento em {PATH}.
"""),
            ("5. Consentimento para usuários na Europa", """
Se você estiver no Espaço Econômico Europeu, no Reino Unido ou na Suíça, um formulário de consentimento da ferramenta de gestão de consentimento do Google (User Messaging Platform) é exibido antes de os anúncios serem carregados. Nele, você pode consentir ou recusar anúncios personalizados e os usos de dados relacionados. Você pode mudar sua decisão depois pelo botão {PBTN} no menu principal do jogo; esse botão só aparece nas regiões onde o consentimento é exigido.
"""),
            ("6. Crianças", """
O Gravo é um jogo para o público em geral e não foi criado especificamente para crianças menores de 13 anos.
"""),
            ("7. Se você nos enviar um e-mail", """
Quando você nos escreve pedindo suporte, recebemos seu endereço de e-mail e o conteúdo da sua mensagem. Usamos esses dados apenas para responder a você, guardamos apenas pelo tempo necessário para isso e não os compartilhamos com terceiros.
"""),
            ("8. Seus direitos", """
Nos termos da Lei turca de Proteção de Dados Pessoais nº 6698 (KVKK), do Regulamento Geral sobre a Proteção de Dados da UE (RGPD) e de leis semelhantes, você tem direitos como acessar seus dados pessoais, pedir que sejam corrigidos ou apagados e se opor ao seu tratamento. Como não mantemos dados pessoais sobre você além dos e-mails que você nos envia, você também pode usar as ferramentas do Google para solicitações sobre dados de publicidade: {MAC}. Fale conosco com qualquer dúvida ou solicitação pelo endereço abaixo.
"""),
            ("9. Alterações", """
Podemos atualizar esta política. A versão atual está sempre nesta página; a data no topo indica a última alteração.
"""),
            ("10. Idioma", """
Esta política foi redigida em turco; as versões em outros idiomas são traduções. Em caso de divergência, prevalece o {TR}texto em turco{/TR}.
"""),
            ("11. Contato", ""),
        ],
    ),
    support=dict(
        title="Suporte",
        intro="Está com algum problema ou tem uma ideia? Escreva para nós:",
        note="Normalmente respondemos em poucos dias úteis. Informar o modelo do seu iPhone, a versão do iOS e o nível ou a tela em que o problema acontece nos ajuda a ajudar você mais rápido.",
        faq_title="Perguntas frequentes",
        faq=[
            ("Onde meu progresso fica salvo?",
             "Somente neste iPhone. Não há conta nem salvamento na nuvem. Se você apagar o jogo, seu progresso também será apagado, e não conseguimos recuperá-lo. Ao trocar de iPhone, configurar o novo a partir de um backup do iCloud ou transferindo os dados do aparelho antigo normalmente mantém seu progresso."),
            ("Como mudo o idioma?",
             "O Gravo abre no idioma do seu iPhone (16 idiomas). Para mudar, toque em {LANGBTN} no menu principal e escolha um idioma na lista."),
            ("Como desligo o som?",
             "Toque em {SON} no menu principal; o botão muda para {SOFF}."),
            ("O que é a sacudida?",
             "Quando você trava, a sacudida chacoalha o tabuleiro: todos os blocos caem na própria coluna e as linhas completas são apagadas. Apagar linhas enche a barra no canto superior direito e rende sacudidas. Toque no selo laranja para usar uma."),
            ("Por que vejo anúncios?",
             "O Gravo é gratuito e mantido por anúncios. Não há anúncios durante a partida; anúncios em tela cheia só aparecem depois de alguns níveis e ao fim de uma partida no modo infinito. Os anúncios premiados são opcionais: quando suas sacudidas acabam, você pode assistir a um anúncio curto para ganhar uma. O jogo não tem compras."),
            ("Como mudo minhas escolhas de anúncios e privacidade?",
             "Permissão de rastreamento: {PATH}. No Espaço Econômico Europeu, no Reino Unido e na Suíça, também o botão {PBTN} no menu principal. Os detalhes estão na {PRIV}Política de Privacidade{/PRIV}."),
            ("Vi um anúncio inadequado.",
             "Escreva para nós contando o que o anúncio mostrava e quando você o viu, com uma captura de tela, se possível."),
        ],
    ),
    index=dict(
        desc="O Gravo é um jogo de quebra-cabeça de blocos para iPhone. Encaixe blocos, limpe linhas e colunas e, quando as jogadas acabarem, sacuda o tabuleiro e deixe os blocos caírem. 50 níveis e um modo infinito, em 16 idiomas.",
        privacy_sub="Quais dados são tratados, escolhas de anúncios",
        support_sub="Perguntas frequentes e contato",
    ),
)

TEXTS["it"] = dict(
    name="Italiano", dir="ltr", hl="it", date="20 ottobre 2026",
    path="Impostazioni › Privacy e sicurezza › Tracciamento",
    terms="Condizioni d’uso (contratto di licenza standard di Apple)",
    privacy=dict(
        title="Informativa sulla privacy",
        updated="Ultimo aggiornamento: {DATE}",
        intro="Questa informativa spiega quali dati vengono trattati quando giochi a <b>Gravo: Block Puzzle</b> («Gravo» o «il gioco») su iPhone. Gravo è sviluppato e pubblicato da Emre Hancızade («noi»).",
        summary_title="In breve",
        summary=[
            "Nessun account, nessuna registrazione e nessun acquisto in-app.",
            "I tuoi progressi e le tue impostazioni sono salvati solo sul tuo dispositivo e non ci vengono mai inviati.",
            "Non raccogliamo dati personali che ti riguardano.",
            "Gli annunci sono forniti da Google AdMob, che raccoglie dati sul dispositivo e sull’utilizzo. Apple ti chiede il permesso per il tracciamento; nello Spazio economico europeo, nel Regno Unito e in Svizzera viene mostrato anche il modulo di consenso di Google.",
        ],
        sections=[
            ("1. Informazioni salvate sul tuo dispositivo", """
I tuoi progressi nei livelli, le stelle, il punteggio migliore, le impostazioni di lingua e audio e i contatori usati per distanziare gli annunci (ad esempio, quando è stato mostrato l’ultimo annuncio) sono salvati solo sul tuo dispositivo, nello spazio di archiviazione del gioco. Non vengono inviati né a noi né ad altri e non ne abbiamo alcuna copia. Eliminando il gioco, anche queste informazioni vengono eliminate. Possono essere incluse nei backup di iCloud o del computer del tuo dispositivo, secondo le condizioni di Apple.
"""),
            ("2. Account, acquisti e autorizzazioni del dispositivo", """
Gravo non ha account, accesso o acquisti in-app. Il gioco non chiede di accedere a posizione, contatti, foto, fotocamera o microfono. L’unica autorizzazione richiesta è quella di tracciamento descritta di seguito.
"""),
            ("3. Pubblicità (Google AdMob)", """
Gravo è gratuito e mostra annunci: annunci a schermo intero dopo alcuni livelli e alla fine di una partita in modalità infinita, e annunci con premio facoltativi che puoi scegliere di guardare quando sei bloccato. Gli annunci sono forniti dal servizio AdMob di Google. Il software Google Mobile Ads incluso nel gioco può raccogliere i seguenti dati per mostrare e misurare gli annunci e per prevenire frodi e abusi:

- identificatori del dispositivo: l’identificatore pubblicitario (IDFA, solo se consenti il tracciamento) e altri identificatori del dispositivo,
- indirizzo IP e la posizione approssimativa che ne deriva,
- informazioni sul dispositivo (modello, versione del sistema operativo, lingua, schermo),
- dati di utilizzo e di interazione con gli annunci (annunci mostrati, tocchi, aperture dell’app),
- dati di diagnostica (registri di arresti anomali e prestazioni).

Google tratta questi dati secondo la propria informativa sulla privacy: {GP}. Il modo in cui Google utilizza le informazioni provenienti dalle app che usano i suoi servizi è spiegato qui: {PS}. Questi dati grezzi non ci vengono trasmessi; vediamo solo report aggregati (come il numero di annunci mostrati e i ricavi ottenuti).

I contenuti pubblicitari sono limitati a materiale adatto a un pubblico generale con la guida dei genitori (PG).
"""),
            ("4. Autorizzazione al tracciamento (App Tracking Transparency)", """
Alla prima apertura del gioco viene mostrata una breve schermata esplicativa preparata da Google, seguita dalla richiesta di autorizzazione al tracciamento di Apple. Se non consenti il tracciamento, il tuo identificatore pubblicitario non viene condiviso e non vedrai annunci personalizzati in base alla tua attività nelle app e nei siti web di altre aziende; vedrai comunque annunci, ma potrebbero essere meno pertinenti per te. Puoi cambiare la tua scelta in qualsiasi momento in {PATH}.
"""),
            ("5. Consenso per gli utenti in Europa", """
Se ti trovi nello Spazio economico europeo, nel Regno Unito o in Svizzera, prima del caricamento degli annunci viene mostrato un modulo di consenso dello strumento di gestione del consenso di Google (User Messaging Platform). Nel modulo puoi accettare o rifiutare gli annunci personalizzati e i relativi utilizzi dei dati. Puoi cambiare la tua decisione in seguito con il pulsante {PBTN} nel menu principale del gioco; questo pulsante compare solo nelle regioni in cui è richiesto il consenso.
"""),
            ("6. Minori", """
Gravo è un gioco per un pubblico generale e non è pensato specificamente per bambini di età inferiore a 13 anni.
"""),
            ("7. Se ci scrivi", """
Quando ci scrivi per assistenza, riceviamo il tuo indirizzo e-mail e il contenuto del messaggio. Li usiamo solo per risponderti, li conserviamo solo per il tempo necessario a tale scopo e non li condividiamo con terzi.
"""),
            ("8. I tuoi diritti", """
Ai sensi della legge turca n. 6698 sulla protezione dei dati personali (KVKK), del Regolamento generale sulla protezione dei dati dell’UE (GDPR) e di leggi simili, hai diritti come accedere ai tuoi dati personali, chiederne la rettifica o la cancellazione e opporti al loro trattamento. Poiché non conserviamo dati personali che ti riguardano, a parte le e-mail che ci invii, per le richieste sui dati pubblicitari puoi usare anche gli strumenti di Google: {MAC}. Per qualsiasi domanda o richiesta puoi contattarci all’indirizzo indicato sotto.
"""),
            ("9. Modifiche", """
Possiamo aggiornare questa informativa. La versione in vigore è sempre su questa pagina; la data in alto indica l’ultima modifica.
"""),
            ("10. Lingua", """
Questa informativa è stata redatta in turco; le versioni in altre lingue sono traduzioni. In caso di discrepanza, prevale il {TR}testo turco{/TR}.
"""),
            ("11. Contatti", ""),
        ],
    ),
    support=dict(
        title="Assistenza",
        intro="Hai un problema o un’idea? Scrivici:",
        note="Di solito rispondiamo entro pochi giorni lavorativi. Indicarci il modello di iPhone, la versione di iOS e il livello o la schermata in cui si verifica il problema ci aiuta ad aiutarti più in fretta.",
        faq_title="Domande frequenti",
        faq=[
            ("Dove vengono salvati i miei progressi?",
             "Solo su questo iPhone. Non ci sono account né salvataggi nel cloud. Se elimini il gioco, vengono eliminati anche i tuoi progressi e non possiamo recuperarli. Quando passi a un nuovo iPhone, configurarlo da un backup di iCloud o trasferendo i dati dal vecchio telefono di solito mantiene i tuoi progressi."),
            ("Come cambio la lingua?",
             "Gravo si avvia nella lingua del tuo iPhone (16 lingue). Per cambiarla, tocca {LANGBTN} nel menu principale e scegli una lingua dall’elenco."),
            ("Come disattivo l’audio?",
             "Tocca {SON} nel menu principale; il pulsante diventa {SOFF}."),
            ("Che cos’è la scossa?",
             "Quando sei bloccato, la scossa fa tremare il tabellone: ogni blocco cade lungo la sua colonna e le righe complete vengono eliminate. Eliminando righe si riempie la barra in alto a destra e guadagni scosse. Tocca il badge arancione per usarne una."),
            ("Perché vedo annunci?",
             "Gravo è gratuito ed è sostenuto dagli annunci. Durante il gioco non ci sono annunci; quelli a schermo intero compaiono solo dopo alcuni livelli e alla fine di una partita in modalità infinita. Gli annunci con premio sono facoltativi: quando hai finito le scosse, puoi guardare un breve annuncio per guadagnarne una. Nel gioco non ci sono acquisti."),
            ("Come cambio le mie scelte su annunci e privacy?",
             "Autorizzazione al tracciamento: {PATH}. Nello Spazio economico europeo, nel Regno Unito e in Svizzera, anche il pulsante {PBTN} nel menu principale. I dettagli sono nell’{PRIV}Informativa sulla privacy{/PRIV}."),
            ("Ho visto un annuncio inappropriato.",
             "Scrivici cosa mostrava l’annuncio e quando l’hai visto, se possibile con uno screenshot."),
        ],
    ),
    index=dict(
        desc="Gravo è un puzzle a blocchi per iPhone. Posiziona i blocchi, elimina righe e colonne e, quando non hai più mosse, scuoti il tabellone e fai cadere i blocchi. 50 livelli e una modalità infinita, in 16 lingue.",
        privacy_sub="Quali dati vengono trattati, scelte sugli annunci",
        support_sub="Domande frequenti e contatti",
    ),
)

TEXTS["ru"] = dict(
    name="Русский", dir="ltr", hl="ru", date="20 октября 2026 г.",
    path="Настройки › Конфиденциальность и безопасность › Отслеживание",
    terms="Условия использования (стандартное лицензионное соглашение Apple)",
    privacy=dict(
        title="Политика конфиденциальности",
        updated="Последнее обновление: {DATE}",
        intro="Эта политика объясняет, какие данные обрабатываются, когда вы играете в <b>Gravo: Block Puzzle</b> («Gravo» или «игра») на iPhone. Gravo разрабатывает и издаёт Emre Hancızade («мы»).",
        summary_title="Кратко",
        summary=[
            "Нет аккаунтов, регистрации и встроенных покупок.",
            "Ваш прогресс и настройки хранятся только на вашем устройстве и никогда не отправляются нам.",
            "Мы не собираем ваши персональные данные.",
            "Рекламу показывает Google AdMob, который собирает данные об устройстве и его использовании. Apple спрашивает ваше разрешение на отслеживание, а в Европейской экономической зоне, Великобритании и Швейцарии дополнительно показывается форма согласия Google.",
        ],
        sections=[
            ("1. Информация, хранящаяся на вашем устройстве", """
Ваш прогресс по уровням, звёзды, лучший счёт, настройки языка и звука, а также счётчики, по которым регулируется частота рекламы (например, когда была показана последняя реклама), хранятся только на вашем устройстве, в хранилище самой игры. Они не отправляются ни нам, ни кому-либо ещё, и у нас нет их копии. При удалении игры эта информация тоже удаляется. Она может входить в резервные копии вашего устройства в iCloud или на компьютере в соответствии с условиями Apple.
"""),
            ("2. Аккаунты, покупки и разрешения устройства", """
В Gravo нет аккаунтов, входа и встроенных покупок. Игра не запрашивает доступ к геопозиции, контактам, фотографиям, камере или микрофону. Единственное разрешение, которое она запрашивает, — разрешение на отслеживание, описанное ниже.
"""),
            ("3. Реклама (Google AdMob)", """
Gravo бесплатна и показывает рекламу: полноэкранную рекламу после некоторых уровней и по окончании игры в бесконечном режиме, а также необязательную рекламу с вознаграждением, которую вы можете посмотреть, если застряли. Рекламу предоставляет сервис Google AdMob. Встроенное в игру ПО Google Mobile Ads может собирать следующие данные, чтобы показывать и измерять рекламу, а также предотвращать мошенничество и злоупотребления:

- идентификаторы устройства: рекламный идентификатор (IDFA, только если вы разрешили отслеживание) и другие идентификаторы устройства,
- IP-адрес и определённое по нему приблизительное местоположение,
- сведения об устройстве (модель, версия операционной системы, язык, экран),
- данные об использовании и взаимодействии с рекламой (показанные объявления, нажатия, запуски приложения),
- диагностические данные (журналы сбоев и производительности).

Google обрабатывает эти данные в соответствии со своей политикой конфиденциальности: {GP}. Как Google использует информацию из приложений, которые пользуются его сервисами, объясняется здесь: {PS}. Эти исходные данные нам не передаются; мы видим только сводные отчёты (например, число показанных объявлений и полученный доход).

Рекламный контент ограничен материалами, подходящими для широкой аудитории под присмотром родителей (PG).
"""),
            ("4. Разрешение на отслеживание (App Tracking Transparency)", """
При первом запуске игры появляется короткий поясняющий экран, подготовленный Google, а затем запрос Apple на разрешение отслеживания. Если вы не разрешите отслеживание, ваш рекламный идентификатор не передаётся и вам не показывается реклама, персонализированная на основе ваших действий в приложениях и на сайтах других компаний; реклама всё равно будет показываться, но может быть менее интересной для вас. Изменить выбор можно в любой момент в разделе {PATH}.
"""),
            ("5. Согласие для пользователей в Европе", """
Если вы находитесь в Европейской экономической зоне, Великобритании или Швейцарии, перед загрузкой рекламы показывается форма согласия от инструмента управления согласием Google (User Messaging Platform). В ней вы можете дать согласие на персонализированную рекламу и связанное с ней использование данных или отказаться от них. Позже вы можете изменить решение кнопкой {PBTN} в главном меню игры; эта кнопка появляется только в регионах, где требуется согласие.
"""),
            ("6. Дети", """
Gravo — игра для широкой аудитории и не предназначена специально для детей младше 13 лет.
"""),
            ("7. Если вы пишете нам", """
Когда вы пишете нам в поддержку, мы получаем ваш адрес электронной почты и содержание письма. Мы используем их только для ответа вам, храним только столько, сколько для этого нужно, и не передаём третьим лицам.
"""),
            ("8. Ваши права", """
Согласно Закону Турции № 6698 о защите персональных данных (KVKK), Общему регламенту ЕС по защите данных (GDPR) и аналогичным законам, у вас есть права, в том числе на доступ к своим персональным данным, их исправление или удаление и возражение против их обработки. Поскольку мы не храним о вас персональных данных, кроме писем, которые вы нам отправляете, по вопросам рекламных данных вы также можете воспользоваться инструментами Google: {MAC}. С любыми вопросами и запросами обращайтесь к нам по адресу ниже.
"""),
            ("9. Изменения", """
Мы можем обновлять эту политику. Актуальная версия всегда находится на этой странице; дата вверху показывает последнее изменение.
"""),
            ("10. Язык", """
Эта политика составлена на турецком языке; версии на других языках являются переводами. В случае расхождений преимущественную силу имеет {TR}текст на турецком языке{/TR}.
"""),
            ("11. Контакты", ""),
        ],
    ),
    support=dict(
        title="Поддержка",
        intro="Возникла проблема или есть идея? Напишите нам:",
        note="Обычно мы отвечаем в течение нескольких рабочих дней. Укажите модель iPhone, версию iOS и уровень или экран, где возникает проблема, — так мы поможем быстрее.",
        faq_title="Частые вопросы",
        faq=[
            ("Где сохраняется мой прогресс?",
             "Только на этом iPhone. Аккаунта и облачного сохранения нет. Если удалить игру, прогресс тоже удалится, и восстановить его мы не сможем. При переходе на новый iPhone прогресс обычно сохраняется, если настроить его из резервной копии iCloud или перенести данные со старого телефона."),
            ("Как сменить язык?",
             "Gravo запускается на языке вашего iPhone (16 языков). Чтобы сменить его, нажмите {LANGBTN} в главном меню и выберите язык из списка."),
            ("Как выключить звук?",
             "Нажмите {SON} в главном меню; кнопка сменится на {SOFF}."),
            ("Что такое встряска?",
             "Когда вы застряли, встряска трясёт поле: каждый блок падает вниз по своему столбцу, а заполненные линии исчезают. Убирая линии, вы заполняете шкалу в правом верхнем углу и получаете встряски. Чтобы использовать встряску, нажмите на оранжевый значок."),
            ("Почему я вижу рекламу?",
             "Gravo бесплатна и существует за счёт рекламы. Во время игры рекламы нет; полноэкранная реклама появляется только после некоторых уровней и по окончании игры в бесконечном режиме. Реклама с вознаграждением необязательна: когда встряски закончились, можно посмотреть короткий ролик и получить одну. Покупок в игре нет."),
            ("Как изменить настройки рекламы и конфиденциальности?",
             "Разрешение на отслеживание: {PATH}. В Европейской экономической зоне, Великобритании и Швейцарии — также кнопка {PBTN} в главном меню. Подробности — в {PRIV}Политике конфиденциальности{/PRIV}."),
            ("Мне показали неприемлемую рекламу.",
             "Напишите нам, что было в рекламе и когда вы её видели, по возможности приложив снимок экрана."),
        ],
    ),
    index=dict(
        desc="Gravo — головоломка с блоками для iPhone. Ставь блоки, убирай строки и столбцы, а когда ходы закончатся, встряхни поле, и блоки упадут вниз. 50 уровней и бесконечный режим на 16 языках.",
        privacy_sub="Какие данные обрабатываются, настройки рекламы",
        support_sub="Частые вопросы и контакты",
    ),
)
