"""Erzeugt aktuelles.html (de) und zh/aktuelles.html (zh) aus den Einträgen unten.

Neuer Beitrag: Eintrag oben in POSTS ergänzen, Bilder nach images/aktuelles/
(Langseite <= 1200 px, ohne EXIF), Videos nach media/ (<= 5 MB), dann:

    python tools/aktuelles.py

Medien: ("img", datei, alt_de, alt_zh)       Foto
        ("poster", datei, alt_de, alt_zh)    Plakat (wird nicht beschnitten)
        ("video", datei, alt_de, alt_zh, poster_bild)
        ("video", datei, alt_de, alt_zh, poster_bild, "wide")   Querformat: ganze Zeile, Fotos darunter
"""
from html import escape
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "images" / "aktuelles"

POSTS = [
    # ---------------------------------------------------------------- 2026
    dict(id="einewelthaus-2026", date="2026-10-10",
         de=("25 Jahre EineWeltHaus",
             ["Am 10. Oktober hat das EineWeltHaus in München sein 25-jähriges Bestehen gefeiert. Unser Verein war eingeladen und hat dort einen Workshop angeboten.",
              "Kinder konnten Spiele auf dem micro:bit ausprobieren und eine Lern-Drohne fliegen sehen."]),
         zh=("EineWeltHaus 25 周年庆典",
             ["10 月 10 日，慕尼黑 EineWeltHaus 庆祝成立 25 周年，协会受邀在现场举办工作坊。",
              "孩子们试玩了 micro:bit 小游戏，还观看了编程无人机飞行。"]),
         media=[("img", "2026-einewelthaus-drohne", "Ein Kind winkt der fliegenden Drohne zu", "孩子向飞行中的无人机挥手"),
                ("img", "2026-einewelthaus-tauziehen", "Ein Junge spielt LED-Tauziehen auf dem micro:bit", "男孩在 micro:bit 上玩 LED 拔河"),
                ("img", "2026-einewelthaus-punkt", "Ein Kind probiert das Reaktionsspiel „Schnapp den Punkt“ aus", "孩子试玩反应游戏“抓住光点”"),
                ("img", "2026-einewelthaus-geburtstag", "micro:bit mit Anleitung „Alles Gute, EineWeltHaus!“", "micro:bit 和“Alles Gute, EineWeltHaus!”说明单"),
                ("img", "2026-einewelthaus-schere", "Zwei micro:bits mit der Anleitung für Schere, Stein, Papier", "两块 micro:bit 和石头剪刀布说明单"),
                ("img", "2026-einewelthaus-robomaster", "Rote Lern-Drohne RoboMaster TT auf der Anleitung", "红色 RoboMaster TT 编程无人机和说明单")]),
    dict(id="kaenguru-2026", date="2026-09-23",
         de=("Mathe-Känguru: mit dem Nationalteam nach Polen",
             ["Luca aus unserem Wettbewerbsteam hat beim Känguru der Mathematik 2026 in der Klassenstufe 9/10 so gut abgeschnitten, dass er Ende Juli mit dem deutschen Team zum internationalen Mathematik-Camp nach Zakopane fahren durfte.",
              "Vorbereitet hat er sich unter anderem in unserem Känguru-Vorbereitungskurs."]),
         zh=("袋鼠数学：随德国队前往波兰",
             ["协会竞赛班的 Luca 同学在 2026 年德国袋鼠数学竞赛（9/10 年级组）中表现优异，7 月底代表德国前往波兰 Zakopane 参加国际数学夏令营。",
              "Luca 曾参加协会的小袋鼠数学竞赛准备班。"]),
         media=[("poster", "2026-kaenguru", "Plakat: Glückwunsch zum Känguru der Mathematik, Gruppenfoto in Zakopane", "喜报海报：袋鼠数学竞赛，Zakopane 合影")]),
    dict(id="herbstkurse-2026", date="2026-09-14",
         de=("Herbstkurse 2026",
             ["LEGO-Programmierung für Kinder ab 6 Jahren: 10 Termine ab 26. September, samstags in Gruppe A von 10:15 bis 11:45 Uhr oder Gruppe B von 11:50 bis 13:00 Uhr.",
              "Minecraft-Programmierung läuft online und beginnt Ende Oktober. Das Wettbewerbsteam für die WRO nimmt weiter neue Mitglieder auf.",
              "Ort: Lindwurmstraße 90, FOS/BOS-Gebäude, Raum 202."]),
         zh=("2026 秋季课程",
             ["Lego 编程课（线下）：6 岁以上，共 10 次课，9 月 26 日开课。A 班每周六 10:15–11:45，B 班每周六 11:50–13:00。",
              "Minecraft 编程（网课）10 月底开课。Robotik 竞赛队（WRO 等赛事）持续招生。",
              "上课地点：Lindwurmstr. 90，FOS/BOS 教学楼 202 教室。"]),
         media=[("poster", "2026-herbstkurse", "Plakat: Herbstkurse 2026", "海报：2026 秋季课程")]),
    dict(id="sommercamp-2026", date="2026-07-02",
         de=("Sommercamp",
             ["Zwei Ferienwochen zur Auswahl: 3. bis 7. August und 7. bis 11. September, jeweils von 9 bis 17 Uhr im EineWeltHaus, Schwanthalerstraße 80.",
              "Auf dem Programm stehen Robotik mit LEGO, etwas Minecraft, kreatives Lernen und Spiele drinnen und draußen. Die Kinder sind den ganzen Tag betreut. 80 € pro Tag inklusive Mittagessen."]),
         zh=("暑期夏令营",
             ["两期可选：8 月 3 日–7 日、9 月 7 日–11 日，每天 9:00–17:00，地点 EineWeltHaus（Schwanthalerstr. 80）。",
              "内容包括以 Lego 为主、Minecraft 为辅的机器人编程启蒙、创意学习、室内外游戏和全天看护。费用 80 欧/天，含午餐。"]),
         media=[("poster", "2026-sommercamp", "Plakat: Sommercamp 2026", "海报：2026 夏令营")]),
    dict(id="team-2026", date="2026-06-28",
         de=("Neue Saison: Das Wettbewerbsteam nimmt auf",
             ["Für die WRO-Saison 2027 suchen wir Jugendliche von 10 bis 18 Jahren mit etwas Programmiererfahrung. Wir teilen die Teams nach Alter, Bau- und Programmierkenntnissen ein und starten in den Kategorien Starter Mission und RoboMission. Das Training beginnt im September.",
              "Bis zu den Sommerferien kann man samstags von 13 bis 15 Uhr in Raum 202 zuschauen und mitmachen."]),
         zh=("新赛季竞赛队招募",
             ["WRO 2027 赛季招收 10–18 岁、有一定编程基础的青少年，按年龄、搭建和编程能力分组，参加 WRO Starter Mission 和 RoboMission 的比赛。9 月开始正式训练。",
              "放假前每周六 13–15 点可以来 202 教室参观体验。"]),
         media=[]),
    dict(id="trier-2026", date="2026-06-19",
         de=("Deutschlandfinale in Trier",
             ["Unser Junior-Team „Kleines Pferd“ ist zum WRO-Deutschlandfinale nach Trier gefahren und hat dort in der Kategorie RoboMission Platz 22 belegt. Allein der Weg ins Finale war ein großer Erfolg."]),
         zh=("WRO 德国总决赛（Trier）",
             ["协会 RoboMission Junior 队伍“小马”抵达 Trier 参加德国全国总决赛，最终获得第 22 名。一路走到总决赛，非常不容易。"]),
         media=[("img", "2026-trier-1", "Wettbewerbshalle des Deutschlandfinales in Trier", "Trier 总决赛赛场"),
                ("img", "2026-trier-2", "Unser Team vor der Halle in Trier", "队员们在 Trier 赛场外"),
                ("img", "2026-trier-3", "Das Team an seinem Arbeitstisch mit Roboter und Laptop", "队员们在调试机器人")]),
    dict(id="microbit-2026", date="2026-05-17",
         de=("micro:bit-Workshop: ein Mini-Computer in zwei Stunden",
             ["Am 24. Mai haben Kinder ab 6 Jahren ohne Vorkenntnisse den micro:bit programmiert: ein leuchtendes Abzeichen, einen Schüttel-Würfel, Sensoren für Temperatur und Bewegung und Geräte, die per Funk miteinander „sprechen“.",
              "10 bis 12 Uhr im EineWeltHaus, Raum 108, 30 € pro Kind."]),
         zh=("micro:bit 工作坊：2 小时做出会发光的小电脑",
             ["5 月 24 日（周日），6 岁以上、零基础的孩子用积木式编程做出会亮表情的电子徽章、摇一摇的电子骰子、能感应温度和动作的小装置，以及能互相“说话”的小电脑。",
              "10:00–12:00，EineWeltHaus 108 教室，30 欧/人。"]),
         media=[("poster", "2026-microbit", "Plakat: micro:bit-Workshop am 24. Mai", "海报：5 月 24 日 micro:bit 工作坊")]),
    dict(id="germering-2026", date="2026-05-15",
         de=("Germering: drei Starter-Teams, drei erste Preise",
             ["Beim WRO-Regionalwettbewerb in Germering am 15. Mai haben alle drei Teams in der Kategorie Starter Mission mit sehr hohen Punktzahlen einen 1. Preis gewonnen."]),
         zh=("Germering 赛区：三支 Starter 队伍全部一等奖",
             ["5 月 15 日 WRO Germering 赛区比赛中，协会三支 Starter Mission 队伍以超高分全部获得一等奖。"]),
         media=[("video", "2026-germering", "Video: Siegerehrung in Germering", "视频：Germering 赛区颁奖", "2026-germering")]),
    dict(id="pfingsten-2026", date="2026-04-30",
         de=("3D-Druck zum Muttertag und Pfingstcamp",
             ["Am 10. Mai haben Kinder ab 7 Jahren am 3D-Drucker einen eigenen Schlüsselanhänger für ihre Mutter entworfen und gedruckt.",
              "In den Pfingstferien gab es zwei Camps (26. bis 29. Mai und 1. bis 3. Juni, 9 bis 17 Uhr) mit LEGO SPIKE, Drohnen, Minecraft und 3D-Druck, 80 € pro Tag mit Mittagessen."]),
         zh=("母亲节 3D 打印课和圣灵降临节科技营",
             ["5 月 10 日，7 岁以上的孩子用 3D 打印机为妈妈设计并打印专属钥匙扣。",
              "圣灵降临节假期两期科技营（5 月 26–29 日、6 月 1–3 日，9:00–17:00）：Lego Spike、无人机、Minecraft、3D 打印，80 欧/天，含午餐。"]),
         media=[("poster", "2026-muttertag", "Plakat: 3D-Modelle zum Muttertag", "海报：母亲节 3D 打印"),
                ("poster", "2026-pfingstcamp", "Plakat: Pfingstcamp", "海报：圣灵降临节科技营")]),
    dict(id="ottobrunn-2026", date="2026-04-26",
         de=("Ottobrunn: Junior-Team qualifiziert sich fürs Deutschlandfinale",
             ["Beim WRO-Regionalwettbewerb in Ottobrunn am 25. April haben unsere vier Teams drei 1. Preise und einen 2. Preis gewonnen.",
              "Die beiden Starter-Mission-Teams lagen mit Höchstpunktzahl vorn. Das Junior-Team wurde Erster der Region und fuhr damit zum Deutschlandfinale, das Senior-Team wurde Zweiter."]),
         zh=("Ottobrunn 赛区：Junior 队晋级德国总决赛",
             ["4 月 25 日 WRO Ottobrunn 赛区比赛，协会四支队伍获得 3 个一等奖和 1 个二等奖。",
              "两支 Starter Mission 队伍以满分领先；Junior 组以赛区第一晋级德国总决赛，Senior 组获得二等奖。"]),
         media=[("video", "2026-ottobrunn-junior", "Video: Junior-Team in Ottobrunn", "视频：Junior 队在 Ottobrunn", "2026-ottobrunn-junior"),
                ("img", "2026-ottobrunn", "Zwei Teammitglieder mit Urkunde in Ottobrunn", "队员手持奖状")]),
    dict(id="ostercamp-2026", date="2026-04-05",
         de=("Ostercamp des Wettbewerbsteams",
             ["Fünf Tage lang hat das Wettbewerbsteam für die WRO trainiert: Aufgaben lösen, Programme debuggen, die LEGO-Roboter stabiler machen – und dazwischen gemeinsam Sport, Essen und Pausen."]),
         zh=("竞赛班复活节训练营",
             ["五天的竞赛训练营：一起解决难题、调试程序，让 Lego 小车跑得更稳，也一起运动、吃饭、放松，为 4 月的 WRO 比赛做准备。"]),
         media=[("img", "2026-ostercamp", "Gruppenfoto des Ostercamps", "复活节训练营合影"),
                ("video", "2026-ostercamp", "Video: Eindrücke aus dem Ostercamp", "视频：训练营花絮", "2026-ostercamp-video")]),
    dict(id="schnupper-2026", date="2026-03-24",
         de=("Schnupperkurse im neuen Raum",
             ["Seit März haben wir einen Raum im EineWeltHaus mitten in der Stadt, mit großer Terrasse. Dort gab es sonntags zweistündige Schnupperkurse ohne Vorkenntnisse: Minecraft Education am 29. März, Drohnen am 12. April und LEGO SPIKE am 26. April.",
              "Dazu kam am 21. März der erste STEM-Workshop in der Lindwurmstraße, bei dem die Kinder in Projekten bauen und programmieren."]),
         zh=("新场地的周末体验课",
             ["3 月起，协会在市中心 EineWeltHaus 有了新场地，外面还有大露台。周日 2 小时、零基础体验课：3 月 29 日 Minecraft 教育版，4 月 12 日无人机，4 月 26 日 Lego Spike。",
              "3 月 21 日在 Lindwurmstr. 90 举办了首期 STEM 项目制工作坊。"]),
         media=[("img", "2026-minecraft-raum-1", "Unser neuer Kursraum im EineWeltHaus", "EineWeltHaus 新教室"),
                ("poster", "2026-drohnen", "Plakat: Drohnen-Schnupperkurs am 12. April", "海报：4 月 12 日无人机体验课"),
                ("poster", "2026-spike", "Plakat: LEGO-SPIKE-Schnupperkurs am 26. April", "海报：4 月 26 日 Lego Spike 体验课")]),
    dict(id="fruehjahr-2026", date="2026-01-14",
         de=("Frühjahrskurse 2026",
             ["16 Termine vom 17. Januar bis 4. Juli: LEGO-Programmierung ab 7 Jahren samstags von 10:50 bis 11:50 Uhr, Python für Einsteiger ab 10 Jahren samstags von 12 bis 13 Uhr, beide in Raum 202, Lindwurmstraße 90.",
              "Minecraft Education online: samstags von 19 bis 20 Uhr (Januar bis März), ab März zusätzlich eine Gruppe für 9- bis 11-Jährige am Samstag und für 6- bis 8-Jährige am Sonntag, jeweils 10 Stunden."]),
         zh=("2026 春季课程",
             ["共 16 次课，1 月 17 日至 7 月 4 日：Lego 编程 7 岁以上，每周六 10:50–11:50；Python 初级 10 岁以上，每周六 12:00–13:00；地点 Lindwurmstr. 90，202 教室。",
              "Minecraft 教育版网课：1–3 月每周六 19:00–20:00；3 月起新开周六班（9–11 岁）和周日班（6–8 岁），每期 10 次课。"]),
         media=[("poster", "2026-fruehjahr", "Plakat: Frühjahrskurse 2026", "海报：2026 春季课程"),
                ("poster", "2026-minecraft-kurs", "Plakat: Minecraft-Education-Kurs", "海报：Minecraft 教育版编程课")]),
    # ---------------------------------------------------------------- 2025
    dict(id="museum-2025", date="2025-11-17",
         de=("Im Deutschen Museum mit Ma Zhiheng",
             ["In den Herbstferien (4. bis 6. November) haben wir mit dem Wissenschaftsautor Ma Zhiheng drei Tage im Deutschen Museum verbracht. Er erzählt die Geschichten hinter den Exponaten so, dass Kinder dranbleiben.",
              "Am 23. November folgte ein Nachmittag im Verkehrszentrum an der Theresienhöhe."]),
         zh=("跟马之恒老师逛德意志博物馆",
             ["秋假 11 月 4–6 日，协会与科普作家马之恒老师一起在德意志博物馆举办三天研学营，听展品背后的科学故事。",
              "11 月 23 日又组织了交通中心专场。"]),
         media=[("img", "2025-museum", "Gruppenfoto im Deutschen Museum", "德意志博物馆合影"),
                ("img", "2025-museum-verkehr-3", "Collage: Führung im Verkehrszentrum", "拼图：交通中心讲解")]),
    dict(id="lernhilfe-2025", date="2025-09-28",
         de=("Lernhilfe am Samstag",
             ["Wir stellen Räume für Nachhilfe in den Hauptfächern der weiterführenden Schule zur Verfügung: Deutsch, Englisch, Französisch, Latein, Mathematik, Physik, Chemie, Biologie und Informatik. Samstags von 12 bis 14 Uhr.",
              "Lehrkräfte, die mitmachen möchten, sind willkommen."]),
         zh=("蒲公英学业辅导平台",
             ["协会为老师和学生搭建课外辅导平台，提供场地（中文学校楼上）。科目：德语、英语、法语、拉丁语、数学、物理、化学、生物、信息科学。每周六 12:00–14:00。",
              "欢迎愿意奉献的老师加入。"]),
         media=[("poster", "2025-lernhilfe", "Plakat: Schüler-Nachhilfe-Plattform", "海报：学业辅导平台")]),
    dict(id="team-2025", date="2025-09-27",
         de=("Herbst 2025: neues Wettbewerbsteam, LEGO und Python",
             ["Nach einem 1. und einem 2. Preis in der letzten Saison haben wir neue Teams gebildet. Training samstags nachmittags, angeleitet von erfahrenen Trainerinnen und Trainern. Dazu liefen wieder LEGO-Robotik und Python für Einsteiger."]),
         zh=("2025 秋季：新竞赛队、Lego 和 Python",
             ["上届比赛两支队伍分别获得一等奖和二等奖，本学期组建新队伍，由经验丰富的老师带领，每周六下午训练。同时开设乐高机器人编程课和 Python 初级班。"]),
         media=[("poster", "2025-team", "Plakat: Robotik-Wettbewerbsteam sucht Mitglieder", "海报：机器人竞赛队招募")]),
    dict(id="flug-2025", date="2025-05-18",
         de=("Vom Museum in den Himmel: unser Flugprojekt",
             ["Am 16. März haben wir im Deutschen Museum die Luftfahrt erkundet und im Simulator geflogen. Am 23. März haben die Kinder mit einem Luftfahrtlehrer Flugmodelle mit Propeller und Steuerung gebaut.",
              "Am 17. Mai war der Erstflug auf der Theresienwiese."]),
         zh=("从博物馆到蓝天：飞行之旅",
             ["3 月 16 日参观德意志博物馆飞机展、体验飞行模拟；3 月 23 日在航空老师指导下亲手搭建带螺旋桨和控制器的固定翼飞机。",
              "5 月 17 日在啤酒节草坪首飞。"]),
         media=[("video", "2025-flug", "Video: Erstflug auf der Theresienwiese", "视频：啤酒节草坪首飞", "2025-flug-video", "wide"),
                ("img", "2025-flugzeugbau", "Kinder bauen Flugmodelle", "孩子们搭建飞机模型"),
                ("img", "2025-museum-flug", "Gruppe im Deutschen Museum", "德意志博物馆参观")]),
    dict(id="wro-2025", date="2025-05-17",
         de=("WRO 2025: ein 1. und ein 2. Preis",
             ["Zwei Teams, zwei Preise: Von zwölf Teams beim Regionalwettbewerb kamen alle anderen von Gymnasien, die seit September trainiert hatten. Unsere Kinder haben in ihrer Freizeit trainiert. Danke an alle Eltern fürs Fahren und Anfeuern."]),
         zh=("WRO 2025：一个一等奖、一个二等奖",
             ["两支队伍出征，分别获得一等奖和二等奖。本赛区 12 支队伍中其他都来自 Gymnasium，备赛时间更长；我们的队员利用课余时间备战。感谢家长们的接送和陪伴。"]),
         media=[("video", "2025-wro", "Video: unsere Teams beim Regionalwettbewerb 2025", "视频：2025 赛区比赛", "2025-wro")]),
    dict(id="garten-2025", date="2025-05-11",
         de=("Ausflug in den Botanischen Garten",
             ["Mit einer Biologin waren wir im Botanischen Garten München-Nymphenburg: Tropenhaus, Insekten im Biotopia Lab und ein VR-Flug mit „Birdy“. Zum Schluss haben die Kinder Wunschgläser und Masken aus Pflanzen gebastelt."]),
         zh=("春日植物园",
             ["跟随生物学博士李老师走进慕尼黑植物园：热带植物馆、Biotopia Lab 观察昆虫、VR 项目 Birdy 体验飞翔，最后亲手做植物许愿瓶和花草面具。"]),
         media=[("img", "2025-garten", "Gruppenfoto im Botanischen Garten", "植物园合影"),
                ("poster", "2025-garten-2", "Collage: Gewächshaus und VR-Brillen", "拼图：温室和 VR 体验"),
                ("poster", "2025-garten-3", "Collage: Tropenhaus und Bastelarbeiten", "拼图：热带馆和手工作品")]),
    dict(id="ostercamp-2025", date="2025-01-05",
         de=("Ostercamp auf Burg Schwaneck",
             ["Vom 20. bis 25. April 2025 waren wir mit Technikkursen und Experimenten auf Burg Schwaneck in Pullach."]),
         zh=("复活节春令营（Burg Schwaneck）",
             ["2025 年 4 月 20–25 日，在 Pullach 的 Burg Schwaneck 举办科技春令营：科技课程和科学实验。"]),
         media=[("poster", "2025-ostercamp", "Plakat: Ostercamp auf der Burg 2025", "海报：2025 复活节营")]),
    # ---------------------------------------------------------------- 2024
    dict(id="herbstcamp-2024", date="2024-10-27",
         de=("Herbstcamp auf Burg Schwaneck",
             ["Eine Woche in den Herbstferien (27. Oktober bis 2. November): LEGO-Greifer mit Motor bauen, Drohnen mit Scratch steuern, Minecraft Education. Dazu Planetarium, eine Wanderung an der Isar, Malen in der Natur und Bowling."]),
         zh=("秋令营（Burg Schwaneck）",
             ["秋假一周（10 月 27 日–11 月 2 日）：搭建电动乐高夹子、用 Scratch 编程控制无人机、Minecraft 教育版；还参观了天文馆，去伊萨河边徒步、写生，打保龄球。"]),
         media=[("img", "2024-camp-1", "Kinder programmieren am Laptop", "孩子们在电脑前编程"),
                ("img", "2024-camp-drohne", "Drohnen-Unterricht im Camp", "无人机课堂"),
                ("img", "2024-camp-3", "Pause auf der Wiese der Burg", "城堡草地上休息")]),
    dict(id="offen-2024", date="2024-10-02",
         de=("Tage der offenen Tür",
             ["Zum Start haben wir an zwei kostenlosen Infotagen LEGO-Robotik, programmierbare Drohnen und Roboter gezeigt, unter anderem am 16. Oktober im Bürgerhaus Haar."]),
         zh=("协会开放日",
             ["两场免费开放日展示乐高编程、可编程无人机和机器人，其中 10 月 16 日在 Haar 市民活动中心。"]),
         media=[("img", "2024-offen", "LEGO-Roboter beim Tag der offenen Tür", "开放日上的乐高机器人")]),
]

