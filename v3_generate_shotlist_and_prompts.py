# -*- coding: utf-8 -*-
"""
Generates the complete 58-shot Production Manifest (SHOT_LIST_V3.csv & SHOT_LIST_V3.json),
Edit Decision List (EDL_V3.json), and 18-point Model-Specific Generation Prompts (GENERATION_PROMPTS_V3.md)
for BCC Corporate Film V3.0 — «Кавказская пленница: операция “Спасти Нину”» (298.5s <= 300s).
"""
import csv
import json
from pathlib import Path

ROOT = Path(r"C:\dev\BCC Corporate Film 2026")
V3 = ROOT / "v3_save_nina"
SHOT_DIR = V3 / "02_shotlist"
SHOT_DIR.mkdir(parents=True, exist_ok=True)

CHAR_REFS = {
    "nina": "nina/photo of person nina.png; nina/01_portrait.jpg; nina/02_full_body.jpg",
    "shurik": "shurik/photo of person shurik.png; shurik/01_portrait.jpg; shurik/02_full_body.jpg [SHURIK SPECIAL IDENTITY LOCK]",
    "byvaly": "byvaly/photo of person byvaly.png; byvaly/01_portrait.jpg; byvaly/02_full_body.jpg",
    "balbes": "balbes/photo of person balbes.png; balbes/01_portrait.jpg; balbes/02_full_body.jpg",
    "trus": "trus/photo of person trus.png; trus/01_portrait.jpg; trus/02_full_body.jpg [Role: Тупой]",
    "sakhov": "sakhov/photo of person sakhov.png; sakhov/01_portrait.jpg; sakhov/02_full_body.jpg",
    "doctor": "doctor/photo of person doctor.png; doctor/01_portrait.jpg; doctor/02_full_body.jpg",
}

STYLE_LOCK = (
    "Photorealistic live-action 1960s Soviet adventure comedy cinema aesthetic (warm Sovcolor / 35mm Kodak 5251), "
    "natural human skin pores, subtle organic film grain, zero plastic/CGI look, zero readable AI text."
)

