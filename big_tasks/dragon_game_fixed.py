import math
import random
import tkinter as tk

# DPI-скейлинг Windows делает шрифты tkinter размытыми и раздутыми — отключаем
import ctypes
if hasattr(ctypes, "windll"):
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass

# ==================== ПАЛИТРА DARK FANTASY ====================

BG = "#080706"          # бездна / угольная сажа
PANEL = "#120f0c"       # тёмный обсидиан
PANEL2 = "#1a1510"      # кованое железо
BORDER = "#3d321e"      # тусклая бронза
GOLD = "#d4af37"        # древнее золото
GOLD_DIM = "#7a6320"    # потёртое золото
TEXT = "#e6dcc8"        # старый пергамент
DIM = "#7d7059"         # пепел
RED = "#a82419"         # запекшаяся кровь
RED_BRIGHT = "#e03c28"  # свежая кровь / огонь
EMBER = "#d96b27"       # тлеющий уголь

# ==================== ТЕКСТЫ: НОРМАЛЬНЫЙ И БРАТСКИЙ ====================

TEXTS = {
    "normal": {
        "title": "⸸ ДРАКОНЫ: ПЕПЕЛ И ПЛАМЯ ⸸",
        "streak": "Павших владык: {n}",
        "rage_label": "ПЫЛ КЛИНКА",
        "boss_hp": "{hp} / {mx}",
        "player_hp": "{hp} / {mx}",
        "frozen_status": "  ❄ окоченение",
        "hexed_status": "  🌑 проклятие",
        "phase": "Фаза {n}",
        "charging": "⚠ НАБИРАЕТ ВОЗДУХ — ЗАЩИЩАЙСЯ!",
        "enraged": "⚡ ЯРОСТЬ ПРОБУДИЛАСЬ",
        "verdict_idle": "Брось кости, странник",
        "verdict_rolling": "судьба решается...",
        "crit_success_verdict": "✦ {d1} + {d2} = {total}   ДВАЖДЫ ДВАДЦАТЬ ✦",
        "crit_fail_verdict": "☠ {d1} + {d2} = {total}   ДВАЖДЫ ЕДИНИЦА ☠",
        "plain_verdict": "{d1} + {d2} = {total}",
        "act_attack": "Удар клинка", "act_special": "Удар пепла",
        "btn_attack": "⚔ Клинок", "btn_special": "🔥 Пепел",
        "btn_defend": "🛡 Щит", "btn_potion": "🏺 Фляга",
        "btn_new": "🕯 Новый круг", "btn_lang": "🗣 Братский",
        "intro": "У врат логова. Кости в руке. Пепел помнит каждое имя.",
        "new_boss_header": "══════ ИЗ ТУМАНА ЯВИЛСЯ ВРАГ ══════",
        "shield_up": "Щит поднят. Удар владыки будет смягчён.",
        "frozen_turn": "❄ Окоченение сковало тело — ход потерян.",
        "potion": "Из фляги выпит огонь: +{heal} HP.",
        "no_potion": "Фляги пусты. Осталась лишь сталь.",
        "dodge": "Тень ускользнула между мигом и мгновением — промах.",
        "crit_fail_strike": "Двойная единица. Клинок пал во прах.",
        "crit_success_strike": "Кости: {d1} и {d2} — ДВАЖДЫ ДВАДЦАТЬ! "
                               "{name} получает {dmg} урона!",
        "normal_strike": "Кости: {d1}+{d2} = {total} × {mult} → {dmg} урона ({name}).",
        "phase2": "⚡ {name} пробуждает вторую сущность. Ярость усилила его!",
        "elder_heal": "Древний впитывает жар недр: +{heal} HP.",
        "breath_block": "Щит принял пламя на себя. Ты невредим.",
        "breath_hit": "{name} исторгает пламя: −{dmg} HP!",
        "boss_hit": "{name} наносит удар: −{dmg} HP.",
        "shield_block": "Щит погасил удар: −{dmg} HP.",
        "shadow_crit": "Клинок тьмы нашёл цель. Двойная боль!",
        "poison_apply": "☠ Яд течёт в жилах. Три хода угасания.",
        "freeze_apply": "❄ Стужа проникает в кости. Следующий ход потерян.",
        "breath_charge": "⚠ Владыка пламени набирает воздух. Стань за щитом!",
        "elder_charge": "⚠ Древний черпает пламя самых глубин. Укройся!",
        "poison_tick": "☠ Яд угасает в ранах: −4 HP (осталось ходов: {n}).",
        "storm_crit": "⚡ Молния бьёт вторично! Гроза не отпускает.",
        "lifesteal_heal": "{name} впитывает твою кровь: +{heal} HP.",
        "regen_tick": "{name} зарастает чешуёй: +{heal} HP.",
        "regen_broken": "Крит сломал возрождение чешуи на ход!",
        "hex_apply": "🌑 Проклятие пало на твой клинок: следующий удар оскудеет.",
        "hexed_strike": "Проклятие истощило клинок: множитель ×1.",
        "victory": "{name} пал. Его душа — твоя.",
        "defeat": "Пепел вернётся к пеплу. Начинается новый круг.",
        "bonfire": "Ты у костра. Раны затянулись, фляги наполнены.",
        "no_potion_bonus": "Ты не притронулся к флягам — фляга углубилась! "
                           "Теперь их: {mx}.",
        "ov_win": "ВЕЛИКИЙ ВРАГ ПОВЕРЖЕН",
        "ov_lose": "ТЫ УМЕР",
        "ov_lose_sub": "Пепел помнит твоё имя",
        "ov_bonfire": "КОСТЁР ЗАЖЖЁН",
        "ov_bonfire_sub": "силы восстановлены · фляги наполнены",
        "ov_new": "НОВЫЙ КРУГ",
        "ov_new_sub": "судьба даёт ещё один шанс",
    },
    "bro": {
        "title": "⸸ ДРАКОНЫ: ПЕПЕЛ БРАТ ⸸",
        "streak": "Задушено дедов: {n}",
        "rage_label": "ПЫЛ БРАТА",
        "boss_hp": "{hp} / {mx}",
        "player_hp": "{hp} / {mx}",
        "frozen_status": "  ❄ вмерзл чел",
        "hexed_status": "  🌑 сглаз висит",
        "phase": "Раунд {n}",
        "charging": "⚠ ВОЗДУХ БЕРЁТ — ЩИТ БРАТ ЩИТ!",
        "enraged": "⚡ ОЗАРИЛСЯ БРАТ БЕГИ",
        "verdict_idle": "гоу кости братан не тяни кота",
        "verdict_rolling": "судьба кайфует лее...",
        "crit_success_verdict": "✦ {d1} + {d2} = {total}   ДВАЖДЫ ДВАДЦАТЬ ЛЕЕЕ! ✦",
        "crit_fail_verdict": "☠ {d1} + {d2} = {total}   ЕДИНИЦЫ КАПЕЦ БРАТ ☠",
        "plain_verdict": "{d1} + {d2} = {total} чел",
        "act_attack": "тык", "act_special": "тык пеплом",
        "btn_attack": "⚔ Тыкнуть", "btn_special": "🔥 По мощной",
        "btn_defend": "🛡 Закрыться", "btn_potion": "🏺 Хлебнуть",
        "btn_new": "🕯 По новой, брат", "btn_lang": "🗣 Нормально",
        "intro": "лее братан ты у логова кости в руках пепел всё помнит погнали",
        "new_boss_header": "══════ ИЗ ТУМАНА ТИП ПРИШЁЛ ══════",
        "shield_up": "щит поднял братан теперь держи как мужик",
        "frozen_turn": "❄ вмерзл чел ход улетел в никуда",
        "potion": "хлебнул фляжку братан: +{heal} HP жиза",
        "no_potion": "фляжки пустые чел терпи как мужик",
        "dodge": "чел растворился в воздухе как твоя стипуха — мимо тыкнул",
        "crit_fail_strike": "две единицы брат КАПЕЦ меч в пол улетел кринж.",
        "crit_success_strike": "ЛЕЕЕ {d1} и {d2} ДВАЖДЫ ДВАДЦАТКА! "
                               "{name} получил {dmg} В ДЫРУ ДРАКОН КАПУТ!",
        "normal_strike": "{d1}+{d2} = {total} × {mult} → {dmg} урона ({name}) братан.",
        "phase2": "⚡ {name} ОЗАРИЛСЯ БРАТ ВТОРОЙ РАУНД ДЕРЖИСЬ чел стал злее!",
        "elder_heal": "древний дед себе {heal} HP накинул из печки читер еще тот.",
        "breath_block": "щит съел пламя братан красавчик на изи.",
        "breath_hit": "{name} ДУНУЛ братан: −{dmg} HP ЭТО БЫЛО БОЛЬНО!",
        "boss_hit": "{name} дал по башке: −{dmg} HP.",
        "shield_block": "щит порешал удар: −{dmg} HP брат.",
        "shadow_crit": "удар ИЗ ТЬМЫ лее двойной урон кринж!",
        "poison_apply": "☠ чел тебя отравил три хода терпи жиза.",
        "freeze_apply": "❄ мороз руки сковал ход мимо чел ну такое.",
        "breath_charge": "⚠ дед воздух берёт ЩИТ ПОДНИМАЙ БРАТ СРОЧНО!",
        "elder_charge": "⚠ древний дед тянет пламя С ГЛУБИН СЕЙЧАС БУДЕТ БОЛЬНО!",
        "poison_tick": "☠ яд грызёт чел: −4 HP (ходов: {n}) терпи братишка.",
        "storm_crit": "⚡ молния ДОБИЛА брат гроза не отпускает чел!",
        "lifesteal_heal": "{name} твою кровь хлебнул: +{heal} HP вампир.",
        "regen_tick": "{name} чешую наращивает: +{heal} HP читер брат.",
        "regen_broken": "крит сломал чешую на ход красавчик!",
        "hex_apply": "🌑 сглаз на клинок упал следующий тык слабый будет брат.",
        "hexed_strike": "сглаз высосал тык: множитель ×1 обидно брат.",
        "victory": "{name} КАПУТ ЛЕЕЕ душа твоя теперь брат.",
        "defeat": "капец чел ты умер пепел к пеплу новый круг пошёл братан.",
        "bonfire": "у костра братишка раны затянулись фляжки полные жиза.",
        "no_potion_bonus": "ни глотка из фляжки брат ФЛЯЖКА СТАЛА ГЛУБЖЕ! "
                           "теперь их: {mx} респект.",
        "ov_win": "ВЕЛИКИЙ ДЕД ЗАДУШЕН",
        "ov_lose": "ТЫ КАПУТ",
        "ov_lose_sub": "пепел запомнил тебя братан",
        "ov_bonfire": "КОСТЁР БРАТ",
        "ov_bonfire_sub": "раны затянули · фляжки налили жиза",
        "ov_new": "НОВЫЙ КРУГ БРАТ",
        "ov_new_sub": "судьба даёт ещё шанс чел гоу",
    },
}

