import json
from pathlib import Path

ROOT = Path(r"c:\dev\BCC Corporate Film 2026")
PROD = ROOT / "production"
BIBLE_DIR = PROD / "01_character_bible"
BIBLE_DIR.mkdir(parents=True, exist_ok=True)

with open(ROOT / "cast_manifest.json", "r", encoding="utf-8") as f:
    manifest = {c["id"]: c for c in json.load(f)["characters"]}

with open(ROOT / "generated" / "generation_manifest.json", "r", encoding="utf-8") as f:
    gen_manifest = json.load(f)["characters"]

SPECS = [
    ("CHAR_01_IRON_MAN", "iron_man", "Гульнара", "Ж", "Железный человек", "Руководитель Дирекции операционных процессов",
     "Small beauty mark on right cheek, dark wavy shoulder-length hair, warm brown eyes, uncovered head (no helmet).",
     "Burgundy-red and champagne-gold segmented metallic corporate exosuit with circular blue-white chest arc reactor.",
     "Confident, warm, authoritative female mezzo-soprano executive voice; calm ironic composure."),
    ("CHAR_02_BLACK_WIDOW", "black_widow", "Раушан", "Ж", "Чёрная вдова", "Руководитель Дирекции сопровождения партнёров",
     "Short warm honey-blonde styled hair, signature black cat-eye glasses with silver temple detail, gold hoop earrings, tiny mole on center chin.",
     "Modest structured matte-black tactical jacket with carbon-weave panels, thin crimson piping, shoulder harness buckles; translucent control tablet.",
     "Poised, intelligent, charismatic female voice with subtle dry humor."),
    ("CHAR_03_THANOS", "thanos", "Юсуп", "М", "Танос", "Повелитель дедлайнов и незакрытых задач",
     "Exact facial proportions of Yusup: thick dark eyebrows, dark eyes, short spiky black hair, confident smirk, chin dimple; muted lavender-purple skin tone (NO Josh Brolin face, NO ribbed alien chin, uncovered head).",
     "Heavy engraved antique-gold and dark slate-blue armor; ornate golden Infinity Gauntlet with 6 glowing stones strictly on LEFT hand.",
     "Deep resonant dramatic bass-baritone with theatrical comedic gravity."),
    ("CHAR_04_HULK", "hulk", "Юля", "Ж", "Халк", "Устранение аварий и сбоев",
     "Exact facial identity of Yulia: short blonde textured pixie cut with side-swept bangs, expressive eyebrows, drop earrings; muted emerald-green skin tone (female proportions preserved).",
     "Structured dark charcoal-gray corporate tactical jacket with muted deep-purple panels and dark straight trousers.",
     "Powerful, energetic, clear low alto female voice (understandable diction, never distorted monster growl)."),
    ("CHAR_05_HAWKEYE", "hawkeye", "Асель", "Ж", "Соколиный глаз", "Контроль и точность",
     "Straight black shoulder-length hair with center part, focused brown eyes, natural cheekbones, uncovered face.",
     "Black and deep-purple tactical jacket with diagonal quiver strap across chest; high-tech bow with glowing violet-cyan energy arrow.",
     "Crisp, precise, sharp-witted female analyst voice."),
    ("CHAR_06_STAR_LORD", "star_lord", "Жанайым", "Ж", "Звёздный Лорд", "Коммуникации и настроение команды",
     "Long dark hair with center part, warm bright smile, small gold hoop earrings (primary face ref: star_lord_02.jpeg, ignore tinsel in 01).",
     "Burgundy leather jacket over charcoal turtleneck, dark trousers, silver-orange retro-futuristic over-ear headphones.",
     "Upbeat, musical, cheerful female voice with playful irony."),
    ("CHAR_07_SCARLET_WITCH", "scarlet_witch", "Зарина", "Ж", "Алая Ведьма", "Магия сложных случаев",
     "Long straight dark hair, warm natural skin tone (pink selfie filter neutralized per master_v01.png), expressive brown eyes.",
     "Dark crimson textured structured jacket with black-silver trim and sculpted crimson Scarlet Witch crown/tiara; red chaos-magic energy.",
     "Mystical, smooth dramatic female voice shifting into relatable office exasperation."),
    ("CHAR_08_CAPTAIN_AMERICA", "captain_america", "Айнура", "Ж", "Капитан Америка", "Регламенты и порядок",
     "Defined cheekbones, dark hair tied in neat low ponytail with loose strand near left cheek, uncovered face.",
     "Navy-blue tactical uniform jacket with crimson and silver-white chest chevrons, shoulder harness straps, policy/workflow shield on left arm.",
     "Principled, firm, inspiring female command voice."),
    ("CHAR_09_CAPTAIN_MARVEL", "captain_marvel", "Арай", "Ж", "Капитан Марвел", "Спасение критических ситуаций",
     "Straight medium-brown/chestnut hair past shoulders, calm fearless gaze (primary face ref: captain_marvel_02.png).",
     "Crimson and navy-blue armored suit with gold trim and 8-pointed gold chest star; golden cosmic photon aura.",
     "Bold, dynamic, heroic female voice."),
    ("CHAR_10_THOR", "thor", "Ира", "Ж", "Тор", "Сила переговоров",
     "Voluminous wavy silver-ash blonde curls to shoulders, grey-green eyes (use portrait area of thor.jpeg only; exclude social UI and sunglasses).",
     "Engraved brushed-silver Asgardian breastplate with circular medallions, crimson cape, Mjolnir hammer with blue lightning in right hand.",
     "Resonant, epic female voice with bright comedic punchline delivery."),
    ("CHAR_11_LOKI", "loki", "Тахмина", "Ж", "Локи", "Переговоры и дипломатия",
     "Wavy honey-brown hair, expressive almond brown eyes, charismatic diplomatic smile (primary face ref: loki_01.png).",
     "Emerald-green and black tailored long coat with gold geometric embroidery and sculpted gold horned Loki crown; glowing green holographic contracts.",
     "Velvety, clever, charmingly sly diplomatic female voice."),
    ("CHAR_12_VISION", "vision", "Айжан", "Ж", "Вижн", "Аналитика и логика",
     "Natural human skin tone and exact facial features of Aizhan: short dark bob hair, gold hoop earrings, yellow Mind Stone on forehead with subtle gold temple circuitry.",
     "Burgundy and teal structured tunic with gold piping and matte-gold cape; floating cyan-gold predictive analytics holograms.",
     "Calm, crystal-clear, hyper-logical female voice with deadpan delivery."),
    ("CHAR_13_SPIDER_MAN", "spider_man", "Жасулан", "М", "Человек-паук", "Многозадачность",
     "Short black faded haircut, expressive brown eyes, light mustache/stubble, uncovered head in all dialogue and reaction shots.",
     "Textured crimson and navy-blue Iron-Spider tactical suit with gold-bronze spider trim; glowing cyan-white digital web lines holding laptop/phone.",
     "Fast-talking, youthful, energetic male tenor."),
    ("CHAR_14_DOCTOR_STRANGE", "doctor_strange", "Рита", "Ж", "Доктор Стрэндж", "Эксперт по сложным процессам",
     "Straight dark hair, silver hoop earrings, mandatory signature beauty mark/mole beside right nostril (viewer's left) and tiny dot under right eye.",
     "CANONICAL SUIT = master_v02.png: ornate dark-blue layered tunic with leather cross-straps, cosmic shoulder armor, and burgundy Cloak of Levitation; spinning golden portals of Excel spreadsheets.",
     "Wise, deadpan mystical female voice."),
    ("CHAR_15_ROCKET", "rocket", "Оригинальный персонаж", "М", "Ракета", "Технические решения",
     "Photorealistic anthropomorphic raccoon IT engineer (strictly raccoon, NEVER human!). Detailed fur, mischievous dark eyes.",
     "Dark charcoal-gray and muted teal-blue utility work jacket, mini screwdrivers and pen in left chest pocket, compact headset around neck.",
     "Energetic, rapid, sarcastic tech-engineer male voice."),
]

