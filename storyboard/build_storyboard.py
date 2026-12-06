# -*- coding: utf-8 -*-
"""
Authoritative Storyboard, Shot List, Prompts & Credit Budget Generator
for BCC Corporate Film 2026: «Кавказская пленница — Операция: закрытие года»
"""
import csv
import json
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")

STYLE_BASE = (
    "Live-action 1960s Soviet adventure comedy cinema aesthetic matching photo6_POSTER.jpeg, "
    "warm sunlit Sovcolor / 35mm Kodak film grading, subtle analog film grain, natural skin texture, "
    "cinematic 35mm/50mm depth of field, believable expressive comedic acting."
)

NEG_BASE = (
    "No cartoon, no CGI look, no plastic skin, no face morphing, no character identity swap, "
    "no Soviet actor replacement, no extra fingers, no distorted hands, no flickering face, "
    "no robotic rocking motion, no unreadable AI Cyrillic text, no watermarks, no abrupt zoom."
)

SHOTS = [
    # BLOCK 0: OPENING POSTER (00:00 - 00:06, 6s)
    {
        "shot_id": "S00_01", "scene": 0, "duration": 6, "is_ai_video": False, "is_poc": False,
        "characters": "ALL (POSTER)", "refs": "references/photo6_POSTER.jpeg",
        "location": "Титульная заставка (утверждённый постер)", "costume": "Все герои в утверждённых костюмах с постера",
        "camera_angle": "Фронтальная композиция 16:9", "camera_movement": "Плавный 2.5D параллакс / лёгкий наезд (FFmpeg)",
        "actions": "Проявление корпоративного кинопостера «Кавказская пленница — Операция: закрытие года» с тёплым плёночным мерцанием кинопроектора.",
        "expressions": "Как на утверждённом постере",
        "dialogue": "[Без реплик — музыкальное вступление]",
        "audio": "Музыка: весёлая ретро-увертюра в духе советской комедии 60-х; SFX: лёгкий треск 35-мм кинопроектора.",
        "img_prompt": "Deterministic compositing from approved references/photo6_POSTER.jpeg adapted cleanly to 1920x1080 16:9 frame with vintage warm cream film border.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION (FFmpeg): 6s smooth slow push-in (1.00x -> 1.05x) on 16:9 adapted poster + subtle 35mm film gate weave and warm fade-in.",
        "neg_prompt": "No cropping of faces or Russian title text; preserve poster artwork 100% faithfully.",
        "credits": 0
    },

    # SCENE 1: ГОД НА ГОРИЗОНТЕ (00:06 - 00:35, 29s)
    {
        "shot_id": "S01_01", "scene": 1, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NONE (NARRATOR VO)", "refs": "references/photo6_POSTER.jpeg",
        "location": "Кавказские горы, солнечный серпантин", "costume": "—",
        "camera_angle": "Широкий панорамный общий план (Wide Establishing)", "camera_movement": "Плавное панорамирование слева направо вдоль горной дороги",
        "actions": "Солнечный свет скользит по заснеженным горным вершинам и извилистой кавказской дороге, лёгкий ветер колышет хвойные деревья.",
        "expressions": "—",
        "dialogue": "Голос за кадром: «Шёл декабрь 2026 года.»",
        "audio": "Музыка: бодрая гитарно-духовая советская комедийная тема; SFX: лёгкий горный ветер.",
        "img_prompt": f"Wide 16:9 sunlit Caucasus mountain panorama with snow-capped peaks, winding dirt serpentine road, rocky cliffs and pine trees matching the background of photo6_POSTER.jpeg. {STYLE_BASE}",
        "vid_prompt": f"Smooth cinematic aerial-style tracking pan across sunlit snow-capped Caucasus mountains and winding road, drifting cloud shadows, pine needles swaying gently. Warm 1960s 35mm film look. No speech.",
        "neg_prompt": NEG_BASE + " No modern billboards or cars.",
        "credits": 10
    },
    {
        "shot_id": "S01_02", "scene": 1, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "BCC STAFF (BACKGROUND), NARRATOR VO", "refs": "references/photo6_POSTER.jpeg",
        "location": "Современный офис БЦК (тёплая ретро-атмосфера)", "costume": "Деловая одежда сотрудников, лёгкий новогодний декор",
        "camera_angle": "Общий план офиса (Wide Interior)", "camera_movement": "Энергичный горизонтальный трекинг вдоль рабочих столов",
        "actions": "Резкий контрастный переход из гор в кипящий декабрьский офис БЦК: сотрудники несут папки, печатают на клавиатурах, на фоне горят новогодние гирлянды.",
        "expressions": "Деловая сосредоточенность и предновогодняя суета",
        "dialogue": "Голос за кадром: «Весь банк готовился к Новому году. И только Дирекция операционных процессов готовилась к закрытию года…»",
        "audio": "Музыка: переход в ритмичное тиканье-пиццикато; SFX: шум офиса, звон клавиатур, шелест бумаг, звонки телефонов.",
        "img_prompt": f"Wide 16:9 shot of a lively modern Bank CenterCredit open-plan office styled with warm 1960s golden sunlight, desks with computer monitors (softly out of focus, no readable text), stacks of manila folders, subtle New Year garlands in background. {STYLE_BASE}",
        "vid_prompt": f"Dynamic tracking shot through a bustling sunlit bank office in December, staff walking briskly with folders and typing intently at desks, subtle holiday lights twinkling in background. Warm 1960s film grain.",
        "neg_prompt": NEG_BASE + " No real banking credentials or garbled monitor text.",
        "credits": 10
    },
    {
        "shot_id": "S01_03", "scene": 1, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_turnaround_sheet.png",
        "location": "Кабинет Нины, офис БЦК", "costume": "Красная косынка в белый горошек, сине-белое клетчатое платье без рукавов",
        "camera_angle": "Средний план (Medium Shot), 3/4 справа", "camera_movement": "Плавный dolly-in к рабочему месту Нины",
        "actions": "Нина сосредоточенно работает за компьютером, быстро перелистывает отчёт в крафтовой папке и сверяет цифры на мониторе.",
        "expressions": "Предельная концентрация, лёгкая деловая строгость",
        "dialogue": "[Без реплик — действие перед показом экрана]",
        "audio": "Музыка: бодрый деловой ритм; SFX: быстрый стук клавиш, перелистывание плотных листов.",
        "img_prompt": f"Medium 16:9 shot of NINA (exact female employee from photo4_NINA.jpeg, red headscarf with white polka dots tied under chin, sleeveless blue-and-white gingham retro 1960s dress) sitting at a warm sunlit BCC bank office desk, typing intently at a computer with thick kraft folders beside her. {STYLE_BASE}",
        "vid_prompt": f"Smooth dolly-in on NINA from photo4_NINA.jpeg working intensely at her bank computer desk, eyes scanning the screen, fingers typing briskly, flipping a paper page on her desk. Natural motion, warm 1960s cinema grading.",
        "neg_prompt": NEG_BASE + " Keep red polka-dot headscarf and blue gingham dress exact.",
        "credits": 10
    },
    {
        "shot_id": "S01_04", "scene": 1, "duration": 4, "is_ai_video": False, "is_poc": False,
        "characters": "NONE (SCREEN INSERT)", "refs": "graphics/scene1_nina_screen.png",
        "location": "Экран монитора Нины (БЦК)", "costume": "—",
        "camera_angle": "Прямой макро-план интерфейса (Insert)", "camera_movement": "Детерминированная анимация полосы прогресса до 89%",
        "actions": "На экране чётко отображаются статусы: «Обработка счетов — в процессе», «Электронные каналы — сверка», «РГУ — завершение», индикатор «Годовое закрытие — 89%».",
        "expressions": "—",
        "dialogue": "[Чёткий экранный интерфейс]",
        "audio": "SFX: электронный импульс обновления таблицы, мягкое тиканье часов.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Clean fictional BCC operational dashboard in crisp Cyrillic: Обработка счетов — в процессе; Электронные каналы — сверка; РГУ — завершение; Годовое закрытие — 89%.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 4s animated banking progress HUD ticking smoothly up to 89% with subtle warm monitor glass reflection.",
        "neg_prompt": "Zero real customer data, zero AI-generated text.",
        "credits": 0
    },
    {
        "shot_id": "S01_05", "scene": 1, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_expressions_sheet.png",
        "location": "Кабинет Нины, офис БЦК", "costume": "Красная косынка в белый горошек, сине-белое клетчатое платье",
        "camera_angle": "Крупный план (Close-Up), чуть ниже уровня глаз", "camera_movement": "Лёгкое дыхание камеры (статичный штатив)",
        "actions": "Нина, не отрываясь от экрана компьютера, качает головой и твёрдо проговаривает реплику, продолжая проверять данные.",
        "expressions": "Решительная, непреклонная, профессионально строгая",
        "dialogue": "Нина: «Нет, нет… Пока все счета не обработаны, год не закрываем!»",
        "audio": "Диалог: голос Нины (чистый русский); SFX: приглушённый клик мыши.",
        "img_prompt": f"Close-up 16:9 cinematic shot of NINA (exact face from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) focused intensely on her off-screen computer monitor, subtle screen glow on her face, warm retro office bokeh behind her. {STYLE_BASE}",
        "vid_prompt": f"Close-up of NINA speaking firmly in Russian without taking her eyes off the monitor: 'Нет, нет… Пока все счета не обработаны, год не закрываем!' Natural subtle head shake, expressive believable eyebrows and accurate Russian lip-sync. Warm 1960s film texture.",
        "neg_prompt": NEG_BASE + " No awkward teeth or frozen eyes.",
        "credits": 10
    },
    {
        "shot_id": "S01_06", "scene": 1, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_expressions_sheet.png",
        "location": "Кабинет Нины, офис БЦК", "costume": "Красная косынка в белый горошек, сине-белое клетчатое платье",
        "camera_angle": "Крупный план (Close-Up)", "camera_movement": "Короткий акцентный наезд при сигнале уведомления",
        "actions": "В углу кадра (детерминированным оверлеем) всплывает красное окно «Срочно! Есть замечания!». Нина медленно закрывает глаза и тяжело, комично вздыхает.",
        "expressions": "Усталое комическое смирение",
        "dialogue": "[Всплывающее уведомление: «Срочно! Есть замечания!» + тяжёлый вздох Нины]",
        "audio": "SFX: резкий сигнал тревожного уведомления «ДИН-ДОН!», глубокий усталый вздох Нины; короткий комедийный струнный аккорд.",
        "img_prompt": f"Close-up 16:9 shot of NINA (exact face from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) at her bank desk reacting to an urgent alert, eyes gently closed in comedic exhaustion. {STYLE_BASE}",
        "vid_prompt": f"Close-up of NINA startled slightly by an alert chime, then slowly closing her eyes, lowering her shoulders, and letting out a long heavy comedic sigh. Realistic facial micro-expressions, warm 1960s film look.",
        "neg_prompt": NEG_BASE + " Leave upper-right clean space for deterministic Russian notification overlay.",
        "credits": 10
    },

    # SCENE 2: КОНКУРЕНТЫ ВЫХОДЯТ НА ОХОТУ (00:35 - 01:13, 38s)
    {
        "shot_id": "S02_01", "scene": 2, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY, BALBES, TRUS", "refs": "references/photo3_BYVALY.jpeg; references/photo1_BALBES.jpeg; references/photo2_TRUS.jpeg; references/photo6_POSTER.jpeg",
        "location": "Секретный штаб конкурирующего банка (полумрак, лампа, доска)", "costume": "Бывалый — папаха и полосатая рубашка; Балбес — берет и тельняшка; Трус — кепка и серый пиджак",
        "camera_angle": "Средний общий план на троих (Medium 3-Shot), лёгкий голландский угол 3°", "camera_movement": "Медленный заговорщический наезд на Бывалого в центре",
        "actions": "Троица склонилась над столом в секретном штабе. Бывалый стучит пальцем по схеме и заговорщически обращается к сообщникам.",
        "expressions": "Бывалый — хитрая уверенность; Балбес — любопытство; Трус — нервозность",
        "dialogue": "Бывалый: «Пока эта Нина не закрыла год, у нас есть шанс!»",
        "audio": "Музыка: комическая шпионская тема (контрабас, приглушённая труба, пиццикато); диалог Бывалого.",
        "img_prompt": f"Medium 16:9 three-shot in a moody warm-tungsten secret office headquarters of an unnamed rival bank. Center: BYVALY (man from photo3_BYVALY.jpeg, curly brown papakha hat, vertical striped shirt); Left: BALBES (woman from photo1_BALBES.jpeg, black knit beret, black-and-white striped telnyashka); Right: TRUS (man from photo2_TRUS.jpeg, beige flat cap, grey retro suit jacket and tie). Desk with vintage lamp, diagrams, folders. {STYLE_BASE}",
        "vid_prompt": f"Conspiratorial slow push-in on the trio around a desk lamp. Center man BYVALY taps the table slyly and speaks in Russian: 'Пока эта Нина не закрыла год, у нас есть шанс!' BALBES on left listens eagerly, TRUS on right glances nervously. Authentic 1960s Soviet comedy lighting.",
        "neg_prompt": NEG_BASE + " Never swap faces between photo1, photo2, photo3; keep BALBES female.",
        "credits": 10
    },
    {
        "shot_id": "S02_02", "scene": 2, "duration": 3, "is_ai_video": False, "is_poc": False,
        "characters": "NINA (PHOTO ON BOARD)", "refs": "references/photo4_NINA.jpeg; graphics/scene2_secret_plan.png",
        "location": "Секретная доска/стол штаба", "costume": "—",
        "camera_angle": "Крупный план сверху (Top-Down Insert)", "camera_movement": "Резкий акцентный наезд на красный заголовок плана",
        "actions": "На столе лежат фото Нины, красные нити схемы операционных процессов БЦК и секретный план с чётким штампом.",
        "expressions": "—",
        "dialogue": "[Надпись на плане: «ПЕРЕМАНИТЬ НИНУ. СОРВАТЬ ЗАКРЫТИЕ ГОДА БЦК»]",
        "audio": "SFX: звук удара резинового штампа «БАМ!» + детективный аккорд.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Vintage paper dossier on dark wood table featuring photo4_NINA.jpeg pinned with red thread, schematic chart, and crisp Russian red stamp: ПЕРЕМАНИТЬ НИНУ. СОРВАТЬ ЗАКРЫТИЕ ГОДА БЦК.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 3s punchy zoom-in on the secret plan board with paper texture and warm desk-lamp vignette.",
        "neg_prompt": "No AI garbled Cyrillic; exact Russian slogan.",
        "credits": 0
    },
    {
        "shot_id": "S02_03", "scene": 2, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "BALBES", "refs": "references/photo1_BALBES.jpeg; characters/BALBES/BALBES_turnaround_sheet.png",
        "location": "Секретный штаб конкурирующего банка", "costume": "Чёрный вязаный берет, чёрно-белая тельняшка, золотые серьги",
        "camera_angle": "Средне-крупный план (Medium Close-Up), взгляд вправо на Бывалого", "camera_movement": "Статичный киноплан",
        "actions": "Балбес наклоняет голову, хитро прищуривается и задаёт наивно-коварный вопрос.",
        "expressions": "Любопытно-озорная, чуть растерянная",
        "dialogue": "Балбес: «А если она всё-таки закроет?»",
        "audio": "Музыка: тихий комический контрабас; диалог Балбеса (женский комедийный голос).",
        "img_prompt": f"Medium close-up 16:9 of BALBES (exact female employee from photo1_BALBES.jpeg, wearing black knitted beret, black-and-white striped telnyashka shirt, small gold hoop earrings) in moody warm-lit vintage secret headquarters, looking right toward off-screen boss. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of BALBES (female employee from photo1_BALBES.jpeg) tilting her head playfully and asking in Russian: 'А если она всё-таки закроет?' Expressive eyebrows, natural comedic timing and accurate Russian lip movement.",
        "neg_prompt": NEG_BASE + " Preserve exact female identity from photo1_BALBES.jpeg.",
        "credits": 10
    },
    {
        "shot_id": "S02_04", "scene": 2, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "TRUS", "refs": "references/photo2_TRUS.jpeg; characters/TRUS/TRUS_turnaround_sheet.png",
        "location": "Секретный штаб конкурирующего банка", "costume": "Бежевая твидовая кепка, серый пиджак, рубашка и тёмный галстук",
        "camera_angle": "Крупный план (Close-Up), взгляд влево", "camera_movement": "Лёгкое тревожное приближение",
        "actions": "Трус в ужасе хватается обеими руками за щёки/голову и вздрагивает.",
        "expressions": "Комический ужас, широко раскрытые глаза",
        "dialogue": "Трус: «Тогда БЦК выполнит все показатели! Это катастрофа!»",
        "audio": "SFX: комический скрипичный тремоло-ужас; диалог Труса.",
        "img_prompt": f"Close-up 16:9 of TRUS (exact male employee from photo2_TRUS.jpeg, light beige vintage flat tweed cap, grey suit jacket, collared shirt and dark necktie) in warm-lit secret office, wide-eyed panic clutching his face. {STYLE_BASE}",
        "vid_prompt": f"Close-up of TRUS reacting in theatrical comic horror, hands jumping up near his cheeks, speaking urgently in Russian: 'Тогда БЦК выполнит все показатели! Это катастрофа!' Natural anxious comedic acting.",
        "neg_prompt": NEG_BASE + " Preserve exact male identity from photo2_TRUS.jpeg.",
        "credits": 10
    },
    {
        "shot_id": "S02_05", "scene": 2, "duration": 7, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY", "refs": "references/photo3_BYVALY.jpeg; characters/BYVALY/BYVALY_turnaround_sheet.png",
        "location": "Секретный штаб конкурирующего банка", "costume": "Каракулевая папаха, полосатая ретро-рубашка",
        "camera_angle": "Средне-крупный план (Medium Close-Up), чуть снизу (героико-злодейский ракурс)", "camera_movement": "Уверенный медленный наезд",
        "actions": "Бывалый решительно хлопает ладонью по столу, поднимает указательный палец и с пафосом излагает план.",
        "expressions": "Самодовольная властность, хитрый прищур",
        "dialogue": "Бывалый: «Не допустим! Переманивать будем обещаниями, комфортом и отсутствием авралов!»",
        "audio": "SFX: глухой удар ладонью по столу; диалог Бывалого.",
        "img_prompt": f"Slightly low-angle medium close-up 16:9 of BYVALY (exact male employee from photo3_BYVALY.jpeg, brown curly astrakhan papakha hat, beige-brown striped vintage shirt) slamming palm confidently onto desk in moody warm headquarters. {STYLE_BASE}",
        "vid_prompt": f"Low-angle medium close-up of BYVALY firmly slapping the table and raising a confident finger while speaking pompously in Russian: 'Не допустим! Переманивать будем обещаниями, комфортом и отсутствием авралов!' Strong comedic gravitas, 1960s film look.",
        "neg_prompt": NEG_BASE + " Note spoken Russian 'Переманивать' cleanly.",
        "credits": 10
    },
    {
        "shot_id": "S02_06", "scene": 2, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "BALBES", "refs": "references/photo1_BALBES.jpeg; characters/BALBES/BALBES_expressions_sheet.png",
        "location": "Секретный штаб конкурирующего банка", "costume": "Чёрный вязаный берет, тельняшка, золотые серьги",
        "camera_angle": "Крупный план (Close-Up)", "camera_movement": "Статичный",
        "actions": "Балбес хитро подмигивает и потирает пальцами жест «денежки/премия».",
        "expressions": "Озорная, лукавая улыбка",
        "dialogue": "Балбес: «Может, ещё премию пообещаем?»",
        "audio": "SFX: короткий игривый звон ксилофона; диалог Балбеса.",
        "img_prompt": f"Close-up 16:9 of BALBES (exact female employee from photo1_BALBES.jpeg, black knit beret, striped telnyashka) grinning slyly and gesturing playfully with fingers in warm-lit retro room. {STYLE_BASE}",
        "vid_prompt": f"Close-up of BALBES smiling mischievously, gesturing playfully with her hand and asking in Russian: 'Может, ещё премию пообещаем?' Warm 1960s film grain, natural joyful comedic expression.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S02_07", "scene": 2, "duration": 8, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY, BALBES, TRUS", "refs": "references/photo3_BYVALY.jpeg; references/photo1_BALBES.jpeg; references/photo2_TRUS.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Утверждённые костюмы троицы с постера",
        "camera_angle": "Средний план на троих (Medium 3-Shot)", "camera_movement": "Лёгкий отъезд камеры на смехе троицы",
        "actions": "Бывалый широко разводит руками, произносит финальную фразу, после чего вся троица синхронно заливается театральным злодейско-комедийным смехом.",
        "expressions": "Злорадное веселье (Трус смеётся чуть нервно)",
        "dialogue": "Бывалый: «Обещать можно всё! Главное — чтобы не успела закрыть год!» [Все трое зловеще смеются]",
        "audio": "Диалог Бывалого + дружный театральный смех троицы; музыка: комический злодейский финал аккордом духовых.",
        "img_prompt": f"Medium 16:9 three-shot of BYVALY (center, papakha), BALBES (left, female, beret and telnyashka), and TRUS (right, beige cap, grey suit) around warm-lit desk, laughing mischievously together. {STYLE_BASE}",
        "vid_prompt": f"Medium 3-shot: BYVALY gestures grandly and speaks in Russian: 'Обещать можно всё! Главное — чтобы не успела закрыть год!' Immediately all three burst into exaggerated, theatrical 1960s comedy villain laughter, shoulders shaking. Warm retro cinema lighting.",
        "neg_prompt": NEG_BASE + " Keep all three distinct faces intact.",
        "credits": 10
    },

    # SCENE 3: ПОХИЩЕНИЕ НИНЫ (01:13 - 01:51, 38s)
    {
        "shot_id": "S03_01", "scene": 3, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; references/photo6_POSTER.jpeg",
        "location": "Светлый коридор офиса БЦК", "costume": "Красная косынка в белый горошек, сине-белое клетчатое платье; в руках большая крафтовая папка",
        "camera_angle": "Средний план (Medium Tracking Shot)", "camera_movement": "Плавный отъезд перед идущей Ниной (слева направо)",
        "actions": "Нина энергично выходит из кабинета в коридор БЦК, крепко прижимая к себе толстую папку «Закрытие года. Счета. РГУ. Электронные каналы» (название усиливается аккуратной графикой).",
        "expressions": "Деловая уверенность, собранность",
        "dialogue": "[Без реплик — выход Нины]",
        "audio": "Музыка: лёгкая ритмичная походка; SFX: уверенный стук каблуков, закрытие офисной двери.",
        "img_prompt": f"Medium 16:9 shot of NINA (exact female employee from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) walking briskly out of a sunlit bank office door into a bright corridor, hugging a thick kraft folder with black binder clip. {STYLE_BASE}",
        "vid_prompt": f"Smooth backward tracking shot following NINA as she walks energetically out of her office down a sunlit bank corridor hugging a thick beige office folder. Natural brisk walk, warm 1960s cinema grading.",
        "neg_prompt": NEG_BASE + " Keep folder blank/minimal for clean post-production Cyrillic label if needed.",
        "credits": 10
    },
    {
        "shot_id": "S03_02", "scene": 3, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY, BALBES, TRUS", "refs": "references/photo3_BYVALY.jpeg; references/photo1_BALBES.jpeg; references/photo2_TRUS.jpeg",
        "location": "Коридор офиса БЦК", "costume": "Комичные «деловые» образы поверх базовых костюмов (пиджаки и галстуки поверх папахи/берета/тельняшки)",
        "camera_angle": "Средний план (Medium 3-Shot), взгляд влево к Нине", "camera_movement": "Лёгкий шаг троицы навстречу камере",
        "actions": "Троица преграждает дорогу в нелепых «деловых» пиджаках поверх фирменных костюмов. Бывалый сладко улыбается и разводит руками.",
        "expressions": "Приторная «деловая» любезность",
        "dialogue": "Бывалый: «Нина! Вы слишком много работаете. У нас в банке всё проще. Никаких закрытий, никаких срочных писем!»",
        "audio": "Музыка: вкрадчивый комедийный джаз; диалог Бывалого.",
        "img_prompt": f"Medium 16:9 shot in bright sunlit BCC corridor of BYVALY (papakha + oversized suit jacket and tie over striped shirt), BALBES (female, black beret + funny business blazer over striped telnyashka), and TRUS (beige cap + grey suit and tie) stepping forward with exaggerated charming smiles. {STYLE_BASE}",
        "vid_prompt": f"Medium shot of the disguised trio stepping smoothly forward in the sunlit bank corridor; BYVALY spreads his hands smoothly and speaks in Russian: 'Нина! Вы слишком много работаете. У нас в банке всё проще. Никаких закрытий, никаких срочных писем!' Comedic 1960s acting.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S03_03", "scene": 3, "duration": 3, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_expressions_sheet.png",
        "location": "Коридор офиса БЦК", "costume": "Красная косынка в горошек, сине-белое платье, крафтовая папка",
        "camera_angle": "Восьмёрка — крупный план (Reverse Close-Up), взгляд вправо", "camera_movement": "Статичный",
        "actions": "Нина останавливается, прижимает папку крепче и с ироничным подозрением вскидывает бровь.",
        "expressions": "Скептическая, умная, настороженная",
        "dialogue": "Нина: «А процессы?»",
        "audio": "Пауза в музыке + короткий щипок контрабаса; диалог Нины.",
        "img_prompt": f"Close-up 16:9 reverse shot of NINA (exact face from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) in bright office corridor, holding folder, raising an eyebrow skeptically while looking right. {STYLE_BASE}",
        "vid_prompt": f"Close-up of NINA halting, hugging her folder tighter, raising one skeptical eyebrow and asking crisply in Russian: 'А процессы?' Natural sharp comedic timing.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S03_04", "scene": 3, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "BALBES", "refs": "references/photo1_BALBES.jpeg",
        "location": "Коридор офиса БЦК", "costume": "Чёрный берет, тельняшка под светлым деловым пиджаком и галстуком",
        "camera_angle": "Средне-крупный план (Medium Close-Up), взгляд влево", "camera_movement": "Статичный",
        "actions": "Балбес беззаботно отмахивается рукой с широкой простодушной улыбкой.",
        "expressions": "Наивная бодрость, хитрая простота",
        "dialogue": "Балбес: «Какие процессы? Главное — переманить вас!»",
        "audio": "Диалог Балбеса; комический звук «пуф/флейта» на слове «процессы».",
        "img_prompt": f"Medium close-up 16:9 of BALBES (exact female employee from photo1_BALBES.jpeg, black knit beret, light retro blazer worn comically over black-and-white telnyashka) in bright office corridor gesturing dismissively with a cheerful grin. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of BALBES waving a hand dismissively with an innocent mischievous grin, speaking in Russian: 'Какие процессы? Главное — переманить вас!' Natural comedic delivery.",
        "neg_prompt": NEG_BASE + " Keep BALBES female matching photo1_BALBES.jpeg.",
        "credits": 10
    },
    {
        "shot_id": "S03_05", "scene": 3, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "TRUS", "refs": "references/photo2_TRUS.jpeg",
        "location": "Коридор офиса БЦК", "costume": "Бежевая кепка, серый пиджак, галстук, папка в руках",
        "camera_angle": "Крупный план (Close-Up), взгляд влево", "camera_movement": "Лёгкий наклон вперёд",
        "actions": "Трус суетливо кивает, вытягивая шею, словно раскрывает главный секрет рая.",
        "expressions": "Угодливая нервная гордость",
        "dialogue": "Трус: «У нас даже письма после шести не приходят!»",
        "audio": "Диалог Труса; лёгкий звон колокольчика.",
        "img_prompt": f"Close-up 16:9 of TRUS (exact male employee from photo2_TRUS.jpeg, beige tweed flat cap, grey jacket and tie) leaning forward earnestly in sunlit office corridor. {STYLE_BASE}",
        "vid_prompt": f"Close-up of TRUS leaning forward eagerly, nodding rapidly and speaking in Russian: 'У нас даже письма после шести не приходят!' Classic nervous comedic style.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S03_06", "scene": 3, "duration": 9, "is_ai_video": True, "is_poc": False,
        "characters": "NINA, BYVALY, BALBES, TRUS", "refs": "references/photo4_NINA.jpeg; references/photo3_BYVALY.jpeg; references/photo1_BALBES.jpeg; references/photo2_TRUS.jpeg",
        "location": "Коридор офиса БЦК", "costume": "Нина в косынке и платье + троица в деловом маскараде",
        "camera_angle": "Средний, затем общий план (Medium-Wide 4-Shot)", "camera_movement": "Динамичное сопровождение фарсового «похищения»",
        "actions": "Нина подозрительно щурится: «Такого банка не существует!», разворачивается уйти, но троица в стиле немой/советской буффонады окружает её с папками, вежливо-комично подхватывает в хороводе (полностью без насилия, как театральный танец) и уводит за угол вместе с папкой годового закрытия.",
        "expressions": "Нина — недоверие и возмущённое удивление; троица — азартная театральная суета",
        "dialogue": "Нина: «Такого банка не существует!»",
        "audio": "Диалог Нины → стремительный комедийный галоп на кларнете и барабанах; SFX: комический свист и быстрые шаги.",
        "img_prompt": f"Medium-wide 16:9 sunlit office corridor shot: NINA (photo4_NINA.jpeg) looking suspiciously at BYVALY, BALBES (female), and TRUS who begin comically circling her with oversized office folders in theatrical 1960s slapstick comedy style. {STYLE_BASE}",
        "vid_prompt": f"Comedic slapstick shot: NINA narrows her eyes and says in Russian 'Такого банка не существует!' then turns to leave; the trio comically tiptoes in a theatrical circle around her waving contracts and playfully whisks her and her folder swiftly around the corridor corner in lighthearted, nonviolent 1960s physical comedy style.",
        "neg_prompt": NEG_BASE + " Strictly lighthearted, theatrical, nonviolent, corporate-safe physical comedy.",
        "credits": 10
    },
    {
        "shot_id": "S03_07", "scene": 3, "duration": 3, "is_ai_video": False, "is_poc": False,
        "characters": "NONE (TITLE CARD)", "refs": "graphics/scene3_alert_card.png",
        "location": "Графическая вставка-молния", "costume": "—",
        "camera_angle": "Фронтальная графика 16:9", "camera_movement": "Резкий газетный вылет и пульсация красной рамки",
        "actions": "На винтажном экране/газетной плашке в стиле 60-х появляется тревожная надпись «НИНА ИСЧЕЗЛА. ЗАКРЫТИЕ ГОДА ПОД УГРОЗОЙ!».",
        "expressions": "—",
        "dialogue": "[Титр: «НИНА ИСЧЕЗЛА. ЗАКРЫТИЕ ГОДА ПОД УГРОЗОЙ!»]",
        "audio": "SFX: громкий оркестровый медный удар «ТА-ДА-ДААМ!» + телетайп.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): 1960s Soviet red-and-cream cinema flash card matching poster typography: НИНА ИСЧЕЗЛА. ЗАКРЫТИЕ ГОДА ПОД УГРОЗОЙ!",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 3s punchy animated vintage alert flash card with subtle film jitter.",
        "neg_prompt": "No AI text; 100% crisp Cyrillic.",
        "credits": 0
    },
    {
        "shot_id": "S03_08", "scene": 3, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "BCC STAFF + 89% HUD", "refs": "references/photo6_POSTER.jpeg; graphics/hud_89_frozen.png",
        "location": "Офис БЦК (опен-спейс)", "costume": "Офисная одежда сотрудников БЦК",
        "camera_angle": "Общий динамичный план (Wide Chaos Shot)", "camera_movement": "Энергичное слежение за паникой в офисе",
        "actions": "В офисе БЦК комедийная паника: сотрудники бегают между кабинетами с бумагами, звонят друг другу. Поверх угла экрана (детерминированно) индикатор закрытия года мигает и зависает на «89%».",
        "expressions": "Комедийная растерянность и аврал",
        "dialogue": "[Индикатор закрытия года зависает на 89%]",
        "audio": "Музыка: суетливое ускорение; SFX: трель офисных телефонов, беготня, стоп-сигнал зависшего прогресс-бара.",
        "img_prompt": f"Wide 16:9 shot of busy Bank CenterCredit office in comedic frenzy: employees hurrying across aisles holding folders and talking frantically into office phones, warm sunlit 1960s cinema color grade. {STYLE_BASE}",
        "vid_prompt": f"Wide dynamic shot of bank employees hurrying comically between desks with folders and ringing phones in harmless office chaos. Warm retro 35mm look. Leave lower-right clear for deterministic 89% frozen progress overlay.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },

    # SCENE 4: ШУРИК УЗНАЁТ О ПРОПАЖЕ (01:51 - 02:29, 38s) — *** PoC SEQUENCE ***
    {
        "shot_id": "S04_01", "scene": 4, "duration": 4, "is_ai_video": True, "is_poc": True,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_turnaround_sheet.png; generated_images/poc_scene4/S04_01_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК (тёплый солнечный свет)", "costume": "Клетчатая рубашка, коричневый шерстяной пиджак, круглые коричневые роговые очки, чёрные наручные часы на правой руке",
        "camera_angle": "Средний план (Medium Shot), 3/4", "camera_movement": "Плавный спокойный dolly-in к столу Шурика",
        "actions": "Шурик спокойно работает за компьютером, проверяет документы с расчётами, затем смотрит на наручные часы и тянется к настольному телефону.",
        "expressions": "Спокойная интеллигентная сосредоточенность, затем лёгкая улыбка (время перерыва)",
        "dialogue": "[Без реплик — спокойная работа и взгляд на часы]",
        "audio": "Музыка: мягкий спокойный джазовый ритм (контраст с паникой Сцены 3); SFX: ровный стук клавиш, тиканье часов, щелчок снятия трубки.",
        "img_prompt": f"Medium 16:9 cinematic shot of SHURIK (exact Kazakh woman from photo5_SHURIK.jpeg, early 40s, tousled golden-brown short wavy hair, large vintage brown horn-rimmed round eyeglasses, cream-red-green plaid collared shirt under warm brown wool-tweed jacket, black leather-strap wristwatch on right wrist) seated calmly at a warm sunlit Bank CenterCredit office desk with a computer monitor (angled softly away), vintage desktop telephone, and dark navy BCC folder. {STYLE_BASE}",
        "vid_prompt": f"Smooth subtle dolly-in on SHURIK (exact woman from photo5_SHURIK.jpeg) working calmly at her sunlit bank desk: she types briefly, checks a paper document, glances down at the black-strap watch on her right wrist, and reaches smoothly for the classic desk telephone handset. Natural human hand movement, warm 1960s Kodak 35mm film aesthetic.",
        "neg_prompt": NEG_BASE + " Never turn SHURIK into a man; preserve exact female face and glasses from photo5_SHURIK.jpeg.",
        "credits": 10
    },
    {
        "shot_id": "S04_01B", "scene": 4, "duration": 3, "is_ai_video": False, "is_poc": True,
        "characters": "NONE (SCREEN INSERT)", "refs": "graphics/scene4_shurik_screen.png",
        "location": "Монитор Шурика — Дирекция сопровождения партнеров", "costume": "—",
        "camera_angle": "Крупный план экрана (Insert — 2.5–3s в PoC)", "camera_movement": "Лёгкий плавный скролл/подсветка зелёных статусов",
        "actions": "На экране отображаются фиктивные банковские статусы: «Дирекция сопровождения партнеров», «Расчёты с партнерами — Сверить», «Платежи и переводы — В срок», «Выдача кредита: Цифровой тенге — Одобрено».",
        "expressions": "—",
        "dialogue": "[Графическая вставка экрана Шурика]",
        "audio": "SFX: мягкий клик мыши и тихий деловой сигнал подтверждения платежа.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Crisp fictional BCC banking UI for Дирекция сопровождения партнеров: Расчёты с партнерами, Платежи и переводы (в срок), Выдача кредита — Цифровой тенге. Zero real client data.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 3s subtle animated banking screen insert with warm glass sheen.",
        "neg_prompt": "Zero real banking data or credentials; 100% readable Cyrillic.",
        "credits": 0
    },
    {
        "shot_id": "S04_02", "scene": 4, "duration": 4, "is_ai_video": True, "is_poc": True,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png; generated_images/poc_scene4/S04_02_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК", "costume": "Клетчатая рубашка, коричневый твидовый пиджак, коричневые очки",
        "camera_angle": "Средне-крупный план (Medium Close-Up), уровень глаз", "camera_movement": "Деликатное статичное кинокадрирование",
        "actions": "Шурик прикладывает телефонную трубку к уху, приветливо улыбается и дружелюбно задаёт вопрос. Затем короткая пауза — в трубке тишина, улыбка слегка гаснет.",
        "expressions": "Приветливое ожидание → лёгкое недоумение",
        "dialogue": "Шурик: «Нина? Пойдём в курилку?» [Тишина]",
        "audio": "SFX: гудки вызова, щелчок соединения; диалог Шурика (тёплый спокойный женский голос); короткая неловкая тишина в линии.",
        "img_prompt": f"Medium close-up 16:9 cinematic shot of SHURIK (exact woman from photo5_SHURIK.jpeg, tousled short golden-brown hair, brown horn-rimmed glasses, plaid shirt, brown wool jacket) holding a classic office telephone handset to her right ear with a relaxed friendly half-smile in a warm sunlit BCC office. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of SHURIK holding the phone handset to her ear, smiling warmly and speaking naturally in Russian: 'Нина? Пойдём в курилку?' Then she pauses listening to silence on the line, her friendly smile gently fading into mild confusion. Accurate Russian lip-sync, natural blinking, 1960s 35mm film aesthetic.",
        "neg_prompt": NEG_BASE + " Handset firmly held with 5 natural fingers; no floating cord.",
        "credits": 10
    },
    {
        "shot_id": "S04_03", "scene": 4, "duration": 7, "is_ai_video": True, "is_poc": True,
        "characters": "SHURIK (+ BYVALY PHONE VOICE)", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png; generated_images/poc_scene4/S04_03_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК", "costume": "Клетчатая рубашка, коричневый пиджак, коричневые очки",
        "camera_angle": "Крупный план (Close-Up), чуть теснее", "camera_movement": "Медленный напряжённый наезд (slow push-in) во время голоса из трубки",
        "actions": "Шурик нахмурившись уточняет в трубку: «Нина, ты где?» Внезапно из трубки раздаётся злорадный голос Бывалого. Шурик замирает, брови поднимаются, глаза расширяются в шоке и возмущении.",
        "expressions": "Озабоченность → резкий комико-драматический шок",
        "dialogue": "Шурик: «Нина, ты где?» — Голос Бывалого (из трубки): «Нина теперь у нас! В другом банке! А вы год не закроете!»",
        "audio": "Диалог Шурика (в полном фильме; в 28-сек PoC может начинаться сразу со звонка/ответа Бывалого) → голос Бывалого через телефонный фильтр (bandpass 300–3400 Гц, лёгкий кряхтящий треск трубки); музыка резко обрывается драматическим аккордом.",
        "img_prompt": f"Tight close-up 16:9 shot of SHURIK (exact woman from photo5_SHURIK.jpeg, tousled short golden-brown hair, brown horn-rimmed glasses, plaid shirt, brown wool jacket) holding telephone handset tight to her ear, frozen in stunned disbelief as she hears shocking news on the line, warm golden side-lighting from office window. {STYLE_BASE}",
        "vid_prompt": f"Slow tense push-in close-up on SHURIK listening intently to the telephone handset. First she asks briefly in Russian 'Нина, ты где?', then freezes as a booming voice comes from the earpiece; her eyebrows lift sharply and her eyes widen in stunned indignation behind her brown glasses, grip tightening on the handset. Natural realistic micro-expressions, 1960s 35mm cinema look.",
        "neg_prompt": NEG_BASE + " Do not show Byvaly in room — his voice comes strictly from telephone audio.",
        "credits": 10
    },
    {
        "shot_id": "S04_04", "scene": 4, "duration": 6, "is_ai_video": True, "is_poc": True,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png; generated_images/poc_scene4/S04_04_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК", "costume": "Клетчатая рубашка, коричневый пиджак; очки снимаются рукой",
        "camera_angle": "Крупный кинематографический план (Tight Close-Up)", "camera_movement": "Медленный, величавый dolly-in прямо на глаза Шурика",
        "actions": "Шурик опускает трубку, затем **медленно и театрально снимает свои коричневые очки** правой рукой, прищуривается и с холодной ироничной серьёзностью произносит реплику.",
        "expressions": "Холодная сосредоточенность, нарастающая стальная решимость",
        "dialogue": "Шурик: «Так… Год не закроем? И в курилку теперь не с кем?»",
        "audio": "SFX: тяжёлый клик положенной телефонной трубки; музыка: низкий напряжённый струнный/гитарный пульс (спагетти-вестерн в стиле Гайдая); диалог Шурика с чёткой интонацией.",
        "img_prompt": f"Dramatic tight close-up 16:9 cinematic shot of SHURIK (exact woman from photo5_SHURIK.jpeg, tousled golden-brown short hair, plaid shirt, brown wool jacket) in the exact motion of slowly removing her large brown horn-rimmed eyeglasses with her right hand, piercing calm intense gaze, warm sunlit retro office background in creamy bokeh. {STYLE_BASE}",
        "vid_prompt": f"Dramatic slow dolly-in close-up of SHURIK slowly and deliberately taking off her brown horn-rimmed glasses with her right hand, holding them lowered while staring intensely ahead and speaking calmly in Russian with dry comedic gravity: 'Так… Год не закроем? И в курилку теперь не с кем?' Crisp natural hand motion, accurate lip-sync, 1960s 35mm Kodak film grain.",
        "neg_prompt": NEG_BASE + " Eyeglasses must not bend, vanish, or duplicate; fingers remain anatomically accurate.",
        "credits": 10
    },
    {
        "shot_id": "S04_05", "scene": 4, "duration": 5, "is_ai_video": True, "is_poc": True,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png; generated_images/poc_scene4/S04_05_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК", "costume": "Клетчатая рубашка, коричневый пиджак, очки в руке",
        "camera_angle": "Экстремальный крупный план (Extreme Close-Up / Tight Choker)", "camera_movement": "Напряжённый 2-секундный наезд на драматической паузе → резкая фиксация на реплике",
        "actions": "2-секундная драматическая пауза: Шурик едва заметно щурит глаза, дыхание замирает. Затем твёрдо, почти шёпотом-приговором произносит: «Это уже личное!»",
        "expressions": "Абсолютная героическая решимость (комедийный пафос)",
        "dialogue": "[Драматическая пауза 2 сек] Шурик: «Это уже личное!»",
        "audio": "Драматическая тишина + нарастающий барабанный/струнный аккорд → диалог Шурика → сразу после фразы ВЗРЫВ героической духовой фанфары!",
        "img_prompt": f"Extreme cinematic close-up 16:9 of SHURIK (exact woman from photo5_SHURIK.jpeg, without glasses on her face, holding glasses rim just visible at bottom edge, tousled golden-brown short hair, plaid collar, brown wool jacket) staring straight ahead with fierce, deadpan comedic determination, golden afternoon sunlight catching her eyes. {STYLE_BASE}",
        "vid_prompt": f"Intense slow push-in close-up of SHURIK holding a silent 2-second dramatic pause with a tiny steel-eyed squint, then delivering the Russian line firmly with deadpan cinematic conviction: 'Это уже личное!' Clean lip-sync, natural blinking, warm 1960s film look.",
        "neg_prompt": NEG_BASE + " Do not put glasses back on face mid-clip; keep identity 100% locked.",
        "credits": 10
    },
    {
        "shot_id": "S04_06", "scene": 4, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; references/photo6_POSTER.jpeg; generated_images/poc_scene4/S04_06_keyframe.png",
        "location": "Кабинет Шурика, офис БЦК", "costume": "Клетчатая рубашка, тёплое коричневое ретро-пальто, очки снова на лице, тёмно-синяя папка БЦК",
        "camera_angle": "Средний динамичный план (Medium Action Shot)", "camera_movement": "Энергичное сопровождение вставания и надевания пальто",
        "actions": "Шурик стремительно встаёт, хватает тёмно-синюю папку «Дирекция сопровождения партнеров», накидывает коричневое пальто, поправляет очки и решительно чеканит команду.",
        "expressions": "Боевая решимость героя приключений",
        "dialogue": "Шурик: «Операция по спасению Нины начинается!» *(В 28-сек PoC — финальный героический кадр с музыкальной фанфарой и переходом)*",
        "audio": "Музыка: героическая советская приключенческая фанфара; SFX: резкий шелест пальто, стук папки, щелчок поправляемых очков.",
        "img_prompt": f"Dynamic medium 16:9 action shot of SHURIK (exact woman from photo5_SHURIK.jpeg) standing up decisively from her bank desk, slipping on her brown wool retro coat, holding dark navy hardcover BCC folder under her arm, right hand adjusting her brown horn-rimmed glasses with heroic poise. {STYLE_BASE}",
        "vid_prompt": f"Energetic medium shot: SHURIK stands up briskly from her desk, grabs her dark navy folder, throws her brown wool coat over her shoulders, adjusts her brown horn-rimmed glasses crisply, and declares in Russian: 'Операция по спасению Нины начинается!' Heroic 1960s adventure comedy energy.",
        "neg_prompt": NEG_BASE + " Keep folder dark navy matching poster.",
        "credits": 10
    },
    {
        "shot_id": "S04_07", "scene": 4, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK (+ BCC STAFF BACKGROUND)", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_turnaround_sheet.png",
        "location": "Солнечный коридор офиса БЦК", "costume": "Коричневое пальто, клетчатая рубашка, очки, кожаная сумка через плечо, синяя папка БЦК",
        "camera_angle": "Нижний героический ракурс (Low-Angle Slow-Motion Tracking)", "camera_movement": "Плавный отъезд перед идущей в замедленной съёмке Шуриком",
        "actions": "Шурик идёт прямо на камеру по коридору БЦК в эффектной замедленной съёмке, полы пальто развиваются, коллеги с восхищением провожают её взглядом. Кинематографический переход whip-pan в горы.",
        "expressions": "Непоколебимый герой приключенческого кино",
        "dialogue": "Голос за кадром: «Ради спасения операционного года… и привычных походов в курилку Шурик отправилась на поиски Нины.»",
        "audio": "Музыка: триумфальная героическая тема; диалог диктора (женский род «отправилась» строго сохранён!); SFX: энергичный whip-pan перехода.",
        "img_prompt": f"Heroic low-angle 16:9 wide shot of SHURIK (exact woman from photo5_SHURIK.jpeg, brown vintage wool coat, plaid shirt, brown eyeglasses, leather shoulder bag, navy folder) striding powerfully down a golden sunlit modern BCC office corridor straight toward the camera while coworkers turn in awe. {STYLE_BASE}",
        "vid_prompt": f"Cinematic slow-motion low-angle backward tracking shot as SHURIK strides heroically toward camera down the sunlit bank corridor, coat tails swaying dramatically, coworkers glancing in admiration. Golden backlight, 1960s 35mm film grain.",
        "neg_prompt": NEG_BASE + " Natural confident walking gait; no floating feet.",
        "credits": 10
    },

    # SCENE 5: СПЕЦОПЕРАЦИЯ: ОСВОБОЖДЕНИЕ (02:29 - 03:34, 65s)
    {
        "shot_id": "S05_01", "scene": 5, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK (DRIVING GAZ-69)", "refs": "references/photo6_POSTER.jpeg; references/photo5_SHURIK.jpeg",
        "location": "Кавказский горный серпантин (как на постере)", "costume": "Шурик в очках и коричневом пальто за рулём ретро-джипа ГАЗ-69",
        "camera_angle": "Динамичный общий план с движения (Dynamic Tracking Wide)", "camera_movement": "Стремительное сопровождение автомобиля по горной дороге",
        "actions": "Оливково-серый советский внедорожник ГАЗ-69 с табличкой «БЦК» (как на постере) лихо закладывает вираж по солнечной горной дороге, поднимая лёгкую пыль.",
        "expressions": "Азартная сосредоточенность за рулём",
        "dialogue": "[Без реплик — драйвовая погоня/путь к штабу]",
        "audio": "Музыка: динамичная советская приключенческая тема погони (140 BPM); SFX: урчание двигателя ГАЗ-69, визг шин на гравии, ветер.",
        "img_prompt": f"Dynamic 16:9 action wide shot of the vintage olive-grey Soviet GAZ-69 jeep from photo6_POSTER.jpeg speeding along a sunlit winding Caucasus mountain dirt road with snow-capped peaks behind, SHURIK visible driving inside, dust trailing behind wheels. {STYLE_BASE}",
        "vid_prompt": f"Fast dynamic tracking shot of the vintage olive Soviet GAZ-69 jeep speeding around a sunny mountain hairpin turn, kicking up light golden dust, pine trees and snowy peaks sweeping past. Classic 1960s adventure comedy chase cinematography.",
        "neg_prompt": NEG_BASE + " Keep jeep authentic vintage GAZ-69, not modern SUV.",
        "credits": 10
    },
    {
        "shot_id": "S05_02", "scene": 5, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY, SHURIK (DOORWAY)", "refs": "references/photo3_BYVALY.jpeg; references/photo5_SHURIK.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Бывалый в папахе и полосатой рубашке; Шурик в пальто и очках",
        "camera_angle": "Средний план (Medium Shot) на Бывалого у стола", "camera_movement": "Резкий комедийный поворот камеры на звук распахнувшейся двери",
        "actions": "Дверь штаба распахивается, на пороге стоит Шурик. Бывалый вскакивает из-за стола в полном изумлении.",
        "expressions": "Шок и возмущение Бывалого",
        "dialogue": "Бывалый: «Вы что здесь делаете?!»",
        "audio": "SFX: резкий стук распахнутой двери, скрип стула; диалог Бывалого.",
        "img_prompt": f"Medium 16:9 shot inside the retro rival bank headquarters: BYVALY (man from photo3_BYVALY.jpeg, curly papakha hat, striped shirt) jumping up from behind the table in startled outrage, pointing toward the doorway. {STYLE_BASE}",
        "vid_prompt": f"Medium shot of BYVALY leaping up from his chair in shocked disbelief, pointing forward and shouting in Russian: 'Вы что здесь делаете?!' Classic expressive 1960s comedy performance.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_03", "scene": 5, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg",
        "location": "Порог секретного штаба конкурентов", "costume": "Коричневое пальто, клетчатая рубашка, очки, тёмно-синяя папка",
        "camera_angle": "Средне-крупный план (Medium Close-Up), контровый свет из двери", "camera_movement": "Статичный",
        "actions": "Шурик невозмутимо поправляет очки и с обезоруживающей интеллигентной невинностью отвечает.",
        "expressions": "Невинная сухая ирония",
        "dialogue": "Шурик: «Я? Я просто по Нину. Мы… в курилку собирались.»",
        "audio": "Диалог Шурика; короткая неловкая пауза с комедийным щипком струны.",
        "img_prompt": f"Medium close-up 16:9 of SHURIK (exact woman from photo5_SHURIK.jpeg, brown wool coat, plaid shirt, brown horn-rimmed glasses, navy folder) standing calmly in the doorway of the rival headquarters, politely adjusting her glasses with innocent deadpan poise. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of SHURIK politely adjusting her glasses and speaking calmly with dry deadpan Russian humor: 'Я? Я просто по Нину. Мы… в курилку собирались.' Natural subtle shrug, authentic 1960s film look.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_04", "scene": 5, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "BALBES", "refs": "references/photo1_BALBES.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Чёрный берет, тельняшка",
        "camera_angle": "Средне-крупный план (Medium Close-Up)", "camera_movement": "Суетливый сдвиг камеры вслед за жестом",
        "actions": "Балбес в панике машет авторучкой в сторону Нины, пытаясь ускорить подписание.",
        "expressions": "Комическая паника и суета",
        "dialogue": "Балбес: «Она всё испортит! Нина, срочно подписывай оффер!»",
        "audio": "Диалог Балбеса; музыка вновь набирает суетливый темп.",
        "img_prompt": f"Medium close-up 16:9 of BALBES (exact female employee from photo1_BALBES.jpeg, black knit beret, black-and-white telnyashka) gesturing frantically with a fountain pen in warm-lit rival headquarters. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of BALBES waving a pen frantically toward off-screen Nina and exclaiming in Russian: 'Она всё испортит! Нина, срочно подписывай оффер!' Expressive comedic panic.",
        "neg_prompt": NEG_BASE + " Keep BALBES female.",
        "credits": 10
    },
    {
        "shot_id": "S05_05", "scene": 5, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "TRUS, NINA (OTS)", "refs": "references/photo2_TRUS.jpeg; references/photo4_NINA.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Трус в кепке и сером пиджаке; Нина в косынке (через плечо)",
        "camera_angle": "Средний план через плечо Нины (OTS)", "camera_movement": "Лёгкий наклон к протянутым бумагам",
        "actions": "Трус подобострастно протягивает Нине пачку документов с печатью, восторженно перечисляя блага.",
        "expressions": "Навязчивое заискивание Труса",
        "dialogue": "Трус: «Высокая зарплата! Новый офис! Никаких отчётов!»",
        "audio": "SFX: шелест пачки бумаг; диалог Труса.",
        "img_prompt": f"Over-the-shoulder 16:9 shot past NINA's red polka-dot headscarf toward TRUS (exact male employee from photo2_TRUS.jpeg, beige flat cap, grey jacket and tie) eagerly thrusting a thick contract document forward with a hopeful smile. {STYLE_BASE}",
        "vid_prompt": f"Over-the-shoulder shot: TRUS eagerly slides and waves a contract document toward NINA while speaking excitedly in Russian: 'Высокая зарплата! Новый офис! Никаких отчётов!' Expressive 1960s comedic gestures.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_06", "scene": 5, "duration": 5, "is_ai_video": False, "is_poc": False,
        "characters": "NINA (HANDS / INSERT)", "refs": "graphics/scene5_fine_print.png",
        "location": "Лист «оффера» конкурирующего банка", "costume": "—",
        "camera_angle": "Макро-план документа (Insert)", "camera_movement": "Драматический зум с лупой на мелкий шрифт внизу страницы",
        "actions": "Камера стремительно приближает сноску мелким шрифтом в самом низу фиктивного договора.",
        "expressions": "—",
        "dialogue": "[Мелкий шрифт: «Обязанность самостоятельно закрывать все операционные процессы, включая годовые, квартальные и внеплановые»]",
        "audio": "SFX: резкий скрипичный диссонанс «ВЖИИИК!» + звук лупы/акцента.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Realistic cream vintage paper offer contract with blurred big header and a crystal-clear dramatic zoomed fine-print footnote in Cyrillic: Обязанность самостоятельно закрывать все операционные процессы, включая годовые, квартальные и внеплановые.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 5s dramatic camera zoom straight into the red-underlined Cyrillic fine print on paper texture.",
        "neg_prompt": "Zero AI text; exact screenplay wording.",
        "credits": 0
    },
    {
        "shot_id": "S05_07", "scene": 5, "duration": 7, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_expressions_sheet.png",
        "location": "Секретный штаб конкурирующего банка", "costume": "Красная косынка в белый горошек, сине-белое клетчатое платье",
        "camera_angle": "Крупный план (Close-Up)", "camera_movement": "Энергичный акцентный толчок камеры при ударе бумаги о стол",
        "actions": "Нина с возмущением отрывает взгляд от договора, бросает листок на стол и обрушивает шквал профессиональных вопросов.",
        "expressions": "Праведное возмущение и проницательность",
        "dialogue": "Нина: «Что?! Так у вас тоже закрытие года?! А счета? Электронные каналы? РГУ? Сверки?»",
        "audio": "SFX: звонкий шлепок договора об стол; резкая тишина злодеев; возмущённый диалог Нины.",
        "img_prompt": f"Close-up 16:9 shot of NINA (exact female employee from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) slamming a paper contract onto the wooden table in righteous comedic indignation inside the rival office. {STYLE_BASE}",
        "vid_prompt": f"Close-up of NINA looking up from the document in fiery indignation, tossing the paper down and firing off in Russian: 'Что?! Так у вас тоже закрытие года?! А счета? Электронные каналы? РГУ? Сверки?' Sharp expressive acting, accurate lip-sync.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_08", "scene": 5, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "BYVALY, BALBES, TRUS", "refs": "references/photo3_BYVALY.jpeg; references/photo1_BALBES.jpeg; references/photo2_TRUS.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Базовые костюмы троицы с постера",
        "camera_angle": "Средний план на троих (Reaction 3-Shot)", "camera_movement": "Статичный комедийный кадр",
        "actions": "Троица неловко замолкает, пряча глаза. Бывалый смущённо поправляет папаху и мямлит оправдание.",
        "expressions": "Пойманные с поличным, смущённые",
        "dialogue": "Бывалый: «Ну… это всё потом…»",
        "audio": "SFX: комическая пауза (стрекотание сверчка / тихий тромбон); смущённый голос Бывалого.",
        "img_prompt": f"Medium 16:9 reaction shot of the three villains frozen in guilty silence: BYVALY awkwardly adjusting his papakha, BALBES (female, beret) looking sheepishly at the ceiling, TRUS (beige cap) shrinking back. {STYLE_BASE}",
        "vid_prompt": f"Comedic reaction 3-shot: total awkward silence as BALBES and TRUS avoid eye contact; BYVALY awkwardly scratches under his papakha and mumbles sheepishly in Russian: 'Ну… это всё потом…' Classic Gaidai timing.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_09", "scene": 5, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Красная косынка в горошек, сине-белое платье",
        "camera_angle": "Средне-крупный план (Medium Close-Up)", "camera_movement": "Решительное движение камеры вверх, когда Нина гордо выпрямляется",
        "actions": "Нина решительно отодвигает чужой договор и с гордостью прижимает к себе свою папку БЦК.",
        "expressions": "Гордость, верность команде",
        "dialogue": "Нина: «Я никуда не пойду! У меня год не закрыт!»",
        "audio": "Диалог Нины; вступает героический подъём музыки.",
        "img_prompt": f"Medium close-up 16:9 of NINA (exact face from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) pushing the rival contract away decisively and hugging her own kraft BCC folder with proud determination. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of NINA decisively pushing the fake offer aside, clutching her kraft folder and declaring proudly in Russian: 'Я никуда не пойду! У меня год не закрыт!' Inspiring 1960s cinema energy.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S05_10", "scene": 5, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK, NINA", "refs": "references/photo5_SHURIK.jpeg; references/photo4_NINA.jpeg",
        "location": "Секретный штаб конкурирующего банка", "costume": "Шурик в пальто и очках + синяя папка; Нина в косынке и платье",
        "camera_angle": "Средний двухплановый кадр (Heroic Two-Shot)", "camera_movement": "Энергичный подъём камеры на вставании Нины",
        "actions": "Шурик эффектно бросает тёмно-синюю папку на стол с цифрами и обращается к Нине. Нина решительно вскакивает — обе срываются к выходу!",
        "expressions": "Боевой командный азарт обеих героинь",
        "dialogue": "Шурик: «Нина, у нас 89%. Остальные 11% ждут тебя!» — Нина: «Тогда спасаем год!»",
        "audio": "SFX: громкий стук папки об стол; диалоги Шурика и Нины (разводятся чистой склейкой или чётким обменом); музыка переходит в галоп побега!",
        "img_prompt": f"Heroic medium 16:9 two-shot: SHURIK (exact woman from photo5_SHURIK.jpeg, brown wool coat, glasses) decisively dropping her dark navy BCC folder onto the table while NINA (exact woman from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) springs up energetically ready for action. {STYLE_BASE}",
        "vid_prompt": f"Dynamic two-shot: SHURIK drops her dark navy folder firmly on the table and says in Russian 'Нина, у нас 89%. Остальные 11% ждут тебя!' NINA jumps up determinedly shouting 'Тогда спасаем год!' and both turn swiftly toward the door. Crisp 1960s adventure pacing.",
        "neg_prompt": NEG_BASE + " Keep both women's exact identities intact.",
        "credits": 10
    },
    {
        "shot_id": "S05_11", "scene": 5, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK, NINA, BYVALY, BALBES, TRUS", "refs": "references/photo6_POSTER.jpeg; references/photo5_SHURIK.jpeg; references/photo4_NINA.jpeg",
        "location": "Солнечная горная дорога (Кавказ)", "costume": "Все 5 героев в костюмах с постера",
        "camera_angle": "Широкий комедийный план погони (Wide Chase Tracking)", "camera_movement": "Быстрый горизонтальный трекинг слева направо",
        "actions": "Комедийная погоня по солнечной горной дороге в духе Гайдая: Шурик и Нина весело бегут вперёд с папками, а за ними вразнобой несутся Трус, Балбес и Бывалый, размахивая папками, резиновыми печатями и разлетающимися листами трудовых договоров!",
        "expressions": "Весёлый азарт у героинь, комичное отчаяние у троицы",
        "dialogue": "[Комедийная погоня — без реплик]",
        "audio": "Музыка: стремительная кавказско-советская тема погони; SFX: топот, шелест разлетающихся бумаг, весёлый свист.",
        "img_prompt": f"Wide 16:9 sunny Caucasus mountain road chase matching photo6_POSTER.jpeg scenery: SHURIK (brown coat, glasses) and NINA (red polka-dot headscarf, blue gingham dress) running left-to-right holding folders while BYVALY (papakha), BALBES (female, beret and telnyashka), and TRUS (beige cap, grey suit) chase comically behind waving folders, rubber stamps, and flying paper contracts. {STYLE_BASE}",
        "vid_prompt": f"Energetic 1960s slapstick chase tracking left-to-right along a sunlit Caucasus mountain road: SHURIK and NINA run briskly ahead while BYVALY, BALBES, and TRUS sprint comically behind waving folders and stamps as loose contract papers flutter in the mountain breeze. Warm vintage film aesthetic.",
        "neg_prompt": NEG_BASE + " Keep running direction strictly left-to-right.",
        "credits": 10
    },
    {
        "shot_id": "S05_12", "scene": 5, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "BALBES (3s) + NINA (3s)", "refs": "references/photo1_BALBES.jpeg; references/photo4_NINA.jpeg",
        "location": "Солнечная горная дорога", "costume": "Балбес в берете и тельняшке; Нина в косынке и клетчатом платье",
        "camera_angle": "Беговой средне-крупный план (Running Tracking Shot)", "camera_movement": "Динамичная съёмка с тележки на бегу",
        "actions": "Первая половина: Балбес на бегу, задыхаясь и размахивая бумагами, кричит вдогонку про премию. Вторая половина (или склейка-перебивка): Нина на бегу оглядывается с лукавой победной улыбкой и отвечает.",
        "expressions": "Балбес — запыхавшийся азарт; Нина — сияющая ироничная победа",
        "dialogue": "Балбес: «Стойте! Мы ещё премию не обсудили!» — Нина: «После закрытия года!»",
        "audio": "Музыка: кульминация погони → резкий переход в офис БЦК; реплики Балбеса и Нины.",
        "img_prompt": f"Dynamic tracking medium shot 16:9 on sunny mountain road of NINA (photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) running energetically and glancing back over her shoulder with a triumphant smile while clutching her kraft folder, blurred chasing trio far behind. {STYLE_BASE}",
        "vid_prompt": f"Dynamic running shot on sunny Caucasus mountain road: NINA runs swiftly left-to-right clutching her folder, glancing back playfully over her shoulder and calling out triumphantly in Russian: 'После закрытия года!' (Note: Balbes' preceding shout 'Стойте! Мы ещё премию не обсудили!' can be cut over the tail of S05_11 chasing close-up or split into S05_12A/B for crisp lip-sync.)",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },

    # SCENE 6: ГОД ЗАКРЫТ. НИНА СПАСЕНА (03:34 - 04:23, 49s)
    {
        "shot_id": "S06_01", "scene": 6, "duration": 8, "is_ai_video": True, "is_poc": False,
        "characters": "NINA, SHURIK, BCC TEAM", "refs": "references/photo4_NINA.jpeg; references/photo5_SHURIK.jpeg",
        "location": "Офис БЦК (рабочая зона обеих дирекций)", "costume": "Нина в косынке и платье; Шурик в клетчатой рубашке и пиджаке",
        "camera_angle": "Динамичный общий, затем средний план за рабочим местом", "camera_movement": "Энергичный облёт вокруг Нины за компьютером и Шурика рядом",
        "actions": "Шурик и Нина триумфально возвращаются в офис БЦК. Нина садится за компьютер, Шурик встаёт рядом с папкой, сотрудники обеих дирекций вдохновенно включаются в финальный рывок.",
        "expressions": "Боевой профессиональный драйв, командное единство",
        "dialogue": "[Без реплик — драматический монтаж финальной работы]",
        "audio": "Музыка: драматическая нарастающая музыка (крещендо ударных и струнных); SFX: стремительный стук клавиш, звонки, штампы.",
        "img_prompt": f"Energetic 16:9 medium-wide shot inside warm sunlit Bank CenterCredit office: NINA (photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) seated typing intensely at her computer while SHURIK (photo5_SHURIK.jpeg, glasses, plaid shirt, brown jacket) stands beside her pointing at the navy folder; coworkers from both directorates working briskly in the background. {STYLE_BASE}",
        "vid_prompt": f"Dynamic orbiting medium shot in sunlit BCC office as NINA types rapidly at her workstation and SHURIK leans in beside her reviewing reports together, colleagues actively typing and passing folders around them. High-energy 1960s cinema teamwork montage.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S06_02", "scene": 6, "duration": 10, "is_ai_video": False, "is_poc": False,
        "characters": "NONE (BANKING DASHBOARD MONTAGE)", "refs": "graphics/scene6_processes_montage.mp4",
        "location": "Банковские системы БЦК (детерминированный экран)", "costume": "—",
        "camera_angle": "Фронтальная кинематографическая графика 16:9", "camera_movement": "Ритмичная смена карточек и зелёных галочек в такт музыке",
        "actions": "Динамичный монтаж всех 8 процессов (Обработка счетов, Сверка реестров, Проверка электронных каналов, Завершение операций с РГУ, Расчёты с партнерами, Закрытие дебиторской задолженности, Формирование отчётов, Подтверждение показателей KPI) и последовательное появление статусов: «Обработка счетов — 100%», «Электронные каналы — 100%», «РГУ — 100%», «Расчёты с партнерами — завершены», «Операционные процессы — завершены».",
        "expressions": "—",
        "dialogue": "[Чёткие экранные статусы закрытия года]",
        "audio": "Музыка: нарастающий ритм; SFX: быстрые чёткие «ДИН! ДИН! ДИН!» на каждом закрытом статусе 100%.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Crisp stylized BCC retro-modern operational closing console displaying all 8 screenplay workflow items and ticking sequentially to green 100% / завершены statuses.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 10s high-tempo kinetic dashboard animation synced to orchestral crescendo, zero real customer data.",
        "neg_prompt": "Zero AI-generated Cyrillic text; 100% authentic screenplay terminology.",
        "credits": 0
    },
    {
        "shot_id": "S06_03", "scene": 6, "duration": 7, "is_ai_video": False, "is_poc": False,
        "characters": "NONE (PROGRESS 89%->100%)", "refs": "graphics/scene6_progress_100.mp4",
        "location": "Главный индикатор годового закрытия БЦК", "costume": "—",
        "camera_angle": "Крупный фронтальный экран 16:9", "camera_movement": "Драматический наезд на финальную цифру 100%",
        "actions": "Индикатор годового закрытия стремительно растёт с микро-паузой напряжения на 99%: **89%… 95%… 99%… 100%!** Золотая вспышка завершения.",
        "expressions": "—",
        "dialogue": "[Индикатор: 89% → 95% → 99% → 100%!]",
        "audio": "SFX: ускоряющееся тиканье → короткий вдох тишины на 99% → ТОРЖЕСТВЕННЫЙ ПОБЕДНЫЙ СИГНАЛ и фанфара на 100%!",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Hero full-screen animated year-end closing gauge climbing 89% -> 95% -> 99% (dramatic beat) -> 100%! ГОД ЗАКРЫТ! with warm golden celebration glow.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 7s hero progress counter animation 89% -> 95% -> 99% -> 100% synchronized with triumphant chime.",
        "neg_prompt": "Zero AI text distortion.",
        "credits": 0
    },
    {
        "shot_id": "S06_04", "scene": 6, "duration": 7, "is_ai_video": True, "is_poc": False,
        "characters": "NINA, SHURIK, BCC TEAM", "refs": "references/photo4_NINA.jpeg; references/photo5_SHURIK.jpeg",
        "location": "Офис БЦК", "costume": "Нина, Шурик и коллектив офиса",
        "camera_angle": "Широкий радостный план (Wide Celebration)", "camera_movement": "Плавный торжественный наезд",
        "actions": "Все сотрудники радостно вскидывают руки, улыбаются и горячо аплодируют; Нина и Шурик обмениваются победной улыбкой.",
        "expressions": "Искренняя радость, триумф, облегчение",
        "dialogue": "[Бурные аплодисменты и радостные возгласы команды]",
        "audio": "Музыка: радостный победный аккорд; SFX: живые дружные аплодисменты и возгласы «Ура!».",
        "img_prompt": f"Wide 16:9 joyful shot in sunlit Bank CenterCredit office: all employees standing up cheering and applauding happily around NINA (photo4_NINA.jpeg, beaming) and SHURIK (photo5_SHURIK.jpeg, smiling warmly), festive garlands sparkling. {STYLE_BASE}",
        "vid_prompt": f"Joyful wide shot in sunlit BCC office as all employees clap, cheer, and celebrate warmly around smiling NINA and SHURIK. Natural human applause and warm celebratory energy, 1960s Kodak film look.",
        "neg_prompt": NEG_BASE + " Natural hands clapping without extra fingers.",
        "credits": 10
    },
    {
        "shot_id": "S06_05", "scene": 6, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png",
        "location": "Офис БЦК", "costume": "Клетчатая рубашка, коричневый пиджак, коричневые очки",
        "camera_angle": "Средне-крупный план (Medium Close-Up), взгляд на Нину", "camera_movement": "Статичный",
        "actions": "Шурик с глубоким облегчением выдыхает, поправляет очки и с робкой надеждой спрашивает Нину.",
        "expressions": "Тёплое облегчение и надежда",
        "dialogue": "Шурик: «Ну что, Нина… теперь в курилку?»",
        "audio": "Фон офисной радости мягко притихает; диалог Шурика.",
        "img_prompt": f"Medium close-up 16:9 of SHURIK (exact woman from photo5_SHURIK.jpeg, tousled short golden-brown hair, brown horn-rimmed glasses, plaid shirt, brown jacket) exhaling in relief with a warm hopeful smile looking toward Nina in sunlit BCC office. {STYLE_BASE}",
        "vid_prompt": f"Medium close-up of SHURIK relaxing her shoulders with a gentle hopeful smile, speaking softly in Russian: 'Ну что, Нина… теперь в курилку?' Natural comedic charm.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S06_06", "scene": 6, "duration": 5, "is_ai_video": True, "is_poc": False,
        "characters": "NINA", "refs": "references/photo4_NINA.jpeg; characters/NINA/NINA_expressions_sheet.png",
        "location": "Офис БЦК", "costume": "Красная косынка в белый горошек, сине-белое платье",
        "camera_angle": "Восьмёрка — крупный план (Reverse Close-Up)", "camera_movement": "Статичный",
        "actions": "Нина с очаровательной, но абсолютно непреклонной улыбкой постукивает пальцем по новой папке.",
        "expressions": "Лукавая, добродушно-строгая улыбка руководителя",
        "dialogue": "Нина: «Шурик, сначала контрольная сверка.»",
        "audio": "Диалог Нины; короткий звонкий щелчок папки.",
        "img_prompt": f"Reverse close-up 16:9 of NINA (exact woman from photo4_NINA.jpeg, red polka-dot headscarf, blue gingham dress) giving a charming, playful yet firm smile while tapping a folder in sunlit BCC office. {STYLE_BASE}",
        "vid_prompt": f"Close-up of NINA smiling warmly yet decisively, tapping her folder once and saying in Russian: 'Шурик, сначала контрольная сверка.' Crisp comedic timing.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S06_07", "scene": 6, "duration": 7, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK", "refs": "references/photo5_SHURIK.jpeg; characters/SHURIK/SHURIK_expressions_sheet.png",
        "location": "Офис БЦК", "costume": "Клетчатая рубашка, коричневый пиджак, очки",
        "camera_angle": "Крупный план (Close-Up — слом четвёртой стены)", "camera_movement": "Лёгкий комедийный акцентный наезд при повороте в камеру",
        "actions": "Улыбка Шурика медленно сползает; она плавно поворачивает голову прямо в объектив камеры, чуть вздыхает и с неподражаемой самоиронией произносит финальную шутку сцены.",
        "expressions": "Комедийное смирение (классический взгляд в камеру в духе Гайдая)",
        "dialogue": "Шурик: «Я так и знала…»",
        "audio": "Диалог Шурика (женский род «знала» строго сохранён!) + комический «уа-уааа» аккорд духовых / пиццикато.",
        "img_prompt": f"Close-up 16:9 of SHURIK (exact woman from photo5_SHURIK.jpeg, tousled short golden-brown hair, brown horn-rimmed glasses, plaid shirt, brown jacket) turning straight toward the camera lens with a deadpan resigned half-smile in sunlit BCC office. {STYLE_BASE}",
        "vid_prompt": f"Classic comedy fourth-wall break close-up: SHURIK's hopeful smile drops gently as she slowly turns her head directly to look into the camera lens, giving a tiny resigned shrug and sighing in Russian: 'Я так и знала…' Golden 1960s film texture.",
        "neg_prompt": NEG_BASE + " Preserve exact feminine Russian line 'Я так и знала…'.",
        "credits": 10
    },

    # SCENE 7: ФИНАЛ (04:23 - 04:48, 25s)
    {
        "shot_id": "S07_01", "scene": 7, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "NINA, SHURIK, BYVALY, BALBES, TRUS", "refs": "references/photo6_POSTER.jpeg; references/photo4_NINA.jpeg; references/photo5_SHURIK.jpeg",
        "location": "Празднично украшенный новогодний офис БЦК (ёлка, гирлянды, огни)", "costume": "Все 5 героев в своих фирменных образах; троица с весёлыми наклейками/папками БЦК помогает закрывать задачи",
        "camera_angle": "Широкий праздничный план (Warm Festive Group Shot)", "camera_movement": "Плавный торжественный наезд на Нину в центре",
        "actions": "Все пять героев вместе в сияющем новогоднем офисе БЦК: Трус, Балбес и Бывалый перевоспитались и дружно ставят штампы на отчёты. Нина радостно обращается к коллегам.",
        "expressions": "Всеобщее праздничное тепло и гордость",
        "dialogue": "Нина: «Ну что, коллеги, год закрыт!»",
        "audio": "Музыка: тёплая новогодняя советская ретро-мелодия; диалог Нины; звон праздничных бокалов/кружек.",
        "img_prompt": f"Warm festive 16:9 group shot inside a Christmas-decorated Bank CenterCredit office with glowing New Year tree and golden fairy lights. Center: NINA (photo4_NINA.jpeg, beaming) and SHURIK (photo5_SHURIK.jpeg); beside them BYVALY (papakha), BALBES (female, beret/telnyashka), and TRUS (beige cap/grey suit) cheerfully helping stamp office folders. {STYLE_BASE}",
        "vid_prompt": f"Warm celebratory group shot in New Year decorated BCC office: BYVALY, BALBES, and TRUS happily help tidy folders in the background while center NINA beams joyfully and announces in Russian: 'Ну что, коллеги, год закрыт!' Golden holiday sparkle, 1960s cinema warmth.",
        "neg_prompt": NEG_BASE + " Preserve all 5 exact employee faces and costumes.",
        "credits": 10
    },
    {
        "shot_id": "S07_02", "scene": 7, "duration": 9, "is_ai_video": True, "is_poc": False,
        "characters": "SHURIK + ALL HEROES", "refs": "references/photo5_SHURIK.jpeg; references/photo4_NINA.jpeg",
        "location": "Праздничный офис БЦК", "costume": "Все 5 героев и сотрудники БЦК",
        "camera_angle": "Средний план Шурика, переходящий в плавную панораму на улыбающуюся команду", "camera_movement": "Плавная тёплая панорама слева направо",
        "actions": "Шурик с доброй шутливой улыбкой задаёт свой коронный вопрос; команда дружно смеётся и поздравляет друг друга под финальный голос диктора.",
        "expressions": "Счастье, командное единство, новогоднее настроение",
        "dialogue": "Шурик: «А теперь можно спокойно сходить в курилку?» — Голос за кадром: «Благодаря профессионализму команды ни один счёт не остался необработанным, ни один процесс — незавершённым, а Нина не перешла в другой банк!»",
        "audio": "Диалог Шурика → лёгкий смех команды → тёплый торжественный голос за кадром на фоне праздничной музыки.",
        "img_prompt": f"Warm festive 16:9 medium shot of SHURIK (photo5_SHURIK.jpeg) grinning warmly beside NINA and cheerful BCC colleagues under glowing New Year tree lights and golden garlands. {STYLE_BASE}",
        "vid_prompt": f"Warm medium shot of SHURIK asking cheerfully in Russian: 'А теперь можно спокойно сходить в курилку?' Then camera glides softly across NINA and the whole joyful BCC team smiling, laughing, and celebrating under twinkling New Year lights. Warm 1960s festive film grain.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S07_03", "scene": 7, "duration": 4, "is_ai_video": True, "is_poc": False,
        "characters": "TRUS (BYVALY & BALBES IN BG)", "refs": "references/photo2_TRUS.jpeg",
        "location": "Праздничный офис БЦК", "costume": "Бежевая кепка, серый пиджак, галстук",
        "camera_angle": "Крупный «заговорщический» план (Sneaky Close-Up)", "camera_movement": "Лёгкий наклон к уху соседа",
        "actions": "Трус оглядывается, прикрывает рот ладонью и хитро шепчет Бывалому и Балбесу новую идею.",
        "expressions": "Лукаво-трусливый заговорщический шёпот",
        "dialogue": "Трус (шёпотом): «А может, в следующем году попробуем переманить бухгалтерию?»",
        "audio": "Музыка на секунду затихает на комическом пиццикато; шёпот Труса.",
        "img_prompt": f"Close-up 16:9 of TRUS (exact male employee from photo2_TRUS.jpeg, beige flat cap, grey jacket and tie) cupping a hand beside his mouth whispering mischievously sideways at the BCC New Year office party, holiday lights glowing behind. {STYLE_BASE}",
        "vid_prompt": f"Close-up of TRUS glancing around slyly, cupping his hand near his mouth and whispering mischievously in Russian: 'А может, в следующем году попробуем переманить бухгалтерию?' Expressive comedic eyes.",
        "neg_prompt": NEG_BASE,
        "credits": 10
    },
    {
        "shot_id": "S07_04", "scene": 7, "duration": 6, "is_ai_video": True, "is_poc": False,
        "characters": "NINA, SHURIK, BYVALY, BALBES, TRUS, TEAM", "refs": "references/photo4_NINA.jpeg; references/photo5_SHURIK.jpeg; references/photo6_POSTER.jpeg",
        "location": "Праздничный новогодний офис БЦК", "costume": "Все 5 героев в фирменных образах",
        "camera_angle": "Широкий финальный праздничный план (Wide Festive Dance)", "camera_movement": "Радостный плавный отъезд камеры на танцах",
        "actions": "Нина грозно-шутливо поднимает толстую папку с отчётами — троица в весёлой панике бросается врассыпную; затем все хохочут, звучит зажигательный советский ретро-твист и начинаются всеобщие новогодние танцы!",
        "expressions": "Взрыв смеха, безудержное новогоднее веселье",
        "dialogue": "[Дружный смех, праздничные танцы под ретро-твист]",
        "audio": "SFX: комический свист убегающей троицы, весёлый хохот; музыка: яркий праздничный советский новогодний твист на полную громкость!",
        "img_prompt": f"Wide joyful 16:9 New Year party finale in decorated BCC office: NINA (photo4_NINA.jpeg) playfully raising her thick kraft report folder as BYVALY, BALBES, and TRUS scatter in comical mock panic while SHURIK (photo5_SHURIK.jpeg) and colleagues laugh and start joyful 1960s retro twist dancing under sparkling holiday lights. {STYLE_BASE}",
        "vid_prompt": f"Festive comedic finale: NINA playfully brandishes her thick report folder, the trio scatters comically for two seconds, then everyone bursts into laughter and energetic joyful 1960s retro twist dancing in the Christmas-lit BCC office. Warm golden celebratory cinema grading.",
        "neg_prompt": NEG_BASE + " Strictly playful corporate celebration.",
        "credits": 10
    },

    # BLOCK 8: ФИНАЛЬНЫЕ ТИТРЫ (04:48 - 04:58, 10s)
    {
        "shot_id": "S08_01", "scene": 8, "duration": 10, "is_ai_video": False, "is_poc": False,
        "characters": "NONE (CLOSING TITLES)", "refs": "references/photo6_POSTER.jpeg; graphics/closing_titles.mp4",
        "location": "Финальные титры в стиле советского кинопостера 60-х", "costume": "—",
        "camera_angle": "Фронтальная типографика 16:9", "camera_movement": "Плавная смена праздничных слайдов-титров / киноскролл в ритм музыки",
        "actions": "Чёткие праздничные титры в стилистике постера: «БЦК — 2026 / ОПЕРАЦИЯ ВЫПОЛНЕНА! ГОД ЗАКРЫТ! / Счета обработаны. Процессы завершены. Партнеры довольны. KPI выполнены. Нина спасена. Курилка снова работает в штатном режиме! / В новом году нас не переманить, не похитить и не остановить! ПОТОМУ ЧТО ОПЕРАЦИОННЫЕ — ЭТО СИЛА! / С Новым 2027 годом! / Дирекция операционных процессов • Дирекция сопровождения партнеров • Банк ЦентрКредит».",
        "expressions": "—",
        "dialogue": "[Финальные титры — полный текст из сценария]",
        "audio": "Музыка: финальный торжественный новогодний аккорд советского оркестра + салют/хлопушка.",
        "img_prompt": "DETERMINISTIC GRAPHIC (Python/Pillow + FFmpeg): Festive 1960s Soviet cinema closing title cards matching photo6_POSTER.jpeg warm cream-red-navy palette, preserving every single line of the screenplay's closing credits.",
        "vid_prompt": "DETERMINISTIC POST-PRODUCTION: 10s crisp 1080p 24fps animated closing titles with subtle snow/sparkle and warm fade to black.",
        "neg_prompt": "Zero typos, zero AI-rendered text.",
        "credits": 0
    }
]

def fmt_tc(sec: int) -> str:
    m, s = divmod(sec, 60)
    return f"{m:02d}:{s:02d}"

t = 0
for sh in SHOTS:
    sh["start_sec"] = t
    sh["end_sec"] = t + sh["duration"]
    sh["timecode"] = f"{fmt_tc(sh['start_sec'])}–{fmt_tc(sh['end_sec'])}"
    t += sh["duration"]

total_dur = t
total_shots = len(SHOTS)
ai_clips = sum(1 for s in SHOTS if s["is_ai_video"])
gfx_shots = total_shots - ai_clips
poc_shots = [s for s in SHOTS if s["is_poc"]]
poc_dur = sum(s["duration"] for s in poc_shots)
poc_ai_clips = sum(1 for s in poc_shots if s["is_ai_video"])
base_credits = sum(s["credits"] for s in SHOTS)
poc_base_credits = sum(s["credits"] for s in poc_shots)

assert total_dur <= 300, f"Exceeded 300s! Got {total_dur}s"

# 1. Save JSON
(ROOT / "storyboard" / "storyboard_data.json").write_text(
    json.dumps({
        "summary": {
            "total_duration_sec": total_dur,
            "total_shots": total_shots,
            "ai_video_clips": ai_clips,
            "deterministic_graphic_shots": gfx_shots,
            "poc_duration_sec": poc_dur,
            "poc_shots": len(poc_shots),
            "poc_ai_clips": poc_ai_clips,
            "base_video_credits_veo_lite": base_credits,
            "poc_base_video_credits_veo_lite": poc_base_credits,
        },
        "shots": SHOTS
    }, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

# 2. Save SHOT_LIST.csv
csv_fields = [
    "shot_id", "scene", "start_sec", "end_sec", "timecode", "duration",
    "is_ai_video", "is_poc", "characters", "refs", "location", "costume",
    "camera_angle", "camera_movement", "actions", "expressions",
    "dialogue", "audio", "img_prompt", "vid_prompt", "neg_prompt", "credits"
]
with open(ROOT / "SHOT_LIST.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=csv_fields)
    w.writeheader()
    for sh in SHOTS:
        w.writerow({k: sh[k] for k in csv_fields})

# 3. Save STORYBOARD.md
scene_names = {
    0: "Блок 0. Открывающие титры (Корпоративный постер)",
    1: "Сцена 1. Год на горизонте",
    2: "Сцена 2. Конкуренты выходят на охоту",
    3: "Сцена 3. Похищение Нины",
    4: "Сцена 4. Шурик узнаёт о пропаже (БАЗА ДЛЯ PoC)",
    5: "Сцена 5. Спецоперация: освобождение",
    6: "Сцена 6. Год закрыт. Нина спасена",
    7: "Сцена 7. Финал",
    8: "Блок 8. Финальные титры",
}

md_lines = [
    "# STORYBOARD — ПОКАДРОВАЯ РАСКАДРОВКА ФИЛЬМА",
    "",
    "**Фильм:** «Кавказская пленница — Операция: закрытие года» (БЦК — 2026)  ",
    f"**Общий хронометраж:** {total_dur} сек ({fmt_tc(total_dur)}, лимит ≤ 300 сек)  ",
    f"**Всего монтажных кадров:** {total_shots} (в целевом коридоре 40–55)  ",
    f"**Самостоятельных AI-видеоклипов:** {ai_clips} (в целевом коридоре 30–45)  ",
    f"**Детерминированных графических/титровых кадров:** {gfx_shots} (0 видеокредитов, 100% точная кириллица)  ",
    f"**Proof of Concept (Сцена 4, кадры `S04_01`–`S04_05` + героический переход):** {len(poc_shots)} кадров ({poc_ai_clips} AI-клипов + 1 экранный интерфейс + героическая отбивка), хронометраж PoC-монтажа **27.5 сек** (строго в коридоре 24–30 сек; исходная длина тех же кадров в полном фильме — {poc_dur} сек).  ",
    "",
    "---",
    "",
    "## Сводная таблица таймлайна",
    "",
    "| Shot ID | Сцена | Таймкод | Длит. | Тип | PoC | Персонажи | Реплика / Суть | Кредиты (база) |",
    "| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- | :---: |"
]
for sh in SHOTS:
    kind = "AI-видео" if sh["is_ai_video"] else "Графика"
    poc_tag = "ДА" if sh["is_poc"] else "—"
    dlg = sh["dialogue"].replace("|", "/")
    md_lines.append(
        f"| `{sh['shot_id']}` | {sh['scene']} | `{sh['timecode']}` | {sh['duration']} с | {kind} | {poc_tag} | {sh['characters']} | {dlg} | {sh['credits']} |"
    )

md_lines.append("")
md_lines.append("---")

cur_scene = None
for sh in SHOTS:
    if sh["scene"] != cur_scene:
        cur_scene = sh["scene"]
        md_lines.append("")
        md_lines.append(f"## {scene_names[cur_scene]}")
        md_lines.append("")
    poc_badge = " **[PoC MILESTONE]**" if sh["is_poc"] else ""
    md_lines.extend([
        f"### `{sh['shot_id']}` ({sh['timecode']}, {sh['duration']} сек){poc_badge}",
        f"- **Сцена:** {sh['scene']} | **Тип:** {'AI-видеоклип (Veo 3.1 Lite)' if sh['is_ai_video'] else 'Детерминированная графика (постпродакшн)'}",
        f"- **Персонажи:** {sh['characters']}",
        f"- **Файлы референсов:** `{sh['refs']}`",
        f"- **Локация:** {sh['location']}",
        f"- **Костюм и реквизит:** {sh['costume']}",
        f"- **Ракурс камеры:** {sh['camera_angle']}",
        f"- **Движение камеры:** {sh['camera_movement']}",
        f"- **Действия персонажей:** {sh['actions']}",
        f"- **Мимика / эмоции:** {sh['expressions']}",
        f"- **Точная русская реплика:** {sh['dialogue']}",
        f"- **Музыка и SFX:** {sh['audio']}",
        f"- **Промпт для ключевого кадра (Nano Banana Pro / Image):** `{sh['img_prompt']}`",
        f"- **Промпт для видео (Veo 3.1 Lite / Постпродакшн):** `{sh['vid_prompt']}`",
        f"- **Негативные ограничения (Visual Constraints):** `{sh['neg_prompt']}`",
        f"- **Оценка стоимости генерации (базовая):** {sh['credits']} кредитов Flow (Veo 3.1 Lite; без учёта буфера перегенераций)",
        ""
    ])

(ROOT / "STORYBOARD.md").write_text("\n".join(md_lines), encoding="utf-8")

print(f"OK! Total duration: {total_dur}s ({fmt_tc(total_dur)}), Shots: {total_shots}, AI clips: {ai_clips}, Gfx: {gfx_shots}, PoC: {poc_dur}s ({poc_ai_clips} AI clips)")