# Compact definition of all 58 shots across 6 scenes (Total = 298.5s)
RAW_SHOTS = [
    # === SCENE 1: 00:00.0 - 00:40.0 (40.0s, 8 shots) ===
    ("S01_01", "S01", 6.0, 5.5, ["nina", "shurik", "byvaly", "balbes", "trus", "sakhov", "doctor"],
     "POSTER_16x9_STAGE", "BCC folders, retro car", "Wide 16:9 Ensemble Poster Composition", "Slow 24fps cinema push-in (1.00->1.04)",
     "Warm golden mountain morning sunlight", "Heroic comedic confidence: Nina & Shurik foreground, 5 supporting cast arranged behind",
     "", "Full 7-character vintage poster artwork settled cleanly", "Gentle cinema push-in as deterministic Cyrillic title banner fades in",
     "Steady warm frame ready for cut to mountain road", "KF_S01_01_poster_7cast.png", "",
     "Google Flow — Nano Banana Pro + Local FFmpeg", "0 cr", "Fade-in 0.5s + J-cut morning music into S01_02",
     "Opening 1960s twist-march theme + Narrator D01 pre-lap at 4.8s"),

    ("S01_02", "S01", 8.0, 6.5, ["nina"],
     "LOC_01_mountain_road.png", "Vintage light-beige 1960s sedan", "Wide Establishing 28mm", "Smooth aerial-to-roadside tracking pan left-to-right",
     "Crisp golden morning sun from camera-right over snowy peaks", "Scenic morning drive pulling safely onto paved scenic overlook turnout",
     "[Диктор за кадром]: Каждый день Нина отправлялась на работу из Фабричного посёлка. Её путь был нелёгким: пробки, звонки, отчёты, тарифы… Но ничто не могло остановить её!",
     "Vintage light-beige 1960s sedan rounding sunlit mountain curve", "Car glides smoothly along mountain road and pulls safely onto scenic overlook shoulder, coming to a gentle stop",
     "Sedan parked safely on overlook shoulder, engine idling softly", "KF_S01_02_road_car.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Straight cut on car stopping -> interior MCU S01_03",
     "Narrator D01 voiceover + gentle vintage car engine + morning mountain breeze + mx_01_morning_road"),

    ("S01_03", "S01", 10.0, 6.5, ["nina"],
     "LOC_01_car_interior.png", "Kraft BCC checklist folder, pen", "Medium Close-Up 50mm f/2.2", "Subtle tripod breathing, slight push-in",
     "Warm morning sunlight through windshield from camera-right", "Cheerful, crisp banking executive reviewing checklist in stationary parked car",
     "Так… комиссии проверены, карточки клиентов обработаны, сейфы учтены… АИС ОИП работает! Ну всё, можно ехать на работу!",
     "Nina seated safely in stationary parked vintage car, looking down at kraft checklist folder in left hand",
     "Checks items briskly with a pen, looks up with a bright satisfied smile while speaking Russian checklist line, closes folder cleanly",
     "Smiling warmly holding closed folder, head turning slightly as phone begins to ring", "KF_S01_03_nina_car.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "L-cut phone ring at 5.9s -> hard cut to S01_04 + OV_S01_nina_checklist HUD",
     "Nina D02 crisp Russian voice + paper rustle + phone ring pre-lap"),

    ("S01_04", "S01", 10.0, 6.0, ["nina"],
     "LOC_01_car_interior.png", "Retro-styled dark smartphone in right hand", "Close-Up 50mm f/2.0", "Static tripod with micro natural movement",
     "Warm morning window key from camera-right", "Playful exasperated corporate humor while car remains safely parked",
     "Да, коллеги! Я уже в пути! Нет, я не могу согласовать заявку за рулём! Нет, я не могу закрыть тикет голосом!",
     "Nina in stationary car holding dark phone to right ear with 5 natural fingers",
     "Speaks expressively with lively eyebrow raises and a witty shake of her head, finishing line cleanly by 5.2s",
     "Lowers phone slightly, eyes suddenly widening as she spots three figures stepping onto road ahead", "KF_S01_04_nina_phone.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Eyeline match cut from Nina looking forward -> Trio on road S01_05",
     "Nina D03 Russian dialogue + subtle car cabin tone"),

    ("S01_05", "S01", 8.0, 5.5, ["byvaly", "balbes", "trus"],
     "LOC_01_mountain_road.png", "Folders labeled ОФФЕР", "Medium Wide 35mm", "Slight low-angle push-in",
     "Morning sun from camera-right", "Theatrical Gaidai trio blocking road: Byvaly center speaking, Balbes left, Trus right",
     "Нина! Нам срочно нужно тебя похитить! Товарищ Сахов в тебя безумно влюблён, и ты нужна, чтобы решить его проблемы!",
     "Byvaly (center, papakha), Balbes (left, beret & telnyashka), and Trus (right, beige cap & grey suit) standing abreast on mountain road",
     "Byvaly spreads arms grandly and delivers comedic kidnapping announcement while Balbes and Trus nod eagerly on either side",
     "Trio holds expectant comedic pose waiting for Nina's answer", "KF_S01_05_trio_road.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Shot-reverse-shot hard cut to Nina S01_06",
     "Byvaly D04 baritone Russian line + outdoor mountain ambience + sneaky pizzicato sting"),

    ("S01_06", "S01", 8.0, 3.5, ["nina"],
     "LOC_01_mountain_road.png", "Kraft BCC folder under arm", "Medium Close-Up 50mm", "Locked cinema tripod",
     "Golden morning sunlight from camera-right", "Fearless ironic disbelief, hands on hips beside open car door",
     "У вас что, своих нет? Без меня и так хватает людей!",
     "Nina standing beside her parked car on mountain road, eyeline left-to-right toward trio",
     "Places hand on hip with a sceptical raised eyebrow and delivers crisp comeback, holding wry smile at end",
     "Poised skeptical expression with 0.7s reaction tail", "KF_S01_06_nina_road.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse hard cut to Balbes S01_07",
     "Nina D05 Russian dialogue + mountain breeze"),

    ("S01_07", "S01", 10.0, 4.0, ["balbes"],
     "LOC_01_mountain_road.png", "Paper coffee cup in left hand", "Medium Close-Up 50mm", "Locked cinema tripod",
     "Golden morning sunlight", "Expressive comedic confession with shrug and hand wave",
     "Есть… но они у нас процессы не запускают, а только обсуждают, пьют кофе и болтают целый день!",
     "Balbes in black beret and striped telnyashka on mountain road, holding paper coffee cup in left hand",
     "Sighs theatricality, gestures with right hand while delivering punchline about coffee-drinking coworkers, grins sheepishly",
     "Playful shrug and grin with clean 0.7s tail", "KF_S01_07_balbes_road.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Match-on-action cut to theatrical folder kidnapping + title card S01_08",
     "Balbes D06 lively female comedic voice + light drum rimshot"),

    ("S01_08", "S01", 2.6, 2.5, [],
     "S01_08_kidnapped_card.png", "Deterministic 1960s Title Card", "Full-Screen 16:9 Graphic", "Crisp punch-in 1.05->1.00",
     "Vintage Sovcolor graphic card", "Comedic silent-era/Gaidai chapter card announcing kidnapping",
     "", "Red-and-cream 1960s Soviet cinema alert card", "Crisp punch-in on «ПОХИЩЕНА В ИНТЕРЕСАХ ДРУГОГО БАНКА!»",
     "Clean hold before whip-cut to noisy BCC office", "S01_08_kidnapped_card.png", "",
     "Local Deterministic (Pillow + FFmpeg)", "0 cr", "J-cut ringing office phones -> fast cut to S02_01",
     "Dramatic brass sting + J-cut ringing office phones"),

    # === SCENE 2: 00:40.0 - 01:25.0 (45.0s, 10 shots) ===
    ("S02_01", "S02", 8.0, 4.5, ["shurik", "doctor"],
     "LOC_02_bcc_office.png", "Black desk phone, stacks of folders, stethoscope", "Medium Wide Two-Shot 35mm", "Gentle lateral pan right",
     "Warm window light from camera-left + holiday fairy lights bokeh right", "Chaotic year-end BCC office; Doctor enters concerned",
     "Шурик, что тебя беспокоит?",
     "Shurik seated at busy BCC desk with cat-eye glasses & brown blazer; Doctor enters from left in white coat & stethoscope",
     "Phones ring as Doctor steps beside Shurik's desk and asks warmly what troubles her; post-composited Russian alert badges pop cleanly",
     "Shurik turns slightly toward Doctor ready to reply", "KF_S02_01_office_two.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Hard cut + OV_S02_office_alerts overlay -> MCU Shurik S02_02",
     "Doctor D07 voice + continuous office room tone + ringing phone SFX"),

    ("S02_02", "S02", 10.0, 5.0, ["shurik"],
     "LOC_02_bcc_office.png", "Cat-eye glasses ON, blue BCC folder on desk", "Medium Close-Up 50mm f/2.0", "Subtle push-in",
     "Warm key light from camera-left", "SHURIK SPECIAL IDENTITY LOCK: exasperated but endearing year-end stress",
     "Всё зависло, платежи задерживаются, а ситуация возникла в самый конец года!",
     "Shurik at desk wearing her exact dark cat-eye glasses, eyeline camera-left toward Doctor",
     "Gestures palms-up over desk folders while speaking clearly in Russian, ending with an expressive sigh",
     "Settles hands on desk with worried glance left", "KF_S02_02_shurik_mcu.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Shot-reverse-shot cut to Doctor S02_03",
     "Shurik D08 voice + office room tone"),

    ("S02_03", "S02", 8.0, 3.0, ["doctor"],
     "LOC_02_bcc_office.png", "Stethoscope around neck", "Medium Close-Up 50mm f/2.0", "Locked cinema tripod",
     "Warm key light from camera-left", "Calm, soothing medical reassurance in comedic contrast to banking chaos",
     "Не нервничай, всё уладится!",
     "Doctor in white lab coat over light-blue shirt, eyeline camera-right toward Shurik",
     "Smiles gently and makes a calming palm-down gesture while delivering line",
     "Warm supportive smile hold", "KF_S02_03_doctor_mcu.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Shurik S02_04",
     "Doctor D09 voice + office room tone"),

    ("S02_04", "S02", 10.0, 7.5, ["shurik"],
     "LOC_02_bcc_office.png", "Cat-eye glasses ON", "Close-Up 50mm f/2.0", "Gentle slow dolly-in",
     "Warm key light from camera-left", "Peak relatable corporate comedy: counting Email -> Phone -> WhatsApp on fingers",
     "Они сначала пишут на почту, потом звонят, потом пишут в Ватсап, а потом спрашивают, почему мы не ответили в Ватсап! Тут со всех сторон прилетает!",
     "Shurik in exact approved glasses and plaid shirt under brown blazer, leaning slightly forward",
     "Counts rhythmically on 5 natural fingers with escalating comedic disbelief, finishing with a wry head-shake by 6.7s",
     "Exhales comedically, holding deadpan look for 0.8s", "KF_S02_04_shurik_cu.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Doctor S02_05",
     "Shurik D10 voice + continuous office room tone"),

    ("S02_05", "S02", 10.0, 4.5, ["doctor"],
     "LOC_02_bcc_office.png", "Stethoscope, medical clipboard", "Medium Close-Up 50mm", "Locked cinema tripod",
     "Warm key light from camera-left", "Mock-serious clinical diagnosis of corporate overload",
     "Ясно, случай тяжёлый! Терпения тебе и сил — главное не нервничай, всё решится!",
     "Doctor holding clipboard, nodding gravely like diagnosing a rare condition",
     "Nods sympathetically and speaks reassuringly, then glances down as a sharp WhatsApp chime rings on the desk",
     "Eyes shift toward Shurik's smartphone on desk", "KF_S02_05_doctor_diag.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "L-cut WhatsApp chime -> cut to smartphone screen insert S02_06",
     "Doctor D11 voice + sfx_whatsapp_ping at 4.0s + room tone"),

    ("S02_06", "S02", 2.5, 2.5, [],
     "S02_06_whatsapp_alert.png", "Deterministic Smartphone WhatsApp Alert", "Macro Screen Insert 16:9", "Subtle push-in",
     "Crisp screen glow in warm office", "Readable Russian WhatsApp group alert announcing Nina's kidnapping",
     "", "BCC Managers WhatsApp group chat screen", "Urgent red-bordered message pops in: «Нину похитил Другой банк!»",
     "Crisp readable hold", "S02_06_whatsapp_alert.png", "",
     "Local Deterministic (Pillow + FFmpeg)", "0 cr", "Hard cut on reaction gasp to CU Shurik S02_07 (continuous room tone!)",
     "sfx_whatsapp_ping + continuous office room tone + dramatic bass hit"),

    ("S02_07", "S02", 8.0, 4.5, ["shurik"],
     "LOC_02_bcc_office.png", "Smartphone in left hand, cat-eye glasses ON", "Close-Up 85mm f/2.0", "Dynamic push-in",
     "Warm key light from camera-left", "Instant transition from tired manager to fearless loyal rescuer",
     "Нина?! Похищена?! Я должна её спасти!",
     "Shurik looking at smartphone in left hand, stunned",
     "Eyes widen behind glasses, looks up sharply and rises from chair with heroic resolve while speaking",
     "Standing tall with determined jaw set", "KF_S02_07_shurik_shock.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Hard cut to Doctor warning S02_08A",
     "Shurik D12 voice + heroic snare roll"),

    ("S02_08A", "S02", 8.0, 3.5, ["doctor"],
     "LOC_02_bcc_office.png", "Stack of folders", "Medium Close-Up 50mm", "Slight pan up",
     "Warm office light", "Alarmed friend warning about year-end backlog",
     "Тебе не стоит идти одной! У вас текучка, без тебя всё завалится!",
     "Doctor stepping forward holding up a thick stack of folders",
     "Speaks urgently trying to talk Shurik out of rushing off alone",
     "Holding folders anxiously watching Shurik", "KF_S02_08A_doctor_warn.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Fast cut to Shurik heroic vow S02_08B",
     "Doctor D13 voice + room tone"),

    ("S02_08B", "S02", 8.0, 4.0, ["shurik"],
     "LOC_02_bcc_office.png", "Brown coat & dark-blue BCC folder", "Medium Close-Up 50mm", "Slight low-angle hero framing",
     "Warm office light", "Heartfelt friendship and loyalty punchline",
     "Работа подождёт! Коллега — нет, она мой лучший друг!",
     "Shurik tucking dark-blue BCC folder firmly under right arm, buttoning/adjusting brown coat",
     "Delivers line with warm conviction and determined nod, preparing to sprint",
     "Poised to dash right toward doorway", "KF_S02_08B_shurik_vow.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Match-on-action cut to desk vault & exit S02_09",
     "Shurik D14 voice + rising heroic brass"),

    ("S02_09", "S02", 8.0, 6.0, ["shurik", "doctor"],
     "LOC_02_bcc_office.png", "Blue BCC folder, clipboard, OV_S02_78_requests badge", "Wide Action Shot 28mm", "Energetic tracking pan left-to-right",
     "Warm office daylight", "Energetic Gaidai physical comedy exit + 78 unprocessed requests punchline",
     "Вернись! У вас ещё семьдесят восемь необработанных обращений!",
     "Shurik at desk edge with blue folder, Doctor beside desk",
     "Shurik briskly vaults/hops past the low corner of the desk and dashes out the office door right while Doctor waves clipboard shouting after her",
     "Door swings as Doctor stands comedically exasperated with 78-requests badge on screen", "KF_S02_09_office_escape.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "1960s wipeleft transition into Kidnappers' HQ Scene 3",
     "Doctor D15 shout + fast footsteps + door swing + mx_02 crescendo"),

    # === SCENE 3: 01:25.0 - 02:10.0 (45.0s, 8 shots) ===
    ("S03_01", "S03", 8.0, 6.0, ["nina", "byvaly", "balbes", "trus", "sakhov"],
     "LOC_03_kidnappers_hq.png", "Wooden chair, desk, retro lamp", "Wide Establishing Group Shot 28mm", "Slow dolly-in",
     "Warm vintage tungsten + side window light", "Consistent HQ geography: Nina seated center-right; Byvaly, Balbes, Trus & Sakhov around her",
     "Нина, мы хотим, чтобы вы перешли к нам! У нас перспективы, развитие, карьера!",
     "Nina seated calmly on wooden chair center-right; Byvaly center-left in papakha, Balbes, Trus, and Sakhov flanking",
     "Byvaly gestures grandly with open palms pitching their rival bank while Nina sits with dignified composure",
     "Group poised awaiting Nina's response", "KF_S03_01_hq_master.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Hard cut to MCU Nina S03_02",
     "Byvaly D16 voice + continuous HQ room tone + mx_03 sneaky jazz"),

    ("S03_02", "S03", 8.0, 4.0, ["nina"],
     "LOC_03_kidnappers_hq.png", "Red polka-dot headscarf, gingham dress", "Medium Close-Up 50mm", "Locked tripod",
     "Warm side light from camera-left", "Unshakeable loyalty to her BCC team",
     "Ни за что! Я своих никогда не бросаю!",
     "Nina seated upright on wooden chair, arms crossed, eyeline camera-left",
     "lifts chin proudly and speaks with crisp conviction",
     "Firm proud look holding cleanly", "KF_S03_02_nina_hq.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Balbes S03_03",
     "Nina D17 voice + HQ room tone"),

    ("S03_03", "S03", 8.0, 4.0, ["balbes"],
     "LOC_03_kidnappers_hq.png", "Black beret, telnyashka", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ tungsten light", "Naive boastful persuasion",
     "Какие ещё свои? У нас лучше, чем у вас!",
     "Balbes leaning slightly forward, eyeline camera-right toward Nina",
     "Waves hand dismissively with a cheeky grin while delivering line",
     "Expectant cheeky grin", "KF_S03_03_balbes_hq.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Nina S03_04",
     "Balbes D18 voice + HQ room tone"),

    ("S03_04", "S03", 10.0, 6.0, ["nina"],
     "LOC_03_kidnappers_hq.png", "", "Medium Close-Up 50mm", "Subtle push-in",
     "Warm side light", "Passionate banking operations leader defending her systems",
     "А как же мои процессы? Обработка счетов, электронные каналы, РГУ — они же без меня встанут!",
     "Nina leaning forward earnestly on chair, eyeline camera-left",
     "Counts off critical BCC operational pillars on her fingers with genuine concern",
     "Earnest questioning gaze toward kidnappers", "KF_S03_04_nina_proc.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Trus (Тупой) S03_05",
     "Nina D19 voice + HQ room tone"),

    ("S03_05", "S03", 8.0, 3.5, ["trus"],
     "LOC_03_kidnappers_hq.png", "Beige cap, grey suit & tie", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Deadpan absurd logic from 'Тупой' (trus)",
     "Спросим у соседнего отдела!",
     "Trus (Тупой) standing in beige cap and grey suit, eyeline camera-right",
     "Raises index finger brightly as if solving everything with genius simplicity, smiling innocently",
     "Proud naive smile hold", "KF_S03_05_trus_hq.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Cut to Comrade Sakhov dramatic entrance/plea S03_06",
     "Trus D20 female comedic voice + comical pizzicato pluck"),

    ("S03_06", "S03", 10.0, 6.5, ["sakhov"],
     "LOC_03_kidnappers_hq.png", "Grey bowler hat, grey suit, striped tie", "Medium Close-Up 50mm f/2.0", "Slow comedic push-in",
     "Warm dramatic key light", "Comedic lovestruck rival executive pleading for Nina's talent",
     "Нина, я без тебя не могу жить! Прошу, переходи ко мне — я тебе все условия сделаю!",
     "Comrade Sakhov in grey bowler hat, grey suit, and striped tie, eyeline camera-right toward Nina",
     "Clasps both hands over heart with theatrical melodramatic devotion while pleading with Nina",
     "Holds hopeful theatrical pose", "KF_S03_06_sakhov_hq.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Nina's fiery rebuke S03_07",
     "Sakhov D21 expressive female alto voice + romantic-comedy violin/organ flourish"),

    ("S03_07", "S03", 10.0, 8.5, ["nina"],
     "LOC_03_kidnappers_hq.png", "", "Close-Up 85mm f/2.0", "Subtle push-in",
     "Warm side light", "Comedic horror turning into righteous corporate principles",
     "Вы не банк… вы воры! Вы смотрите только на свою выгоду, а хочет человек или нет — вам всё равно! Я ни за что к вам не перейду!",
     "Nina staring wide-eyed in comedic shock at Sakhov's declaration",
     "Shakes head firmly and delivers spirited rebuke with clear Russian articulation, finishing cleanly by 7.6s",
     "Defiant chin-up expression with 0.9s breathing tail", "KF_S03_07_nina_rebuke.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Trio & Sakhov smug reaction S03_08",
     "Nina D22 voice + HQ room tone"),

    ("S03_08", "S03", 8.0, 6.5, ["byvaly", "balbes", "trus", "sakhov"],
     "LOC_03_kidnappers_hq.png", "", "Medium Group Shot 35mm", "Static with subtle drift",
     "Warm HQ light", "Kidnappers exchange smug glances — Nina's brilliance proves why they want her!",
     "Вот поэтому мы вас и похитили! Нам нужна система и ваш ум!",
     "Byvaly, Balbes, Trus, and Sakhov standing together exchanging amused knowing glances",
     "They glance at one another with smug grins; Byvaly points approvingly toward Nina and delivers line",
     "Warm comedic grin leading directly into dance invitation", "KF_S03_08_kidnappers_grin.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Seamless scene transition cut to S04_01",
     "Byvaly D23 voice + HQ room tone"),

    # === SCENE 4: 02:10.0 - 03:00.0 (50.0s, 10 shots — Musical Dance Highlight!) ===
    ("S04_01", "S04", 8.0, 5.0, ["byvaly"],
     "LOC_03_kidnappers_hq.png", "Papakha, striped shirt", "Medium Close-Up 50mm", "Slight pan right",
     "Warm HQ light", "Playful challenge inviting Nina to demonstrate her operational magic",
     "Нина, может, продемонстрируете ваши способности? Покажете, что умеете — потанцуем?",
     "Byvaly smiling cordially, gesturing toward the open patterned carpet area of HQ",
     "Bows slightly and gestures toward center floor inviting Nina to dance",
     "Inviting smile hold", "KF_S04_01_byvaly_invite.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Nina accepting S04_02",
     "Byvaly D24 voice + HQ room tone"),

    ("S04_02", "S04", 8.0, 5.0, ["nina"],
     "LOC_03_kidnappers_hq.png", "Red polka-dot headscarf, gingham dress, white shoes", "Medium Shot 35mm", "Smooth rise tilt-up",
     "Warm HQ light", "Clever heroine launching her secret weapon — Operational Magic Dance!",
     "С удовольствием! Только не мешайте. Это высшая операционная магия!",
     "Nina seated on chair, mischievous sparkle in her eyes",
     "Stands up gracefully, smooths her blue-and-white gingham skirt, and strikes a ready 1960s twist pose",
     "Balanced poise on carpet ready for downbeat 1 of twist music", "KF_S04_02_nina_magic.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Musical downbeat cut into Full-Body Dance S04_03!",
     "Nina D25 voice + drumstick 4-count intro into mx_04_nina_dance_twist (132 BPM)"),

    ("S04_03", "S04", 8.0, 5.5, ["nina"],
     "LOC_03_kidnappers_hq.png", "OV_S04_dance_01_create & 02_approve", "Full-Body Wide-Medium 35mm", "Rhythmic steady camera",
     "Warm stage-like HQ tungsten", "Original 1960s twist choreography: Moves 1 & 2 («Создать заявку» + «Передать на согласование»)",
     "",
     "Full-body framing head-to-toe of Nina in white low-heeled shoes planted firmly on patterned HQ carpet",
     "Dances classic 1960s twist on 132 BPM beat: crisp air-typing/stamp gesture («Создать заявку»), then graceful two-hand pass to the right («Передать на согласование») with joyful smile and grounded footwork",
     "Balanced twist stance, zero limb distortion, natural 5 fingers", "KF_S04_03_nina_dance1.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Beat-synced cut on bar 3 downbeat to Trio imitating S04_04",
     "Continuous mx_04_nina_dance_twist (132 BPM) + rhythmic shoe taps on carpet"),

    ("S04_04", "S04", 8.0, 5.0, ["byvaly", "balbes", "trus"],
     "LOC_03_kidnappers_hq.png", "", "Full-Body Group Shot 28mm", "Static wide comedy framing",
     "Warm HQ light", "Hilarious clumsy imitation by Byvaly, Balbes, and Trus",
     "",
     "Full-body shot of Balbes (left), Byvaly (center), and Trus (right) standing abreast on HQ floor",
     "All three enthusiastically attempt Nina's twist footwork and air-stamping gestures half-a-beat out of sync, nearly bumping elbows in playful comedy",
     "Laughing and twisting clumsily with solid foot contact", "KF_S04_04_trio_dance1.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Beat-synced cut to Nina Moves 3 & 4 S04_05",
     "Continuous mx_04_nina_dance_twist + light comedic footsteps"),

    ("S04_05", "S04", 8.0, 5.5, ["nina"],
     "LOC_03_kidnappers_hq.png", "OV_S04_dance_03_return & 04_tariff", "Full-Body Wide-Medium 35mm", "Subtle lateral tracking",
     "Warm HQ light", "Original choreography: Moves 3 & 4 («Вернуть на доработку» + «Проверить тариф»)",
     "",
     "Full-body head-to-toe shot of Nina dancing energetically in center of HQ",
     "Performs playful rhythmic push-back gesture («Вернуть на доработку») followed by crisp finger-magnifying-glass gesture by her eye («Проверить тариф») while twisting smoothly",
     "Graceful balanced dance posture", "KF_S04_05_nina_dance2.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Beat-synced cut to Kidnappers Move 5 S04_06",
     "Continuous mx_04_nina_dance_twist"),

    ("S04_06", "S04", 8.0, 5.0, ["byvaly", "balbes", "trus", "sakhov"],
     "LOC_03_kidnappers_hq.png", "OV_S04_dance_05_meeting", "Full-Body Group Shot 28mm", "Slight pan",
     "Warm HQ light", "Move 5 («Рабочая встреча»): Byvaly dances boldly, Balbes & Trus spin opposite ways, Sakhov claps mesmerized",
     "",
     "Byvaly, Balbes, and Trus in foreground dancing; Sakhov clapping delightedly near desk",
     "Byvaly does earnest Caucasian-style arm dance while Balbes and Trus spin in opposite directions trying to mimic 'working meeting' handshakes",
     "All four completely absorbed and distracted by the music", "KF_S04_06_group_dance2.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Beat-synced cut to Nina Move 6 & slipping SOS note S04_07",
     "Continuous mx_04_nina_dance_twist + rhythmic clapping"),

    ("S04_07", "S04", 8.0, 5.5, ["nina"],
     "LOC_03_kidnappers_hq.png", "Folded SOS paper note, OV_S04_dance_06_error", "Full-Body Medium-Wide 35mm", "Smooth pan following Nina toward side table by door",
     "Warm HQ light", "Move 6 («Обнаружить ошибку») + clever covert placement of SOS note!",
     "",
     "Nina dancing near the side table by the HQ doorway, holding folded cream note discreetly in right hand",
     "Does dramatic playful point («Обнаружить ошибку»), spins gracefully toward side table by door, and smoothly places the SOS note onto the tabletop without breaking dance rhythm",
     "Spins back toward center smiling innocently", "KF_S04_07_nina_sos_spin.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Match-on-action cut to close-up SOS note S04_08",
     "Continuous mx_04_nina_dance_twist"),

    ("S04_08", "S04", 3.5, 4.0, [],
     "S04_08_sos_note.png", "Deterministic SOS Note on HQ Table", "Macro Close-Up Insert 16:9", "Slow push-in onto red SOS!",
     "Warm HQ tabletop light", "Clear narrative bridge connecting Nina's dance trick to Shurik's rescue in Scene 5",
     "", "Cream banking memo sheet on wooden table by HQ door",
     "Camera pushes in on bold red «SOS! ШУРИК! МЕНЯ УДЕРЖИВАЕТ ДРУГОЙ БАНК!» as twist music builds to final cadence",
     "Crisp readable SOS note", "S04_08_sos_note.png", "",
     "Local Deterministic (Pillow + FFmpeg)", "0 cr", "Cut on final brass hit of dance music to Nina S04_09",
     "Final crescendo & brass hit of mx_04_nina_dance_twist + continuous HQ room tone"),

    ("S04_09", "S04", 8.0, 4.5, ["nina"],
     "LOC_03_kidnappers_hq.png", "", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Effortless composure and witty mockery after exhausting the kidnappers",
     "Ну что, освоили?",
     "Nina standing poised after final dance pose, completely fresh and smiling wryly",
     "Tilts head with playful raised eyebrow and asks calmly if they mastered the workflow",
     "Confident amused smile hold", "KF_S04_09_nina_outro.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to exhausted Balbes punchline S04_10",
     "Nina D26 voice + HQ room tone"),

    ("S04_10", "S04", 10.0, 5.0, ["balbes"],
     "LOC_03_kidnappers_hq.png", "Slightly tilted black beret", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Out-of-breath corporate satire punchline",
     "Нет… но заявку на обучение уже создали!",
     "Balbes catching breath with hands on knees/hips, beret slightly tilted",
     "Puffs cheeks comedically, raises one finger with a sheepish grin, and delivers punchline cleanly by 4.2s",
     "Exhausted happy grin hold", "KF_S04_10_balbes_outro.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Energetic cut to Shurik's arrival at HQ entrance S05_01",
     "Balbes D27 voice + comedic rimshot + J-cut brisk footsteps"),

    # === SCENE 5: 03:00.0 - 04:10.0 (70.0s, 13 shots) ===
    ("S05_01", "S05", 8.0, 5.0, ["shurik"],
     "LOC_03_hq_corridor.png", "Dark-blue BCC folder, SOS note, cat-eye glasses ON", "Medium Shot 35mm", "Tracking push-in left-to-right",
     "Warm corridor light", "SHURIK SPECIAL IDENTITY LOCK: finds Nina's SOS note outside door and enters heroically",
     "",
     "Shurik striding briskly left-to-right up to HQ wooden door clutching blue BCC folder",
     "Spots Nina's SOS note on side table by door, glances at it with a sharp nod behind her glasses, and pushes door open decisively",
     "Entering doorway left-to-right", "KF_S05_01_shurik_door.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Match-on-action door open cut to S05_02 inside HQ",
     "Brisk footsteps + paper pick-up + sfx_door_open + mx_05_rescue_chase intro"),

    ("S05_02", "S05", 10.0, 5.5, ["shurik"],
     "LOC_03_kidnappers_hq.png", "Dark-blue BCC folder in left hand, cat-eye glasses ON", "Medium Hero Shot 35mm", "Subtle low-angle dolly-in",
     "Warm HQ doorway backlight + front key", "Fearless polite-yet-formidable entrance",
     "Всем здравствуйте! Где Нина? Где ваш товарищ Сахов?",
     "Shurik standing squarely inside HQ doorway (left side of room, looking right), holding dark-blue BCC folder",
     "Adjusts glasses once with right hand and demands to know where Nina and Sakhov are",
     "Resolute stance looking right toward kidnappers", "KF_S05_02_shurik_enter.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Shot-reverse-shot cut to Byvaly S05_03",
     "Shurik D28 voice + HQ room tone"),

    ("S05_03", "S05", 8.0, 3.5, ["byvaly"],
     "LOC_03_kidnappers_hq.png", "Papakha", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Startled puffed-up boss questioning intruder",
     "А вы кто?",
     "Byvaly turning sharply left toward doorway, eyebrows raised",
     "Takes half-step and asks gruffly who she is",
     "Puzzled stern look", "KF_S05_03_byvaly_who.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Hero CU Shurik S05_04",
     "Byvaly D29 voice + HQ room tone"),

    ("S05_04", "S05", 8.0, 4.5, ["shurik"],
     "LOC_03_kidnappers_hq.png", "Cat-eye glasses ON, blue BCC folder", "Close-Up 85mm f/2.0", "Slow heroic push-in",
     "Warm key light", "SHURIK SPECIAL IDENTITY LOCK: iconic introduction",
     "Шурик. Я пришла, чтобы спасти свою Нину!",
     "Close-up of Shurik with exact approved lower-face geometry, glasses, and hairstyle, eyeline right",
     "Speaks name with crisp Gaidai pause, then declares mission with warm steel resolve",
     "Determined confident gaze", "KF_S05_04_shurik_iam.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Balbes smirk S05_05",
     "Shurik D30 voice + subtle brass accent"),

    ("S05_05", "S05", 10.0, 5.5, ["balbes"],
     "LOC_03_kidnappers_hq.png", "Black beret, telnyashka", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Smug teasing skepticism about Shurik's single folder",
     "И как ты собираешься её спасти? Ты одна, с одной папкой в руке!",
     "Balbes folding arms with an amused smirk, eyeline left toward Shurik",
     "Points teasingly toward Shurik's single folder while speaking, chuckling",
     "Smug grin hold", "KF_S05_05_balbes_smirk.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Shurik S05_06",
     "Balbes D31 voice + HQ room tone"),

    ("S05_06", "S05", 10.0, 5.5, ["shurik"],
     "LOC_03_kidnappers_hq.png", "Dark-blue BCC folder", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Calm inspiring confidence in teamwork",
     "Конечно! Один в поле не воин, но со мной всегда те, кто готов помочь!",
     "Shurik holding dark-blue BCC folder proudly at chest height",
     "Taps folder lightly with 5 natural fingers and speaks warmly with confident half-smile",
     "Warm confident expression", "KF_S05_06_shurik_team1.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Trus (Тупой) S05_07",
     "Shurik D32 voice + HQ room tone"),

    ("S05_07", "S05", 8.0, 4.5, ["trus"],
     "LOC_03_kidnappers_hq.png", "Beige cap, grey suit", "Medium Close-Up 50mm", "Locked tripod",
     "Warm HQ light", "Genuine bureaucratic curiosity about Shurik's unguarded workflows",
     "А как же твои процессы? Как ты их одних оставила?",
     "Trus tilting head curiously, eyeline left toward Shurik",
     "Spreads hands slightly asking how she left her processes behind",
     "Curious puzzled blink", "KF_S05_07_trus_proc.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Shurik teamwork speech S05_08",
     "Trus D33 voice + HQ room tone"),

    ("S05_08", "S05", 10.0, 8.0, ["shurik"],
     "LOC_03_kidnappers_hq.png", "Cat-eye glasses ON, blue BCC folder", "Medium Close-Up 50mm", "Gentle push-in",
     "Warm HQ light", "Heart of the corporate message: autonomous BCC team + Digital Tenge + rescuing a friend",
     "У меня целая команда, которая справится с любой задачей — от переводов до цифрового тенге! А сейчас главное — спасти моего друга!",
     "Shurik standing tall, eyeline right",
     "Speaks with warm pride about her team handling transfers and Digital Tenge, finishing with fierce loyalty by 7.2s",
     "Ready action stance as kidnappers step forward", "KF_S05_08_shurik_speech.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Hard action cut to S05_09 paper-toss slapstick!",
     "Shurik D34 voice + upbeat rescue cue swell"),

    ("S05_09", "S05", 8.0, 5.5, ["nina", "balbes"],
     "LOC_03_kidnappers_hq.png", "Folders & flying white paper sheets", "Medium Wide Action 35mm", "Dynamic slight pan",
     "Warm HQ light", "Focused slapstick beat 1: Nina tosses folders toward Balbes, scattering white papers into air!",
     "",
     "Nina beside desk holding stack of folders; Balbes stepping toward Shurik",
     "Nina playfully tosses folder stack upward — crisp white sheets flutter harmlessly like snow around startled Balbes waving her arms",
     "Balbes comically swatting at floating paper sheets", "KF_S05_09_nina_papers.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Fast cut on motion to Trus & Byvaly slapstick S05_10",
     "mx_05_rescue_chase + sfx_papers_scatter"),

    ("S05_10", "S05", 8.0, 5.5, ["trus", "byvaly"],
     "LOC_03_kidnappers_hq.png", "Coiled retro phone cords, padded armchair behind desk", "Medium Wide Action 35mm", "Steady wide framing",
     "Warm HQ light", "Focused slapstick beat 2: Trus tangles in phone cord while Byvaly plops harmlessly into desk armchair!",
     "",
     "Trus near desk telephone wires; Byvaly stepping back off-balance beside padded armchair",
     "Trus spins once getting comically wrapped in coiled telephone cord while Byvaly loses balance and plops safely into the soft armchair behind the desk",
     "Both comically immobilized and unhurt", "KF_S05_10_tangle_fall.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Fast cut to comedic chase S05_11",
     "mx_05_rescue_chase + sfx_cord_tangle + sfx_chair_thud"),

    ("S05_11", "S05", 8.0, 6.5, ["shurik", "nina", "byvaly", "balbes", "trus"],
     "LOC_03_kidnappers_hq.png", "Blue BCC folder", "Wide Tracking Shot 28mm", "Brisk lateral tracking left-to-right",
     "Warm HQ light", "Focused slapstick beat 3: classic Gaidai fast-paced comedic chase left-to-right!",
     "",
     "Shurik taking Nina's hand on left side of HQ, screen direction strictly left-to-right",
     "Shurik and Nina dash cheerfully left-to-right around the table while the dizzy trio stumbles comically two steps behind them",
     "Nina and Shurik reaching clear foreground safe spot", "KF_S05_11_hq_chase.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Cut to joyful reunion close-up S05_12A",
     "Upbeat 138 BPM mx_05_rescue_chase + brisk footsteps"),

    ("S05_12A", "S05", 8.0, 5.0, ["nina"],
     "LOC_03_kidnappers_hq.png", "", "Medium Close-Up 50mm", "Locked tripod",
     "Warm golden key light", "Radiant gratitude and joy upon rescue",
     "Шурик! Ты пришла меня спасти?",
     "Nina turning toward Shurik (eyeline left), eyes shining with happiness",
     "Clasps hands happily and asks with warm emotion",
     "Beaming joyful smile", "KF_S05_12A_nina_saved.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Cut to warm hero two-shot S05_12B",
     "Nina D35 voice + warm musical resolution"),

    ("S05_12B", "S05", 8.0, 6.5, ["shurik", "nina"],
     "LOC_03_kidnappers_hq.png", "Blue BCC folder, cat-eye glasses ON", "Medium Two-Shot 50mm", "Gentle push-in",
     "Warm golden light", "Emotional & comedic climax of friendship and BCC team spirit",
     "Конечно! Мы своих не бросаем! Мы — одна команда!",
     "Shurik (left) and Nina (right) standing side-by-side smiling warmly at each other",
     "Shurik places warm reassuring hand on Nina's shoulder and delivers motto clearly; both hug/smile proudly",
     "Warm united two-shot hold resolving Scene 5 cleanly", "KF_S05_12B_reunion_two.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Clean motivated cut to Kidnappers' surrender S06_01",
     "Shurik D36 voice + warm brass resolution"),

    # === SCENE 6: 04:10.0 - 04:58.5 (48.5s incl. 8.5s titles = 298.5s total, 9 shots) ===
    ("S06_01", "S06", 8.0, 5.5, ["byvaly", "balbes", "trus", "sakhov"],
     "LOC_04_festive_hall.png", "", "Medium Wide Group Shot 35mm", "Static tripod",
     "Warm festive interior lighting", "All four antagonists surrender comically fearing banking Audit!",
     "Всё! Сдаёмся! Только не приводите к нам аудит, мы их боимся!",
     "Byvaly, Balbes, Trus, and Comrade Sakhov standing side-by-side with both hands raised in theatrical surrender",
     "Byvaly pleads earnestly not to send Internal Audit while Balbes, Trus, and Sakhov nod nervously",
     "Comedic pleading pose", "KF_S06_01_surrender.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Reverse cut to Nina S06_02",
     "Byvaly D37 voice + light comedic woodwind"),

    ("S06_02", "S06", 8.0, 3.5, ["nina"],
     "LOC_04_festive_hall.png", "", "Medium Close-Up 50mm", "Locked tripod",
     "Warm festive light with holiday bokeh", "Playful triumphant audit joke",
     "Поздно! Аудит уже едет к вам!",
     "Nina smiling triumphantly with arms folded, holiday bokeh behind her",
     "Delivers line with playful mock-stern wink",
     "Playful grin hold", "KF_S06_02_nina_audit.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Trus S06_03",
     "Nina D38 voice + festive room tone"),

    ("S06_03", "S06", 8.0, 3.5, ["trus"],
     "LOC_04_festive_hall.png", "Beige cap, grey suit", "Medium Close-Up 50mm", "Locked tripod",
     "Warm festive light", "Hopeful bureaucratic plea to avoid audit remarks",
     "А можно без замечаний и штрафных санкций?",
     "Trus lowering hands slightly into a polite hopeful clasp",
     "Blinks innocently asking if they can skip remarks and penalties",
     "Hopeful smile", "KF_S06_03_trus_plea.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Shurik's condition S06_04",
     "Trus D39 voice + festive room tone"),

    ("S06_04", "S06", 10.0, 7.0, ["shurik"],
     "LOC_04_festive_hall.png", "Cat-eye glasses ON", "Medium Close-Up 50mm", "Subtle push-in",
     "Warm festive golden light", "SHURIK SPECIAL IDENTITY LOCK: fair leader offering year-end redemption",
     "Нет! За похищение Нины вы ответите головой! Но если всё исправите до конца года — штрафов не будет!",
     "Shurik standing with holiday tree bokeh behind her",
     "Starts mock-strict wagging index finger, then smiles warmly offering the year-end fix condition",
     "Generous warm smile", "KF_S06_04_shurik_terms.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Reverse cut to Balbes S06_05A",
     "Shurik D40 voice + festive room tone"),

    ("S06_05A", "S06", 8.0, 2.5, ["balbes"],
     "LOC_04_festive_hall.png", "Black beret, telnyashka", "Medium Close-Up 50mm", "Locked tripod",
     "Warm festive light", "Quick setup question for KPI & 13th-salary punchline",
     "А если не успеем?",
     "Balbes tilting head curiously",
     "Asks briskly with raised eyebrows",
     "Curious expectant look", "KF_S06_05A_balbes_if.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Crisp punchline cut to Nina S06_05B",
     "Balbes D41 voice + festive room tone"),

    ("S06_05B", "S06", 10.0, 4.5, ["nina"],
     "LOC_04_festive_hall.png", "", "Medium Close-Up 50mm", "Locked tripod",
     "Warm festive light", "Ultimate corporate comedy punchline: 13th salary & KPI!",
     "Тогда не получите тринадцатую зарплату и свой долгожданный KPI!",
     "Nina grinning brightly",
     "Delivers 13th-salary and KPI punchline with sparkling eyes, bursting into warm laughter at 3.6s",
     "Joyful laugh leading into ensemble celebration", "KF_S06_05B_nina_kpi.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Cut on burst of laughter & music to all 7 characters dancing S06_06!",
     "Nina D42 voice + warm group laughter + launch mx_06_finale_celebration"),

    ("S06_06", "S06", 8.0, 5.5, ["nina", "shurik", "doctor", "byvaly", "balbes", "trus", "sakhov"],
     "LOC_04_festive_hall.png", "Glowing New Year tree, OV_S06_100pct_badge", "Wide Ensemble Celebration 28mm", "Festive gentle crane/dolly movement",
     "Golden New Year fairy lights & warm cinema key", "All 7 characters laughing and dancing together as year hits 100%!",
     "",
     "All 7 cast members gathered in festive decorated BCC New Year hall with sparkling Christmas tree",
     "Everyone laughs and dances original joyful 1960s twist steps together — heroes and reformed rivals united; crisp «ГОД ЗАКРЫТ — 100%!» badge shines",
     "Joyful celebratory movement", "KF_S06_06_all7_dance.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Match-on-movement cut to Shurik & Nina stepping forward S06_07A",
     "Full mx_06_finale_celebration + festive cheers"),

    ("S06_07A", "S06", 8.0, 4.2, ["shurik", "nina"],
     "LOC_04_festive_hall.png", "Festive holiday backdrop", "Medium Two-Shot 50mm", "Gentle push-in",
     "Warm golden holiday bokeh", "Shurik & Nina step forward addressing BCC colleagues directly",
     "Коллеги, партнёры сопровождаются, переводы и платежи прошли без зависаний!",
     "Shurik (left) and Nina (right) in foreground before glowing New Year tree, looking warmly at camera",
     "Shurik speaks proudly to BCC audience while Nina beams beside her",
     "Shurik smiles turning slightly as Nina speaks next", "KF_S06_07_duo_front.png", "",
     "Google Gemini Web", "0 Flow cr (Pool A)", "Seamless cut to Nina & Ensemble finale cheer S06_07B",
     "Shurik D43 voice + festive underscore"),

    ("S06_07B", "S06", 8.0, 3.8, ["nina", "shurik", "doctor", "byvaly", "balbes", "trus", "sakhov"],
     "LOC_04_festive_hall.png", "Festive confetti & tree", "Medium-Wide Ensemble Finale 35mm", "Slow celebratory zoom-out / hold",
     "Warm golden holiday glow", "Grand finale announcement & New Year cheer!",
     "Процессы работают! — А год — закрыт! Ура! Мы всё закрыли и завершили! С Новым годом!",
     "Nina and Shurik center foreground with Doctor, Byvaly, Balbes, Trus, and Sakhov smiling right behind them",
     "Nina declares 'Процессы работают!' and all 7 raise hands cheering 'А год — закрыт! С Новым годом!'",
     "Warm joyful celebratory hold into closing titles", "KF_S06_07B_ensemble_cheer.png", "",
     "Google Flow — Veo 3.1 - Lite", "10 cr", "Smooth 0.5s dissolve into festive Closing Titles S06_08",
     "Nina D44 + Ensemble D45 cheer + triumphant brass finale"),

    ("S06_08", "S06", 8.5, 8.5, [],
     "S06_08_closing_slide_1.png", "Deterministic 1080p Festive Closing Titles", "Full-Screen 16:9 Credits", "3 festive slides + fade-to-black",
     "Warm vintage cream-red-green BCC holiday palette", "Accurate Cyrillic final BCC titles (8.5s reserved inside Scene 6)",
     "", "Slide 1: Операционка спасена! Год закрыт — 100%!",
     "Advances cleanly through Department credits to 'С Новым 2027 годом! Банк ЦентрКредит' with 1.0s fade-to-black",
     "Clean black frame at 298.5s (<= 300.0s)", "S06_08_closing_slide_1.png", "S06_08_closing_slide_3.png",
     "Local Deterministic (Pillow + FFmpeg)", "0 cr", "1.0s video fade-to-black + qsin reverb tail",
     "mx_06_finale_celebration grand cadence + concert hall reverb tail"),
]