ABILITY_NAMES = {
    "normal": {
        "poison": "ЯД", "breath": "ПЛАМЯ НЕДР",
        "freeze": "СТУЖА", "dodge": "ТЕНЬ",
        "elder": "ГНЕВ ДРЕВНЕГО", "storm": "ГРОЗОВОЙ ЗОВ",
        "lifesteal": "КРОВОПИЙЦА", "regen": "ВОЗРОЖДЕНИЕ",
        "hex": "ПРОКЛЯТИЕ",
    },
    "bro": {
        "poison": "ЯД ЕСТЬ", "breath": "ПЛАМЯ ИЗ ПЕЧКИ",
        "freeze": "ВМЕРЗНЕТ", "dodge": "УЛЕТЕЛ В ТЕНЬ",
        "elder": "ГНЕВ ДРЕВНЕГО ДЕДА", "storm": "МОЛНИИ БЬЮТ",
        "lifesteal": "КРОВЬ ПЬЁТ", "regen": "ЛЕЧИТСЯ ЧЕЛ",
        "hex": "СГЛАЗИЛ",
    },
}

# ==================== БОССЫ ====================

BOSSES = [
    {
        "name": "Зелёный виверн", "name_bro": "Ядовитый тип",
        "desc": "Страж туманных топей. Мелок, но ядовит.",
        "desc_bro": "мелкий тип но с ядом брат смотри",
        "hp": 90, "dmg": (9, 15),
        "ability": "poison",
    },
    {
        "name": "Красный дракон", "name_bro": "Огненный дед",
        "desc": "Владыка пламени. Копит жар для дыхания.",
        "desc_bro": "дед с огнём воздух берёт потом дует — больно брат",
        "hp": 130, "dmg": (12, 19),
        "ability": "breath",
    },
    {
        "name": "Ледяной дракон", "name_bro": "Морозный чел",
        "desc": "Стужа его нутра сковывает сталь и плоть.",
        "desc_bro": "чел с морозом руки сковать может брат аккуратнее",
        "hp": 150, "dmg": (11, 17),
        "ability": "freeze",
    },
    {
        "name": "Тень-дракон", "name_bro": "Тенистый чел",
        "desc": "Он — миг между мгновениями.",
        "desc_bro": "чел растворяется как твоя стипуха в начале семестра",
        "hp": 120, "dmg": (13, 21),
        "ability": "dodge",
    },
    {
        "name": "Древний дракон", "name_bro": "Древний дед",
        "desc": "Первый из владык. Не буди его гнев.",
        "desc_bro": "дед дедов брат не зли его ВООБЩЕ кринж будет",
        "hp": 200, "dmg": (14, 24),
        "ability": "elder",
    },
    {
        "name": "Грозовой дракон", "name_bro": "Громовый чел",
        "desc": "В его чешуе живёт гроза. Молнии бьют дважды.",
        "desc_bro": "в нём гроза живёт брат молнии бьют по два раза",
        "hp": 140, "dmg": (12, 18),
        "ability": "storm",
    },
    {
        "name": "Кровавый дракон", "name_bro": "Кровосос чел",
        "desc": "Пьёт чужую жизнь, чтобы жить вечно.",
        "desc_bro": "пьёт твою кровь чтобы жить брат вампир драконий",
        "hp": 130, "dmg": (10, 18),
        "ability": "lifesteal",
    },
    {
        "name": "Изумрудный дракон", "name_bro": "Изумрудный дед",
        "desc": "Его чешуя зарастает быстрее, чем ты успеваешь рубить.",
        "desc_bro": "чешуя зарастает брат руби быстрее иначе зависнешь",
        "hp": 160, "dmg": (10, 15),
        "ability": "regen",
    },
    {
        "name": "Сумрачный дракон", "name_bro": "Сумрачный тип",
        "desc": "Шепчет проклятия сквозь туман. Берегись сглаза.",
        "desc_bro": "шепчет проклятия брат сглаз словит — беда",
        "hp": 110, "dmg": (11, 16),
        "ability": "hex",
    },
]