L = {
    "de": dict(lang="de", title="Aktuelles – ARLM e.V.",
               desc="Kurse, Camps und Wettbewerbe des AI Robot Löwenzahn Vereins in München: Rückblick mit Fotos und Videos.",
               h1="Aktuelles",
               intro="Kurse, Camps, Ausflüge und Wettbewerbe – was im Verein passiert ist, neueste Beiträge zuerst. Die Beiträge erscheinen zuerst auf unserem chinesischsprachigen Rednote-Kanal.",
               jump="Springen zu",
               start_h="2020: Start", start_p="Der Verein wird gegründet, seit Januar 2022 ist er im Vereinsregister eingetragen.",
               more="Neue Termine stehen zuerst auf <a href=\"https://www.rednote.com/user/profile/63a81e5700000000260059ac\">Rednote</a>. Fragen und Anmeldung: <a href=\"mailto:contact@arlmev.de\">contact@arlmev.de</a>.",
               nav=[("./#angebot", "Angebot"), ("./#wettbewerbe", "Wettbewerbe"), ("aktuelles.html", "Aktuelles"), ("./#verein", "Verein"), ("./#kontakt", "Kontakt"), ("./#mitmachen", "Mitmachen")],
               lang_link=('<a class="lang" href="zh/aktuelles.html" hreflang="zh" lang="zh">中文</a>'),
               navlabel="Hauptnavigation", pre="", logo_alt="ARLM – AI Robot Löwenzahn Verein in München e.V.",
               foot=[("satzung.html", "Satzung"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
               foot_lang='<a href="zh/aktuelles.html" hreflang="zh" lang="zh">中文</a>',
               canon="https://arlmev.de/aktuelles.html", locale="de_DE", og_img="og-de.jpg",
               og_alt="ARLM e.V.: Bau deinen Roboter. Tritt im Team an.", video_fallback="Video herunterladen"),
    "zh": dict(lang="zh-Hans", title="活动动态 – ARLM 慕尼黑蒲公英智能机器人协会",
               desc="慕尼黑蒲公英智能机器人协会的课程、营地和比赛回顾，附照片和视频。",
               h1="活动动态",
               intro="课程、营地、研学和比赛——协会的活动回顾，最新的在前。内容最先发布在我们的小红书账号。",
               jump="跳到",
               start_h="2020：起点", start_p="协会成立，2022 年 1 月在慕尼黑法院完成社团注册。",
               more="最新课程和活动请关注<a href=\"https://www.rednote.com/user/profile/63a81e5700000000260059ac\">小红书</a>。咨询报名：<a href=\"mailto:contact@arlmev.de\">contact@arlmev.de</a>。",
               nav=[("./#angebot", "课程活动"), ("./#wettbewerbe", "比赛"), ("aktuelles.html", "活动动态"), ("./#verein", "协会"), ("./#kontakt", "联系"), ("./#mitmachen", "加入我们")],
               lang_link='<a class="lang" href="../aktuelles.html" hreflang="de" lang="de">Deutsch</a>',
               navlabel="主导航", pre="../", logo_alt="ARLM 慕尼黑蒲公英智能机器人协会",
               foot=[("../satzung.html", "Satzung"), ("../impressum.html", "Impressum"), ("../datenschutz.html", "Datenschutz")],
               foot_lang='<a href="../aktuelles.html" hreflang="de" lang="de">Deutsch</a>',
               canon="https://arlmev.de/zh/aktuelles.html", locale="zh_CN", og_img="og-zh.jpg",
               og_alt="ARLM e.V.: 自己搭机器人，自己写程序，和队友去比赛", video_fallback="下载视频"),
}


def size(name):
    with Image.open(IMG / f"{name}.jpg") as im:
        return im.size


def fmt_date(iso, lang):
    y, m, d = iso.split("-")
    return f"{d}.{m}.{y}" if lang == "de" else f"{int(y)}年{int(m)}月{int(d)}日"


def media_html(items, lang, pre):
    if not items:
        return ""
    out = []
    single = len(items) == 1
    has_wide = any(it[0] == "video" and "wide" in it[5:] for it in items)
    for it in items:
        kind, name = it[0], it[1]
        alt = it[2] if lang == "de" else it[3]
        if kind == "video":
            w, h = size(it[4])
            ar = f' style="aspect-ratio:{w}/{h}"' if single else ""
            out.append(
                f'<figure class="vid{" wide" if "wide" in it[5:] else ""}"><video controls preload="none" playsinline width="{w}" height="{h}"{ar} '
                f'poster="{pre}images/aktuelles/{it[4]}.jpg" aria-label="{escape(alt)}">'
                f'<source src="{pre}media/{name}.mp4" type="video/mp4">'
                f'<a href="{pre}media/{name}.mp4">{L[lang]["video_fallback"]}</a></video></figure>')
        else:
            w, h = size(name)
            ar = f' style="aspect-ratio:{w}/{h}"' if single else ""
            cls = "poster" if kind == "poster" else "photo"
            out.append(
                f'<figure class="{cls}"><a href="{pre}images/aktuelles/{name}.jpg">'
                f'<img src="{pre}images/aktuelles/{name}.jpg" alt="{escape(alt)}" width="{w}" height="{h}"{ar} loading="lazy" decoding="async"></a></figure>')
    return f'<div class="media n{2 if has_wide else min(len(items), 3)}">' + "".join(out) + "</div>"


def page(lang):
    c = L[lang]
    pre = c["pre"]
    years = []
    for p in POSTS:
        y = p["date"][:4]
        if y not in years:
            years.append(y)
    rows, cur = [], None
    for p in POSTS:
        y = p["date"][:4]
        if y != cur:
            cur = y
            rows.append(f'<li class="yr" id="j{y}"><h2>{y}</h2></li>')
        title, paras = p[lang]
        body = "".join(f"<p>{escape(t)}</p>" for t in paras)
        rows.append(
            f'<li class="post" id="{p["id"]}"><article>'
            f'<time class="date" datetime="{p["date"]}">{fmt_date(p["date"], lang)}</time>'
            f'<h3>{escape(title)}</h3><div class="txt">{body}</div>{media_html(p["media"], lang, pre)}'
            f'</article></li>')
    rows.append(f'<li class="start"><h2>{c["start_h"]}</h2><p>{c["start_p"]}</p></li>')
    nav = "\n      ".join(
        ('<a class="cta"' if h.endswith("#mitmachen") else "<a") + f' href="{h}"' + (' aria-current="page"' if h == "aktuelles.html" else "") + f">{t}</a>" for h, t in c["nav"])
    foot = "\n    ".join(f'<a href="{h}" hreflang="de">{t}</a>' if lang == "zh" else f'<a href="{h}">{t}</a>' for h, t in c["foot"])
    jump = " ".join(f'<li><a href="#j{y}">{y}</a></li>' for y in years)
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<link rel="alternate" hreflang="de" href="https://arlmev.de/aktuelles.html">
<link rel="alternate" hreflang="zh" href="https://arlmev.de/zh/aktuelles.html">
<link rel="canonical" href="{c['canon']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ARLM e.V.">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:url" content="{c['canon']}">
<meta property="og:image" content="https://arlmev.de/images/{c['og_img']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{c['og_alt']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}images/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{pre}css/site.css">
<script src="{pre}js/site.js" defer></script>
</head>
<body>

<header class="top">
  <div class="wrap">
    <a class="logo" href="./"><img src="{pre}images/logo.png" alt="{c['logo_alt']}" width="232" height="85"></a>
    <nav aria-label="{c['navlabel']}">
      {nav}
      {c['lang_link']}
    </nav>
  </div>
</header>

<main>
<div class="pagehead">
  <div class="wrap">
    <h1>{c['h1']}</h1>
    <p>{c['intro']}</p>
    <ul class="years" aria-label="{c['jump']}">{jump}</ul>
  </div>
</div>

<div class="band feed">
  <div class="wrap">
    <ol class="track">
{chr(10).join(rows)}
    </ol>
    <p class="more">{c['more']}</p>
  </div>
</div>
</main>

<footer class="foot">
  <div class="wrap">
    <span class="c">© 2026 AI Robot Löwenzahn Verein in München (ARLM) e.V.</span>
    {foot}
    {c['foot_lang']}
  </div>
</footer>

</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "aktuelles.html").write_text(page("de"), encoding="utf-8")
    (ROOT / "zh" / "aktuelles.html").write_text(page("zh"), encoding="utf-8")
    print("aktuelles.html, zh/aktuelles.html geschrieben:", len(POSTS), "Beiträge")