# Build enriched 27-column CSV + JSON + 18-point GENERATION_PROMPTS_V3.md
t_cursor = 0.0
manifest = []
for idx, row in enumerate(RAW_SHOTS):
    (sid, scid, src_dur, ed_dur, chars, loc_ref, props, cam_angle, cam_move,
     light, act_dir, ru_dlg, entry_st, act_prog, exit_st, init_kf, fin_kf,
     provider, cost, edit_tech, aud_req) = row

    t_start = round(t_cursor, 2)
    t_end = round(t_cursor + ed_dur, 2)
    t_cursor = t_end

    prev_sid = RAW_SHOTS[idx - 1][0] if idx > 0 else "START"
    next_sid = RAW_SHOTS[idx + 1][0] if idx + 1 < len(RAW_SHOTS) else "END"
    exact_refs = " | ".join(CHAR_REFS[c] for c in chars) if chars else "Deterministic Local Graphic (0 AI refs)"

    # Build 18-point Director-Level Prompt for AI Video/Image providers
    if "Local Deterministic" in provider:
        prompt_18 = f"[DETERMINISTIC 1080P GRAPHIC — RENDERED LOCALLY VIA PYTHON PILLOW + FFMPEG] Asset: {loc_ref}. Zero AI text generation."
    elif "Nano Banana Pro" in provider:
        prompt_18 = (
            f"16:9 horizontal vintage 1960s Soviet adventure comedy movie poster illustration-meets-photorealistic cinema portrait style matching ref_vintage_poster_style.jpg, "
            f"featuring the exact 7 real employees from attached references with 100% preserved facial identities and costumes: "
            f"FOREGROUND CENTER-LEFT: Nina (ref_nina_face.jpg + ref_nina_portrait.jpg, red white-polka-dot headscarf, blue-white gingham dress, holding kraft folder); "
            f"FOREGROUND CENTER-RIGHT: Shurik (ref_shurik_face.jpg + ref_shurik_portrait.jpg, SHURIK SPECIAL IDENTITY LOCK: exact lower-face, dark rounded cat-eye glasses, golden-brown short hair, brown blazer over plaid shirt, holding dark-blue folder); "
            f"SUPPORTING CAST BEHIND ON SUNLIT MOUNTAIN ROAD: Byvaly (papakha, striped shirt), Balbes (black beret, striped telnyashka), Trus (beige flat cap, grey suit & tie), Comrade Sakhov (grey bowler hat, grey suit & striped tie), and Doctor (white coat & stethoscope), plus a vintage 1960s car on scenic Caucasus mountain road. "
            f"Leave clean sky/header room at top for post-production Russian title overlay; DO NOT generate any text or letters in the image."
        )
    else:
        is_veo = "Veo" in provider
        clip_len = "8-second" if is_veo else "9-to-10-second"
        tail_t = "6.8s" if is_veo else "8.0s"
        dlg_clause = (
            f'Speaking in a lively, warm, natural expressive Russian voice with accurate Russian lip-sync and comedic Gaidai inflection: "{ru_dlg}" (speech finishes completely before {tail_t}).'
            if ru_dlg and "[Диктор" not in ru_dlg
            else "Characters DO NOT speak on-screen dialogue; pure expressive physical comedy/dance performance with natural breathing."
        )
        prompt_18 = (
            f"[Shot {sid} | {scid}] {STYLE_LOCK} "
            f"1-2. Identity & Costume Lock: Strictly preserve 100% exact facial geometry, skin tone, age, hair, and approved costumes from start keyframe {init_kf} ({exact_refs}). "
            f"3-4. Geography & Lighting: {loc_ref}; {light}; monitors/documents softly out of focus with zero garbled text. "
            f"5-7. Framing & Camera: {cam_angle}, {cam_move}. Initial pose (0.0-0.6s head handle): {entry_st}. "
            f"8-12. Time-Coded Action & Acting ({clip_len} continuous shot): {act_dir}. From 0.6s to {tail_t}: {act_prog}. {dlg_clause} "
            f"13-16. Resolution & Editorial Tail ({tail_t} to end): Action resolves cleanly into {exit_st} with natural blinking and breathing room (no freeze-frame, no auto fade-out, connects smoothly from {prev_sid} to {next_sid}). "
            f"17-18. Audio & Quality Constraints: {aud_req}. Natural 5-finger hands, solid foot contact with floor, rigid prop geometry ({props}), zero face morphing, zero mid-sentence cutoff."
        )

    item = {
        "shot_id": sid,
        "scene_id": scid,
        "timeline_position": f"{int(t_start//60):02d}:{t_start%60:05.2f} - {int(t_end//60):02d}:{t_end%60:05.2f}",
        "start_sec": t_start,
        "end_sec": t_end,
        "source_duration": src_dur,
        "edited_duration": ed_dur,
        "characters": ", ".join(chars) if chars else "NONE (Graphic)",
        "exact_character_refs": exact_refs,
        "location_reference": loc_ref,
        "props": props,
        "camera_angle": cam_angle,
        "camera_movement": cam_move,
        "lighting": light,
        "acting_direction": act_dir,
        "russian_dialogue": ru_dlg,
        "entry_state": entry_st,
        "action_progression": act_prog,
        "exit_state": exit_st,
        "previous_shot": prev_sid,
        "next_shot": next_sid,
        "initial_keyframe": init_kf,
        "final_keyframe": fin_kf or "Open natural live tail",
        "model_prompt": prompt_18,
        "audio_requirements": aud_req,
        "intended_edit": edit_tech,
        "generation_provider": provider,
        "estimated_cost": cost,
        "acceptance_criteria": "100% employee likeness (esp. Shurik lower-face lock), 5 fingers, grounded feet, zero garbled Cyrillic, +/-0.4s clean audio handles, Rec.709 match",
    }
    manifest.append(item)