AVATARS = {
    "poison":    ("🐉", "#14210c", "#84bd48"),
    "breath":    ("🐲", "#2b1608", "#e87a38"),
    "freeze":    ("🐉", "#0d1f2d", "#5cb3eb"),
    "dodge":     ("🐉", "#1c102b", "#9b6be0"),
    "elder":     ("🐲", "#2b220a", "#e3b938"),
    "storm":     ("🐲", "#26230d", "#f5df4d"),
    "lifesteal": ("🐉", "#2b0b11", "#e6455d"),
    "regen":     ("🐲", "#0d2b1c", "#45d988"),
    "hex":       ("🐉", "#16161f", "#a799c2"),
}


def scale_boss(base, victories):
    k = 1 + 0.08 * victories
    return {
        "name": base["name"], "name_bro": base["name_bro"],
        "desc": base["desc"], "desc_bro": base["desc_bro"],
        "ability": base["ability"],
        "hp": int(base["hp"] * k),
        "dmg": (int(base["dmg"][0] * k), int(base["dmg"][1] * k)),
    }


def spawn_boss(victories):
    boss = scale_boss(random.choice(BOSSES), victories)
    boss.update({
        "max_hp": boss["hp"],
        "turn": 0,
        "charging": False,
        "phase": 1,
        "enraged": False,
        "healed": False,
        "regen_off": False,
    })
    return boss


def roll_2d20():
    d1, d2 = random.randint(1, 20), random.randint(1, 20)
    if d1 == 20 and d2 == 20:
        return d1, d2, "crit_success", 3
    if d1 == 1 and d2 == 1:
        return d1, d2, "crit_fail", 0
    return d1, d2, "normal", 2


# ==================== ВИДЖЕТ: КОВАНАЯ РАМКА ====================

class GothicPanel(tk.Frame):
    """Панель с кованой бронзовой рамкой и золотыми заклёпками по углам."""

    def __init__(self, master, bg=PANEL, border=BORDER, rivet=GOLD_DIM, **kw):
        super().__init__(master, bg=bg, highlightbackground=border,
                         highlightthickness=1, **kw)
        self.rivet_color = rivet
        self.bind("<Configure>", self._draw_rivets)
        self.rivets = []

    def _draw_rivets(self, event=None):
        for r in self.rivets:
            r.destroy()
        self.rivets.clear()
        w, h = self.winfo_width(), self.winfo_height()
        if w < 20 or h < 20:
            return
        coords = [(3, 3), (w - 7, 3), (3, h - 7), (w - 7, h - 7)]
        for x, y in coords:
            dot = tk.Frame(self, width=4, height=4, bg=self.rivet_color)
            dot.place(x=x, y=y)
            self.rivets.append(dot)


# ==================== ВИДЖЕТ: КУБИК D20 ====================