for cid, folder_key, emp, gender, ru_name, role, face_lock, costume_lock, voice_lock in SPECS:
    m = manifest[folder_key]
    g = gen_manifest[folder_key]
    canonical_master = f"generated/{folder_key}/master_v02.png" if folder_key == "doctor_strange" else f"generated/{folder_key}/master_v01.png"
    card_json = {
        "character_id": cid,
        "slug": folder_key,
        "hero_name_ru": ru_name,
        "employee_name": emp,
        "gender": gender,
        "department_role": role,
        "original_employee_photos": [rf["path"] for rf in m["reference_files"]],
        "primary_employee_photo": next((rf["path"] for rf in m["reference_files"] if rf.get("primary")), m["reference_files"][0]["path"] if m["reference_files"] else None),
        "canonical_master_image": canonical_master,
        "approved_generated_views": g["files"],
        "facial_identity_lock": face_lock,
        "costume_and_prop_lock": costume_lock,
        "voice_profile_lock": voice_lock,
        "negative_constraints": [
            "NO Hollywood actor face replacement",
            "NO face morphing or age alteration",
            "NO helmet or mask covering face during speech",
            "NO costume color or armor design drift",
            "NO gender swap"
        ]
    }
    (BIBLE_DIR / f"{cid}.json").write_text(json.dumps(card_json, ensure_ascii=False, indent=2), encoding="utf-8")
    md_text = (
        f"# {cid} — {ru_name} ({emp})\n\n"
        f"- **Сотрудник:** {emp} (Пол: {gender})\n"
        f"- **Роль:** {role}\n"
        f"- **Первичный фото-референс:** `{card_json['primary_employee_photo']}`\n"
        f"- **Канонический Master-образ:** `{canonical_master}`\n"
        f"- **Готовые ракурсы ({len(g['files'])}):** {', '.join('`' + x + '`' for x in g['files'])}\n\n"
        f"## Face & Identity Lock\n{face_lock}\n\n"
        f"## Costume & Prop Lock\n{costume_lock}\n\n"
        f"## Voice Profile\n{voice_lock}\n"
    )
    (BIBLE_DIR / f"{cid}.md").write_text(md_text, encoding="utf-8")

print(f"Created {len(SPECS)} JSON + {len(SPECS)} MD Character ID files in {BIBLE_DIR}")