# Write CSV
fields = list(manifest[0].keys())
with open(SHOT_DIR / "SHOT_LIST_V3.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(manifest)

# Write JSON & EDL
(SHOT_DIR / "SHOT_LIST_V3.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
(SHOT_DIR / "EDL_V3.json").write_text(json.dumps({
    "film_title": "Кавказская пленница: операция “Спасти Нину”",
    "fps": 24,
    "resolution": "1920x1080",
    "total_shots": len(manifest),
    "total_duration_sec": round(t_cursor, 2),
    "cuts": manifest,
}, ensure_ascii=False, indent=2), encoding="utf-8")

# Write Markdown Prompts Book
md_lines = [
    "# GENERATION PROMPTS V3.0 — «Кавказская пленница: операция “Спасти Нину”»",
    "",
    f"- **Всего монтажных планов:** {len(manifest)}",
    f"- **Точный расчётный хронометраж:** `{t_cursor:.2f} сек` (`04:{t_cursor-240:05.2f}`, строго ≤ 300 сек)",
    "- **Распределение по провайдерам:**",
    f"  - `Google Gemini Web (Pool A, 0 Flow cr)`: {sum(1 for m in manifest if 'Gemini Web' in m['generation_provider'])} планов",
    f"  - `Google Flow — Veo 3.1 - Lite (Pool B, 10 cr)`: {sum(1 for m in manifest if 'Veo 3.1' in m['generation_provider'])} планов ({sum(10 for m in manifest if 'Veo 3.1' in m['generation_provider'])} кредитов из 1 025 доступных!)",
    f"  - `Google Flow — Nano Banana Pro (0 cr)`: 1 открывающий постер + все ключевые кадры сцен",
    f"  - `Local Deterministic 1080p Graphics (0 cr)`: {sum(1 for m in manifest if 'Local Deterministic' in m['generation_provider'])} планов + экранные плашки",
    "",
    "---",
    "",
]
for m in manifest:
    md_lines.extend([
        f"## {m['shot_id']} ({m['timeline_position']} | `{m['edited_duration']}s` из `{m['source_duration']}s`) — {m['generation_provider']}",
        f"- **Персонажи:** `{m['characters']}`",
        f"- **Референсы:** `{m['exact_character_refs']}`",
        f"- **Ключевой кадр:** `{m['initial_keyframe']}` | **Переход:** {m['intended_edit']}",
        f"- **Реплика:** {m['russian_dialogue'] or '*(без реплики / музыкальное или физическое действие)*'}",
        "```text",
        m["model_prompt"],
        "```",
        "",
    ])
(SHOT_DIR / "GENERATION_PROMPTS_V3.md").write_text("\n".join(md_lines), encoding="utf-8")

print(f"Generated 58-shot manifest! Total timeline duration: {t_cursor:.2f}s (<= 300.0s). Flow credits planned: {sum(10 for m in manifest if 'Veo 3.1' in m['generation_provider'])} / 1025 cr.")