class D20(tk.Canvas):
    """Двадцатигранник с эффектом гравировки и свечением."""

    def __init__(self, master, size=92):
        super().__init__(master, width=size, height=size,
                         bg=BG, highlightthickness=0)
        self.size = size
        self._draw(20, BORDER, GOLD_DIM)

    def _draw(self, value, edge, text_color=GOLD):
        self.delete("all")
        c = self.size / 2
        r = self.size / 2 - 6

        pts_outer = [(c + (r + 3) * math.cos(math.radians(30 + 60 * i)),
                      c - (r + 3) * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
        self.create_polygon(pts_outer, fill="#040302", outline="#241d11", width=1)

        pts = [(c + r * math.cos(math.radians(30 + 60 * i)),
                c - r * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
        self.create_polygon(pts, fill=PANEL2, outline=edge, width=2)

        r_in = r * 0.56
        tri = [(c + r_in * math.cos(math.radians(90 + 120 * i)),
                c - r_in * math.sin(math.radians(90 + 120 * i))) for i in range(3)]
        self.create_polygon(tri, fill="#14100b", outline=edge, width=1)

        self.create_line(pts[0], pts[1], tri[0], fill=edge)
        self.create_line(pts[2], pts[3], tri[1], fill=edge)
        self.create_line(pts[4], pts[5], tri[2], fill=edge)
        for i in range(3):
            self.create_line(pts[(i * 2) % 6], tri[i], fill=edge)
            self.create_line(pts[(i * 2 + 1) % 6], tri[i], fill=edge)

        self.create_text(c + 1, c + 1, text=str(value),
                         font=("Georgia", 22, "bold"), fill="#000000")
        self.create_text(c, c, text=str(value),
                         font=("Georgia", 22, "bold"), fill=text_color)

    def roll(self, final, color, on_done=None):
        self._spin(final, color, 12, on_done)

    def _spin(self, final, color, frames, on_done):
        if frames > 0:
            self._draw(random.randint(1, 20), GOLD_DIM, DIM)
            try:
                self.after(38, lambda: self._spin(final, color,
                                                  frames - 1, on_done))
            except tk.TclError:
                pass
        else:
            txt_col = GOLD if color == GOLD else (RED_BRIGHT if color == RED else TEXT)
            self._draw(final, color, txt_col)
            if on_done:
                on_done()


# ==================== ВИДЖЕТ: АВАТАР ДРАКОНА ====================

class DragonAvatar(tk.Canvas):
    """Рунический медальон с драконом и частицами стихии."""

    def __init__(self, master, size=132):
        super().__init__(master, width=size, height=size,
                         bg=PANEL, highlightthickness=0)
        self.size = size
        self.emoji, self.aura_dim, self.aura = AVATARS["breath"]
        self.flash = False
        self.t = 0
        self.tick()

    def set_dragon(self, ability):
        self.emoji, self.aura_dim, self.aura = AVATARS[ability]

    def set_flash(self, on):
        self.flash = on

    def tick(self):
        self.t += 1
        self.delete("all")
        c = self.size / 2
        pulse = 4 * math.sin(self.t / 5)
        r = 46 + pulse

        outline = self.aura
        if self.flash and (self.t // 4) % 2 == 0:
            outline = "#fff2cc"

        self.create_oval(c - 60, c - 60, c + 60, c + 60,
                         outline=BORDER, width=1)
        for i in range(8):
            ang = math.radians(i * 45 + self.t * 0.8)
            x1, y1 = c + 56 * math.cos(ang), c + 56 * math.sin(ang)
            x2, y2 = c + 62 * math.cos(ang), c + 62 * math.sin(ang)
            self.create_line(x1, y1, x2, y2, fill=GOLD_DIM, width=1)

        self.create_oval(c - r, c - r, c + r, c + r,
                         fill=self.aura_dim, outline=outline, width=2)

        self.create_text(c, c - 2, text=self.emoji,
                         font=("Segoe UI Emoji", 52))
        try:
            self.after(55, self.tick)
        except tk.TclError:
            pass


# ==================== ИГРОВОЕ ОКНО ====================

class DragonGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("⸸ ДРАКОНЫ: ПЕПЕЛ И ПЛАМЯ ⸸")
        self.configure(bg=BG)
        self.geometry("680x820")
        self.minsize(640, 760)
        self.resizable(True, True)
        self.option_add("*Font", ("Georgia", 10))

        self.lang = "normal"
        self.victories = 0
        self.player = {}
        self.boss = None
        self.busy = False
        self.last_roll = None
        self.overlay = None
        self._last_fight_clean = False
        self.ticks = 0
        self.embers = []

        self._build_ui()
        self.new_game()
        self.animate_bars()
        self.animate_embers()

    def tr(self, key, **kw):
        return TEXTS[self.lang][key].format(**kw)

    def boss_name(self):
        b = self.boss
        return b["name_bro"] if self.lang == "bro" else b["name"]

    def boss_desc(self):
        b = self.boss
        return b["desc_bro"] if self.lang == "bro" else b["desc"]

    def _build_ui(self):
        self.stage = tk.Frame(self, bg=BG)
        self.stage.place(x=0, y=0, relwidth=1, relheight=1)

        self.embers_cv = tk.Canvas(self.stage, bg=BG, highlightthickness=0)
        self.embers_cv.place(x=0, y=0, relwidth=1, relheight=1)

        header = tk.Frame(self.stage, bg=PANEL, height=52,
                          highlightbackground=BORDER, highlightthickness=1)
        header.pack(fill="x", padx=12, pady=(10, 0))
        header.pack_propagate(False)

        self.title_lbl = tk.Label(header, font=("Georgia", 15, "bold"),
                                  fg=GOLD, bg=PANEL)
        self.title_lbl.pack(side="left", padx=16)

        self.streak_lbl = tk.Label(header, font=("Georgia", 11, "italic"),
                                   fg=TEXT, bg=PANEL)
        self.streak_lbl.pack(side="right", padx=16)

        boss_panel = GothicPanel(self.stage, bg=PANEL, padx=12, pady=10)
        boss_panel.pack(fill="x", padx=12, pady=(10, 0))

        self.avatar = DragonAvatar(boss_panel, 132)
        self.avatar.pack(side="left", padx=(4, 16))

        info = tk.Frame(boss_panel, bg=PANEL)
        info.pack(side="left", fill="both", expand=True, pady=4)

        self.boss_lbl = tk.Label(info, font=("Georgia", 14, "bold"),
                                 fg=RED_BRIGHT, bg=PANEL, anchor="w")
        self.boss_lbl.pack(fill="x")

        self.phase_lbl = tk.Label(info, font=("Georgia", 9, "bold"),
                                  fg=DIM, bg=PANEL, anchor="w")
        self.phase_lbl.pack(fill="x", pady=(2, 6))

        self.boss_bar = self._bar(info, 440, PANEL, "#3b0c08", RED_BRIGHT, height=22)
        self.boss_num = self._bar_label(info, PANEL)

        dice_box = GothicPanel(self.stage, bg="#0d0b09", padx=10, pady=8)
        dice_box.pack(fill="x", padx=12, pady=(10, 0))

        dice_inner = tk.Frame(dice_box, bg="#0d0b09")
        dice_inner.pack()

        self.dice = [D20(dice_inner, 90), D20(dice_inner, 90)]
        self.dice[0].configure(bg="#0d0b09")
        self.dice[1].configure(bg="#0d0b09")
        self.dice[0].pack(side="left", padx=28)
        self.dice[1].pack(side="left", padx=28)

        self.verdict = tk.Label(dice_box, font=("Georgia", 11, "bold"),
                                fg=DIM, bg="#0d0b09")
        self.verdict.pack(pady=(2, 0))

        player_panel = GothicPanel(self.stage, bg=PANEL, padx=10, pady=8)
        player_panel.pack(fill="x", padx=12, pady=(10, 0))

        self.player_bar = self._bar(player_panel, 610, PANEL, "#4a1e0a", EMBER, height=18)
        self.player_num = self._bar_label(player_panel, PANEL)

        self.rage_bar = self._bar(player_panel, 610, PANEL, "#3b2d08", GOLD, height=14)
        self.rage_num = self._bar_label(player_panel, PANEL)

        self.arena = tk.Canvas(self.stage, width=656, height=34, bg=BG,
                               highlightthickness=0)
        self.arena.pack()

        btns = tk.Frame(self.stage, bg=BG)
        btns.pack(side="bottom", fill="x", padx=12, pady=(6, 12))
        self.btns = {}

        for i, key in enumerate(["attack", "special", "defend",
                                 "potion", "lang", "new"]):
            b = tk.Button(btns, command=getattr(self, "on_" + key),
                          bg=PANEL2, fg=TEXT, activebackground="#2e2416",
                          activeforeground=GOLD, relief="ridge", bd=2,
                          highlightbackground=BORDER,
                          font=("Georgia", 10, "bold"), padx=4, pady=9,
                          cursor="hand2")
            b.grid(row=0, column=i, padx=3, sticky="ew")
            btns.columnconfigure(i, weight=1)
            b.bind("<Enter>", lambda e, b=b: self._hover_btn(b, True))
            b.bind("<Leave>", lambda e, b=b: self._hover_btn(b, False))
            self.btns[key] = b

        log_frame = GothicPanel(self.stage, bg=PANEL, padx=4, pady=4)
        log_frame.pack(side="bottom", fill="both", expand=True, padx=12)

        self.log = tk.Text(log_frame, bg=PANEL, fg=TEXT,
                           font=("Georgia", 10), state="disabled",
                           wrap="word", relief="flat", padx=10, pady=6,
                           insertbackground=GOLD, selectbackground=BORDER)
        self.log.pack(fill="both", expand=True)

        for tag, color in [("crit", GOLD), ("bad", RED_BRIGHT),
                           ("heal", "#e88b3a"), ("info", DIM),
                           ("boss", "#c4743b")]:
            self.log.tag_config(tag, foreground=color)

    def _hover_btn(self, btn, entering):
        if str(btn["state"]) == "disabled":
            return
        if entering:
            btn.config(bg="#2b2114", fg=GOLD)
        else:
            btn.config(bg=PANEL2, fg=TEXT)

    def _bar(self, parent, width, bg, dark, light, height=20):
        canvas = tk.Canvas(parent, width=width, height=height, bg="#080706",
                           highlightthickness=1,
                           highlightbackground=BORDER)
        canvas.pack(pady=(3, 0), padx=6, fill="x")
        canvas.dark, canvas.light, canvas.h = dark, light, height
        canvas.ratio = 1.0
        canvas.target = 1.0
        return canvas

    def _bar_label(self, parent, bg, prefix=""):
        lbl = tk.Label(parent, text=prefix, font=("Georgia", 9),
                       fg=DIM, bg=bg, anchor="w")
        lbl.pack(fill="x", padx=8, pady=(1, 2))
        return lbl

    def animate_bars(self):
        try:
            self.ticks += 1
            for bar in (self.boss_bar, self.player_bar, self.rage_bar):
                w = bar.winfo_width() or 500
                h = bar.h
                bar.ratio += (bar.target - bar.ratio) * 0.18
                if abs(bar.target - bar.ratio) < 0.004:
                    bar.ratio = bar.target
                bar.delete("all")

                color = bar.light if bar.ratio > 0.25 else bar.dark
                outline = BORDER
                if bar is self.boss_bar and bar.target <= 0.2:
                    if (self.ticks // 5) % 2 == 0:
                        outline = GOLD

                fill_w = w * bar.ratio
                if fill_w > 0:
                    bar.create_rectangle(0, 0, fill_w, h, fill=color, outline="")
                    highlight = self._mix(color, "#ffffff", 0.22)
                    bar.create_rectangle(0, 1, fill_w, max(3, h // 3),
                                         fill=highlight, outline="")
                    shadow = self._mix(color, "#000000", 0.35)
                    bar.create_rectangle(0, h - 3, fill_w, h,
                                         fill=shadow, outline="")

                for i in range(1, 4):
                    x = w * i / 4
                    bar.create_line(x, 0, x, h, fill="#080706", width=2)
                    bar.create_line(x + 1, 2, x + 1, h - 2, fill=GOLD_DIM, width=1)

                bar.create_rectangle(0, 0, w - 1, h - 1, outline=outline)
            self.after(16, self.animate_bars)
        except tk.TclError:
            pass

    def animate_embers(self):
        try:
            cv = self.embers_cv
            cv.delete("all")
            w = cv.winfo_width() or 680
            h = cv.winfo_height() or 820
            if len(self.embers) < 32 and random.random() < 0.45:
                self.embers.append({
                    "x": random.uniform(0, w), "y": h + 10,
                    "r": random.uniform(1.0, 2.8),
                    "vy": random.uniform(0.35, 1.2),
                    "vx": random.uniform(-0.3, 0.3),
                    "hot": random.random() < 0.35,
                })
            alive = []
            for e in self.embers:
                e["y"] -= e["vy"]
                e["x"] += e["vx"] + math.sin(e["y"] / 28) * 0.2
                if e["y"] > -12:
                    alive.append(e)
                    k = max(0.0, min(1.0, e["y"] / h))
                    base = "#ff8c38" if e["hot"] else "#7a3b14"
                    color = self._mix(BG, base, 0.4 + 0.6 * (1 - k))
                    cv.create_oval(e["x"] - e["r"], e["y"] - e["r"],
                                   e["x"] + e["r"], e["y"] + e["r"],
                                   fill=color, outline="")
            self.embers = alive
            self.after(45, self.animate_embers)
        except tk.TclError:
            pass

    def shake(self, power=9, n=8):
        def jitter(i=0):
            if not self.stage.winfo_exists():
                return
            if i >= n:
                self.stage.place_configure(x=0, y=0)
                return
            self.stage.place_configure(x=random.randint(-power, power),
                                       y=random.randint(-power // 2, power // 2))
            try:
                self.after(28, lambda: jitter(i + 1))
            except tk.TclError:
                pass
        jitter()

    def flash(self, color, steps=4, delay=38):
        c = tk.Canvas(self.stage, bg=color, highlightthickness=0)
        c.place(x=0, y=0, relwidth=1, relheight=1)

        def fade(i=0):
            if not c.winfo_exists():
                return
            if i <= steps:
                c.config(bg=self._mix(color, BG, i / steps))
                try:
                    c.after(delay, lambda: fade(i + 1))
                except tk.TclError:
                    pass
            else:
                c.destroy()
        fade()

    @staticmethod
    def _mix(c1, c2, k):
        a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
        b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
        return "#" + "".join(f"{round(x + (y - x) * k):02x}"
                             for x, y in zip(a, b))

    def log_write(self, text, tag=None):
        self.log.config(state="normal")
        if tag:
            self.log.insert("end", text + "\n", tag)
        else:
            self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def popup(self, text, color, side, big=False):
        x = 110 if side == "player" else 540
        shadow = self.arena.create_text(
            x + 1, 21, text=text, fill="#000000",
            font=("Georgia", 19 if big else 15, "bold"))
        item = self.arena.create_text(
            x, 20, text=text, fill=color,
            font=("Georgia", 19 if big else 15, "bold"))

        def rise(step=0):
            if step < 18:
                self.arena.move(shadow, 0, -1.0)
                self.arena.move(item, 0, -1.0)
                try:
                    self.after(32, lambda: rise(step + 1))
                except tk.TclError:
                    pass
            else:
                self.arena.delete(shadow)
                self.arena.delete(item)
        rise()

    def set_buttons(self, enabled):
        for key in ("attack", "defend", "potion"):
            btn = self.btns[key]
            btn.config(state="normal" if enabled else "disabled")
            btn.config(bg=PANEL2 if enabled else "#0f0d0a")
        if not enabled:
            self.btns["special"].config(state="disabled", bg="#0f0d0a", fg=DIM)

    def update_button_labels(self):
        self.btns["attack"].config(text=self.tr("btn_attack"))
        self.btns["special"].config(text=self.tr("btn_special"))
        self.btns["defend"].config(text=self.tr("btn_defend"))
        self.btns["potion"].config(text=self.tr("btn_potion"))
        self.btns["new"].config(text=self.tr("btn_new"))
        self.btns["lang"].config(text=self.tr("btn_lang"))
        self.title_lbl.config(text=self.tr("title"))
        self.rage_num.config(text=self.tr("rage_label"))

    def update_verdict(self):
        if self.last_roll is None:
            self.verdict.config(text=self.tr("verdict_idle"), fg=DIM)
            return
        d1, d2, kind = self.last_roll
        total = d1 + d2
        if kind == "crit_success":
            self.verdict.config(
                text=self.tr("crit_success_verdict", d1=d1, d2=d2, total=total),
                fg=GOLD)
        elif kind == "crit_fail":
            self.verdict.config(
                text=self.tr("crit_fail_verdict", d1=d1, d2=d2, total=total),
                fg=RED_BRIGHT)
        else:
            self.verdict.config(
                text=self.tr("plain_verdict", d1=d1, d2=d2, total=total),
                fg=TEXT)

    def clear_overlay(self):
        if self.overlay:
            self.overlay.destroy()
            self.overlay = None

    def show_overlay(self, title, subtitle, color,
                     persistent=False, duration=1900, then=None):
        self.clear_overlay()
        ov = tk.Canvas(self, bg="#040302", highlightthickness=0)
        ov.place(x=0, y=0, relwidth=1, relheight=1)
        self.tk.call("raise", ov._w)

        w = self.winfo_width() or 680
        h = self.winfo_height() or 820
        cx, cy = w / 2, h / 2

        ov.create_rectangle(0, cy - 68, w, cy + 68,
                            fill="#0a0806", outline="")
        line1 = ov.create_line(80, cy - 68, w - 80, cy - 68, fill="#040302", width=1)
        line2 = ov.create_line(80, cy + 68, w - 80, cy + 68, fill="#040302", width=1)

        t1 = ov.create_text(cx, cy - 12, text=title,
                            font=("Georgia", 30, "bold"),
                            fill="#0a0806", justify="center")
        t2 = ov.create_text(cx, cy + 34, text=subtitle,
                            font=("Georgia", 13, "italic"),
                            fill="#0a0806", justify="center")
        self.overlay = ov

        def fade_in(n=0):
            if not ov.winfo_exists():
                return
            if n <= 12:
                k = n / 12
                ov.itemconfig(t1, fill=self._mix("#0a0806", color, k))
                ov.itemconfig(t2, fill=self._mix("#0a0806", DIM, k))
                b_col = self._mix("#0a0806", GOLD_DIM, k)
                ov.itemconfig(line1, fill=b_col)
                ov.itemconfig(line2, fill=b_col)
                ov.after(50, lambda: fade_in(n + 1))
            elif persistent:
                pass
            else:
                ov.after(duration, lambda: self._fade_out(ov, t1, t2, line1, line2,
                                                          color, then))

        fade_in()

    def _fade_out(self, ov, t1, t2, line1, line2, color, then):
        if not ov.winfo_exists():
            return

        def out(n=0):
            if not ov.winfo_exists():
                return
            if n <= 12:
                k = 1 - n / 12
                ov.itemconfig(t1, fill=self._mix("#0a0806", color, k))
                ov.itemconfig(t2, fill=self._mix("#0a0806", DIM, k))
                b_col = self._mix("#0a0806", GOLD_DIM, k)
                ov.itemconfig(line1, fill=b_col)
                ov.itemconfig(line2, fill=b_col)
                ov.after(42, lambda: out(n + 1))
            else:
                ov.destroy()
                if self.overlay is ov:
                    self.overlay = None
                if then:
                    then()

        out()

    def new_game(self):
        self.clear_overlay()
        self.victories = 0
        self.player = {
            "hp": 120, "max_hp": 120,
            "potions": 3, "max_potions": 3,
            "potions_used": 0,
            "rage": 0,
            "defending": False,
            "poison": 0,
            "frozen": False,
            "hexed": False,
        }
        self.spawn()
        self.log_write(self.tr("intro"), "info")

    def spawn(self):
        self.busy = False
        self.last_roll = None
        self.boss = spawn_boss(self.victories)
        self.avatar.set_dragon(self.boss["ability"])
        self.log_write(self.tr("new_boss_header"), "info")
        self.log_write(f"{self.boss_name()} — {self.boss_desc()}", "boss")
        self.update_button_labels()
        self.update_verdict()
        self.refresh()
        self.set_buttons(True)

    def refresh(self):
        b, p = self.boss, self.player
        self.streak_lbl.config(text=self.tr("streak", n=self.victories))

        self.boss_lbl.config(
            text=f"{self.boss_name()}  ·  {ABILITY_NAMES[self.lang][b['ability']]}")
        phase_text = self.tr("phase", n=b["phase"])
        if b["charging"]:
            phase_text += "  " + self.tr("charging")
            self.phase_lbl.config(fg=GOLD)
        elif b["enraged"]:
            phase_text += "  " + self.tr("enraged")
            self.phase_lbl.config(fg=RED_BRIGHT)
        else:
            self.phase_lbl.config(fg=DIM)
        self.phase_lbl.config(text=phase_text)
        self.avatar.set_flash(b["charging"])

        self.boss_bar.target = b["hp"] / b["max_hp"]
        self.boss_num.config(text=self.tr("boss_hp", hp=b["hp"], mx=b["max_hp"]))
        self.player_bar.target = p["hp"] / p["max_hp"]
        status = ""
        if p["frozen"]:
            status += self.tr("frozen_status")
        if p["hexed"]:
            status += self.tr("hexed_status")
        self.player_num.config(
            text=self.tr("player_hp", hp=p["hp"], mx=p["max_hp"]) + status)
        self.rage_bar.target = p["rage"] / 100
        self.rage_num.config(
            text=f"{self.tr('rage_label')}: {p['rage']}/100")
        self.btns["potion"].config(
            text=f"{self.tr('btn_potion')} {p['potions']}/{p['max_potions']}")

        spec_ready = (p["rage"] >= 100 and not self.busy)
        self.btns["special"].config(
            state="normal" if spec_ready else "disabled",
            bg=PANEL2 if spec_ready else "#0f0d0a",
            fg=GOLD if spec_ready else DIM
        )

    def player_turn(self, action):
        if self.busy or self.boss["hp"] <= 0 or self.player["hp"] <= 0:
            return
        self.busy = True
        self.set_buttons(False)

        if action == "defend":
            self.player["defending"] = True
            self.player["rage"] = min(100, self.player["rage"] + 10)
            self.log_write(self.tr("shield_up"), "info")
            self.refresh()
            self.after(600, self.enemy_turn)
            return

        if self.player["frozen"]:
            self.log_write(self.tr("frozen_turn"), "bad")
            self.player["frozen"] = False
            self.refresh()
            self.after(700, self.enemy_turn)
            return

        if action == "potion":
            if self.player["potions"] > 0:
                heal = random.randint(28, 45)
                self.player["hp"] = min(self.player["max_hp"],
                                        self.player["hp"] + heal)
                self.player["potions"] -= 1
                self.player["potions_used"] += 1
                self.popup(f"+{heal}", "#e88b3a", "player")
                self.log_write(self.tr("potion", heal=heal), "heal")
            else:
                self.log_write(self.tr("no_potion"), "bad")
            self.refresh()
            self.after(700, self.enemy_turn)
        else:
            self._strike(action == "special")

    def _strike(self, special):
        d1, d2, kind, mult = roll_2d20()
        color = {"crit_success": GOLD,
                 "crit_fail": RED_BRIGHT}.get(kind, GOLD_DIM)
        self.verdict.config(text=self.tr("verdict_rolling"), fg=DIM)
        current_boss = self.boss

        def settled():
            if self.boss is not current_boss or not self.busy:
                return
            self.last_roll = (d1, d2, kind)
            self.update_verdict()
            self._apply_strike(d1, d2, kind, mult, special)
            self.refresh()
            if self.boss["hp"] <= 0:
                self.victory()
            else:
                self.after(900, self.enemy_turn)

        self.dice[0].roll(d1, color)
        self.dice[1].roll(d2, color, on_done=settled)

    def _apply_strike(self, d1, d2, kind, mult, special):
        boss, p = self.boss, self.player
        total = d1 + d2

        if boss["ability"] == "dodge" and kind == "normal" and not special                 and random.random() < 0.25:
            self.log_write(self.tr("dodge"), "boss")
            return

        if special:
            mult = {"crit_success": 5, "crit_fail": 0, "normal": 3}[kind]
            p["rage"] = 0
            name = self.tr("act_special")
        else:
            p["rage"] = min(100, p["rage"] + 12)
            name = self.tr("act_attack")

        if p["hexed"]:
            p["hexed"] = False
            if kind == "normal":
                mult = 1
                self.log_write(self.tr("hexed_strike"), "bad")

        if kind == "crit_fail":
            self.log_write(self.tr("crit_fail_strike"), "bad")
            return
        if kind == "crit_success":
            dmg = total * mult
            self.log_write(self.tr("crit_success_strike", d1=d1, d2=d2,
                                   name=name, dmg=dmg), "crit")
            self.popup(f"КРИТ −{dmg}", GOLD, "boss", big=True)
            self.flash(GOLD)
            self.shake()
            if boss["ability"] == "regen":
                boss["regen_off"] = True
        else:
            dmg = total * mult
            self.log_write(self.tr("normal_strike", d1=d1, d2=d2, total=total,
                                   mult=mult, dmg=dmg, name=name), None)
            self.popup(f"−{dmg}", "#c4743b", "boss")

        boss["hp"] = max(0, boss["hp"] - dmg)
        self.check_phase()

    def check_phase(self):
        boss = self.boss
        if boss["phase"] == 1 and boss["hp"] <= boss["max_hp"] * 0.5:
            boss["phase"] = 2
            boss["enraged"] = True
            bonus = 1.3 if boss["ability"] == "elder" else 1.15
            boss["dmg"] = (int(boss["dmg"][0] * bonus),
                           int(boss["dmg"][1] * bonus))
            self.log_write(self.tr("phase2", name=self.boss_name()), "crit")
            self.flash(RED)
        if boss["ability"] == "elder" and boss["phase"] == 2                 and not boss.get("healed"):
            boss["healed"] = True
            heal = int(boss["max_hp"] * 0.15)
            boss["hp"] = min(boss["max_hp"], boss["hp"] + heal)
            self.log_write(self.tr("elder_heal", heal=heal), "boss")

    def enemy_turn(self):
        boss, p = self.boss, self.player
        if boss["hp"] <= 0 or p["hp"] <= 0:
            return
        boss["turn"] += 1

        if boss["charging"]:
            boss["charging"] = False
            if p["defending"]:
                self.log_write(self.tr("breath_block"), "heal")
            else:
                dmg = random.randint(int(boss["dmg"][1] * 1.6),
                                     int(boss["dmg"][1] * 2.2))
                self._take_damage(dmg, "hit")
                self.log_write(self.tr("breath_hit", name=self.boss_name(),
                                       dmg=dmg), "boss")
                self.flash(RED)
                self.shake(power=12, n=10)
        else:
            dmg = random.randint(*boss["dmg"])
            if boss["ability"] == "dodge" and random.random() < 0.25:
                dmg *= 2
                self.log_write(self.tr("shadow_crit"), "boss")
                self.shake()
            if p["defending"]:
                dmg = int(dmg * 0.3)
                self.log_write(self.tr("shield_block", dmg=dmg), "heal")
            else:
                self.log_write(self.tr("boss_hit", name=self.boss_name(),
                                       dmg=dmg), "boss")
            self._take_damage(dmg, "hit")
            if boss["ability"] == "lifesteal":
                heal = dmg // 3
                if heal > 0:
                    boss["hp"] = min(boss["max_hp"], boss["hp"] + heal)
                    self.log_write(self.tr("lifesteal_heal",
                                           name=self.boss_name(), heal=heal),
                                   "boss")
            if boss["ability"] == "storm" and p["hp"] > 0                     and random.random() < 0.3:
                dmg2 = random.randint(*boss["dmg"])
                if p["defending"]:
                    dmg2 = int(dmg2 * 0.3)
                    self.log_write(self.tr("shield_block", dmg=dmg2), "heal")
                else:
                    self.log_write(self.tr("storm_crit"), "boss")
                    self._take_damage(dmg2, "hit")
                    self.shake()
            self._ability()

        p["defending"] = False

        if boss["ability"] == "regen" and boss["hp"] > 0:
            if boss["regen_off"]:
                boss["regen_off"] = False
                self.log_write(self.tr("regen_broken"), "crit")
            else:
                heal = int(boss["max_hp"] * 0.03)
                boss["hp"] = min(boss["max_hp"], boss["hp"] + heal)
                self.log_write(self.tr("regen_tick", name=self.boss_name(),
                                       heal=heal), "boss")

        if p["poison"] > 0:
            p["poison"] -= 1
            self._take_damage(4, "poison", quiet=True)
            self.log_write(self.tr("poison_tick", n=p["poison"]), "bad")

        if p["hp"] <= 0:
            self.defeat()
        else:
            self.busy = False
            self.refresh()
            self.set_buttons(True)

    def _ability(self):
        boss, p = self.boss, self.player
        if boss["ability"] == "poison" and random.random() < 0.3:
            p["poison"] = 3
            self.log_write(self.tr("poison_apply"), "bad")
        elif boss["ability"] == "freeze" and random.random() < 0.25:
            p["frozen"] = True
            self.log_write(self.tr("freeze_apply"), "bad")
        elif boss["ability"] == "hex" and random.random() < 0.3:
            p["hexed"] = True
            self.log_write(self.tr("hex_apply"), "bad")
        elif boss["ability"] == "breath" and boss["turn"] % 3 == 0:
            boss["charging"] = True
            self.log_write(self.tr("breath_charge"), "crit")
        elif boss["ability"] == "elder" and boss["turn"] % 4 == 0:
            boss["charging"] = True
            self.log_write(self.tr("elder_charge"), "crit")

    def _take_damage(self, dmg, source, quiet=False):
        p = self.player
        p["hp"] = max(0, p["hp"] - dmg)
        if source == "hit":
            p["rage"] = min(100, p["rage"] + dmg // 3)
        if not quiet:
            self.popup(f"−{dmg}", RED_BRIGHT, "player")
        self.refresh()

    def victory(self):
        self.victories += 1
        p = self.player
        self._last_fight_clean = (p["potions_used"] == 0)
        self.log_write(self.tr("victory", name=self.boss_name()), "crit")
        self.set_buttons(False)
        self.show_overlay(self.tr("ov_win"), "", GOLD,
                          duration=1200, then=self.rest_at_bonfire)

    def rest_at_bonfire(self):
        p = self.player
        p["hp"] = p["max_hp"]
        p["potions"] = p["max_potions"]
        p["potions_used"] = 0
        p["rage"] = 0
        p["poison"] = 0
        p["frozen"] = False
        p["hexed"] = False
        p["defending"] = False
        self.log_write(self.tr("bonfire"), "heal")
        if self._last_fight_clean:
            p["max_potions"] += 1
            self.log_write(self.tr("no_potion_bonus", mx=p["max_potions"]),
                           "crit")
        self.show_overlay(self.tr("ov_bonfire"),
                          self.tr("ov_bonfire_sub"), GOLD,
                          duration=1200, then=self.spawn)

    def defeat(self):
        self.log_write(self.tr("defeat"), "bad")
        self.set_buttons(False)
        self._last_fight_clean = False
        self.show_overlay(self.tr("ov_lose"), self.tr("ov_lose_sub"),
                          RED_BRIGHT, duration=1400, then=self.new_game)

    def toggle_lang(self):
        self.lang = "bro" if self.lang == "normal" else "normal"
        self.update_button_labels()
        self.update_verdict()
        if self.boss:
            self.refresh()

    def on_attack(self):  self.player_turn("attack")
    def on_special(self): self.player_turn("special")
    def on_defend(self):  self.player_turn("defend")
    def on_potion(self):  self.player_turn("potion")
    def on_lang(self):    self.toggle_lang()
    def on_new(self):     self.new_game()


if __name__ == "__main__":
    DragonGame().mainloop()
