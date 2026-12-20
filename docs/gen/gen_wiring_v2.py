"""Генератор docs/rotator-wiring-v2-dm542.drawio (корень — mxGraphModel)."""
import sys
from xml.sax.saxutils import quoteattr

cells = []
PORT = "rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;fontSize={fs};strokeColor={sc};"


def box(id_, x, y, w, h, label, fill, stroke, extra="", fs=12):
    style = f"rounded=1;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};fontSize={fs};{extra}"
    cells.append(f'<mxCell id="{id_}" value={quoteattr(label)} style="{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def port(id_, x, y, label, w=90, h=28, fs=11, sc="#666666"):
    cells.append(f'<mxCell id="{id_}" value={quoteattr(label)} style="{PORT.format(fs=fs, sc=sc)}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def note(id_, x, y, w, h, label, fill="#f5f5f5", stroke="#666666", fs=11):
    style = (f"rounded=0;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};align=left;"
             f"verticalAlign=top;spacingLeft=6;spacingTop=3;fontSize={fs};")
    cells.append(f'<mxCell id="{id_}" value={quoteattr(label)} style="{style}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def text(id_, x, y, w, h, label, fs=11, extra=""):
    cells.append(f'<mxCell id="{id_}" value={quoteattr(label)} style="text;html=1;whiteSpace=wrap;align=left;fontSize={fs};{extra}" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')


def wire(id_, s, t, color, width=2, points=(), label="", extra=""):
    style = (f"edgeStyle=orthogonalEdgeStyle;html=1;endArrow=none;strokeWidth={width};strokeColor={color};"
             f"jumpStyle=arc;fontSize=10;{extra}")
    pts = ""
    if points:
        pts = '<Array as="points">' + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points) + "</Array>"
    cells.append(f'<mxCell id="{id_}" value={quoteattr(label)} style="{style}" edge="1" parent="1" source="{s}" target="{t}">'
                 f'<mxGeometry relative="1" as="geometry">{pts}</mxGeometry></mxCell>')


R12, R36, R9, R5, GND = "#CC0000", "#7B1FA2", "#FFB300", "#FF0000", "#000000"
EDGE_L = "exitX=1;exitY=0.5;entryX=0;entryY=0.5;"

text("title", 40, 5, 1540, 35,
     "<b>Ротатор ABPM8 v1.3.4 — схема распайки v2</b>: DM542 + XL6019 (36 В на мотор), "
     "светодиод 12 В через транзисторный ключ", fs=18)

# ---------- Питание ----------
box("bat", 40, 50, 240, 110, "<b>АКБ 12 В</b><br>бортовая сеть", "#fff2cc", "#d6b656",
    "align=left;spacingLeft=10;", fs=13)
port("bat_p", 190, 66, "+12 В", sc="#b85450")
port("bat_n", 190, 116, "− (масса)", sc="#000000")
box("fuse", 300, 62, 80, 36, "<b>FUSE1 5 А</b>", "#f8cecc", "#b85450", fs=11)
wire("w_bf", "bat_p", "fuse", R12, 3)

port("net12", 420, 120, "NET +12V_LED →", w=130, h=24, fs=10, sc="#b85450")

box("dc", 420, 170, 300, 100, "<b>DC/DC MP1584EN</b><br>12 → 9 В<br><i>только от 12 В!<br>(max вход 28 В)</i>",
    "#fff2cc", "#d6b656", fs=11)
port("dc_inp", 420, 180, "IN+", sc="#b85450")
port("dc_inn", 420, 230, "IN−")
port("dc_outp", 630, 180, "OUT+ 9 В", sc="#d79b00")
port("dc_outn", 630, 230, "OUT−")

box("xl", 420, 282, 300, 118,
    "<b>XL6019</b><br>повышающий<br>12 → 36 В<br><i>(или 24 В)</i>",
    "#e1bee7", "#7B1FA2", "align=right;spacingRight=10;", fs=11)
port("xl_inp", 420, 290, "IN+", sc="#b85450")
port("xl_inn", 420, 326, "IN−")
port("xl_outp", 440, 362, "OUT+ 36 В", w=80, fs=10, sc=R36)
port("xl_outn", 530, 362, "OUT−", w=80)

wire("w_f_dc", "fuse", "dc_inp", R12, 3, [(400, 80), (400, 194)], extra=EDGE_L)
wire("w_f_xl", "fuse", "xl_inp", R12, 3, [(400, 80), (400, 304)], label="12 В, ≥1 мм²", extra=EDGE_L)
wire("w_f_led", "fuse", "net12", R12, 2, [(400, 80), (400, 132)], extra=EDGE_L)
wire("w_n_dc", "bat_n", "dc_inn", GND, 3, [(295, 130), (295, 244)], extra=EDGE_L)
wire("w_n_xl", "bat_n", "xl_inn", GND, 3, [(295, 130), (295, 340)], extra=EDGE_L)
wire("w_9v", "dc_outp", "n_vin", R9, 2, label="9 В")
wire("w_9g", "dc_outn", "n_gnd1", GND, 2)

box("fuse2", 445, 405, 70, 26, "<b>FUSE2 3 А</b>", "#f8cecc", "#b85450", fs=10)

# ---------- DM542 ----------
box("dm", 420, 440, 300, 330, "<b>DM542</b><br>драйвер<br>шагового<br>мотора<br>20–50 В<br>до 4,2 А пик",
    "#dae8fc", "#6c8ebf", "verticalAlign=top;spacingTop=40;", fs=12)
port("dm_v", 440, 446, "+V (DC+)", w=80, fs=10, sc=R36)
port("dm_g", 530, 446, "GND (DC−)", w=80, fs=10)
port("dm_ap", 420, 546, "A+", sc="#9673a6")
port("dm_an", 420, 586, "A−", sc="#9673a6")
port("dm_bp", 420, 646, "B+", sc="#9673a6")
port("dm_bn", 420, 686, "B−", sc="#9673a6")
port("dm_pul", 630, 466, "PUL+")
port("dm_dir", 630, 506, "DIR+")
port("dm_ena", 630, 546, "ENA+")
port("dm_com", 630, 586, "PUL− DIR− ENA−", fs=9)
text("dm_jmp", 600, 614, 120, 30, "↑ три минуса — перемычкой, на GND (общий катод)", fs=9)

wire("w_36a", "xl_outp", "fuse2", R36, 3, extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
wire("w_36b", "fuse2", "dm_v", R36, 3, label="36 В", extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
wire("w_36g", "xl_outn", "dm_g", GND, 3, extra="exitX=0.5;exitY=1;entryX=0.5;entryY=0;")
note("cap", 600, 402, 120, 36, "C1 1000 мкФ / 63 В low-ESR — прямо на клеммах +V/GND DM542",
     fill="#ede7f6", stroke="#7B1FA2", fs=9)

wire("w_pul", "dm_pul", "n_d6", "#E6C200")
wire("w_dir", "dm_dir", "n_d7", "#FF8000")
wire("w_ena", "dm_ena", "n_d8", "#00A000")
wire("w_com", "dm_com", "n_gnd2", GND)

# ---------- Мотор ----------
box("motor", 40, 520, 240, 220,
    "<b>Шаговый мотор</b><br>NEMA 23<br>57HS112-42B4D8<br>~3 Н·м @ 4,2 А<br>прямой привод<br>(GEAR_RATIO 1)",
    "#e1d5e7", "#9673a6", "align=left;spacingLeft=8;")
for pid, y, lab in (("m_ap", 546, "обмотка A, 1"), ("m_an", 586, "обмотка A, 2"),
                    ("m_bp", 646, "обмотка B, 1"), ("m_bn", 686, "обмотка B, 2")):
    port(pid, 190, y, lab, fs=10, sc="#9673a6")
wire("w_ma1", "m_ap", "dm_ap", "#00A000", 3)
wire("w_ma2", "m_an", "dm_an", "#FF6600", 3)
wire("w_mb1", "m_bp", "dm_bp", GND, 3)
wire("w_mb2", "m_bn", "dm_bn", "#3366CC", 3)

note("dip",
     420, 790, 330, 175,
     "<b>DIP DM542</b> (сверить с таблицей на корпусе)<br>"
     "• SW1–SW3 = OFF OFF OFF → 4,2 А пик / 3,0 А RMS (максимум)<br>"
     "• SW4 = ON → полный ток в покое (удержание ≈ 2,1 Н·м)<br>"
     "&nbsp;&nbsp;SW4 = OFF → половина тока (≈ 1,05 Н·м, меньше нагрев)<br>"
     "• SW5–SW8 = OFF ON OFF ON → 6400 шаг/об (MICRO_STEP 6400, прошивку не менять)<br>"
     "• Радиатор DM542 — к стенке корпуса")
note("mnote", 40, 760, 250, 205,
     "<b>Обмотки</b>: пары найти мультиметром (≈1 Ом внутри пары). "
     "Если направление обратное — поменять A+ и A−.<br>Кабель 4×0,75 мм², GX16-4.<br>"
     "<b>Не отключать мотор под питанием.</b><br>"
     "<b>XL6019</b>: выставить 36 В <u>без нагрузки</u> до подключения DM542. "
     "Проверить конденсаторы на выходе модуля: нужно ≥ 50 В (лучше 63 В). Если стоят 35 В — "
     "заменить или ограничиться 24–30 В.")

# ---------- Arduino Nano ----------
box("nano", 800, 150, 320, 940, "<b>Arduino Nano</b><br>ATmega328P<br>(CH340)<br><br>прошивка<br>ABPM_1.3.4<br>без изменений",
    "#d5e8d4", "#82b366", fs=13)
for pid, y, lab, sc in (("n_vin", 186, "VIN", "#d79b00"), ("n_gnd1", 226, "GND", "#666666"),
                        ("n_d6", 466, "D6", "#666666"), ("n_d7", 506, "D7", "#666666"),
                        ("n_d8", 546, "D8", "#666666"), ("n_gnd2", 586, "GND", "#666666")):
    port(pid, 800, y, lab, sc=sc)
right = [("n_5v_rf", 176, "5V *", R5), ("n_d2", 216, "D2 (INT0)", None), ("n_gnd_rf", 256, "GND *", None),
         ("n_icsp2", 316, "ICSP-2 (5V)", R5), ("n_icsp6", 356, "ICSP-6 (GND)", None),
         ("n_icsp3", 396, "ICSP-3 (SCK/D13)", None), ("n_icsp4", 436, "ICSP-4 (MOSI/D11)", None),
         ("n_icsp1", 476, "ICSP-1 (MISO/D12)", None), ("n_d10", 516, "D10 (CS)", None),
         ("n_5v_pot", 576, "5V *", R5), ("n_a7", 616, "A7", None), ("n_gnd_pot", 656, "GND *", None),
         ("n_a5", 716, "A5", None), ("n_gnd_led", 756, "GND *", None),
         ("n_a3", 816, "A3", None), ("n_a2", 856, "A2", None), ("n_gnd_btn", 896, "GND *", None),
         ("n_a0", 936, "A0", None), ("n_a1", 976, "A1", None), ("n_gnd_ped", 1016, "GND *", None)]
for pid, y, lab, sc in right:
    port(pid, 1030, y, lab, fs=10 if "ICSP" in lab else 11, sc=sc or "#666666")

# ---------- Периферия ----------
text("ant", 1300, 120, 300, 35, "ANT: провод 17,3 см (λ/4), вывести из корпуса вертикально", fs=10)
box("syn", 1300, 160, 280, 130, "<b>SYN480R</b><br>приёмник 433 МГц", "#ffe6cc", "#d79b00",
    "align=right;spacingRight=10;")
port("s_vcc", 1300, 176, "VCC", w=100, sc="#b85450")
port("s_data", 1300, 216, "DATA", w=100)
port("s_gnd", 1300, 256, "GND", w=100)
wire("w_s5", "n_5v_rf", "s_vcc", "#FF6666", label="5 В")
wire("w_sd", "n_d2", "s_data", "#009966")
wire("w_sg", "n_gnd_rf", "s_gnd", GND)

box("bmi", 1300, 305, 280, 250,
    "<b>BMI160</b><br>(GY-BMI160)<br>режим SPI<br><i>на корпус,<br>параллельно палубе</i>",
    "#e1d5e7", "#9673a6", "align=right;spacingRight=10;")
for pid, y, lab, fs in (("b_vin", 316, "VIN", 11), ("b_gnd", 356, "GND", 11), ("b_scl", 396, "SCL (SCK)", 11),
                        ("b_sda", 436, "SDA (SDI/MOSI)", 10), ("b_sao", 476, "SAO (SDO/MISO)", 10),
                        ("b_cs", 516, "CS", 11)):
    port(pid, 1300, y, lab, w=100, fs=fs)
wire("w_b1", "n_icsp2", "b_vin", R5)
wire("w_b2", "n_icsp6", "b_gnd", GND)
wire("w_b3", "n_icsp3", "b_scl", "#00A000")
wire("w_b4", "n_icsp4", "b_sda", "#E6C200")
wire("w_b5", "n_icsp1", "b_sao", "#3366CC")
wire("w_b6", "n_d10", "b_cs", "#777777")

box("pot", 1300, 565, 280, 130, "<b>Потенциометр SPEED</b><br>B10K", "#f5f5f5", "#666666",
    "align=right;spacingRight=10;")
port("p_1", 1300, 576, "крайний 1", w=100, sc="#b85450")
port("p_w", 1300, 616, "средний (движок)", w=100, fs=10)
port("p_2", 1300, 656, "крайний 2", w=100)
wire("w_p1", "n_5v_pot", "p_1", R5)
wire("w_pw", "n_a7", "p_w", "#777777")
wire("w_p2", "n_gnd_pot", "p_2", GND)

# светодиод 12 В через NPN-ключ
port("rb", 1135, 719, "R 1 кОм", w=75, h=22, fs=10, sc="#d6b656")
box("q1", 1222, 708, 66, 82, "<b>Q1</b><br>BC337<br>(2N2222)<br>Б · К · Э", "#fff2cc", "#d6b656", fs=9)
box("led", 1300, 705, 280, 90, "<b>Светодиод 12 В</b><br>(со встроенным резистором)", "#f8cecc", "#b85450",
    "align=right;spacingRight=10;", fs=11)
port("l_a", 1300, 716, "+ ← NET +12V_LED", w=110, fs=9, sc="#b85450")
port("l_k", 1300, 756, "−", w=110)
wire("w_l1", "n_a5", "rb", "#8B2500")
wire("w_l2", "rb", "q1", "#8B2500", label="Б", extra="entryX=0;entryY=0.27;")
wire("w_l3", "q1", "l_k", "#8B2500", label="К", extra="exitX=1;exitY=0.76;entryX=0;entryY=0.5;")
wire("w_l4", "n_gnd_led", "q1", GND, label="Э", extra="entryX=0;entryY=0.76;")

box("btn", 1300, 806, 280, 120, "<b>Кнопки (NO)</b><br>антивандальные 16 мм", "#dae8fc", "#6c8ebf",
    "align=right;spacingRight=10;")
port("k_brake", 1300, 816, "BRAKE", w=100)
port("k_scan", 1300, 856, "SCAN", w=100)
port("k_com", 1300, 896, "общий обеих", w=100)
wire("w_k1", "n_a3", "k_brake", "#FF8000")
wire("w_k2", "n_a2", "k_scan", "#3366CC")
wire("w_k3", "n_gnd_btn", "k_com", GND)

box("ped", 1300, 930, 280, 125, "<b>Двойная педаль (NO)</b><br>экранир. кабель 3×0,25", "#dae8fc", "#6c8ebf",
    "align=right;spacingRight=10;")
port("pd_cw", 1300, 936, "CW (вправо)", w=100)
port("pd_ccw", 1300, 976, "CCW (влево)", w=100)
port("pd_com", 1300, 1016, "общий", w=100)
wire("w_c1", "n_a0", "pd_cw", "#E6C200")
wire("w_c2", "n_a1", "pd_ccw", "#00A000")
wire("w_c3", "n_gnd_ped", "pd_com", GND)

# ---------- Примечания ----------
text("legend", 40, 975, 740, 40,
     "<b>Цвета</b>: <font color='#CC0000'>■ 12 В</font>  <font color='#7B1FA2'>■ 36 В</font>  "
     "<font color='#FFB300'>■ 9 В</font>  <font color='#FF0000'>■ 5 В</font>  ■ GND. "
     "Толстые — силовые ≥ 0,75 мм² (вход XL6019 ≥ 1 мм²)")
note("notes", 40, 1110, 1540, 215,
     "<b>Что изменилось относительно v1</b><br>"
     "• TMC2160-OC заменён на <b>DM542</b> (питание 20–50 В). От 12 В DM542 не запустится, поэтому мотор питается от "
     "<b>XL6019</b> 12→36 В. MP1584EN (9 В для Nano) остаётся на 12 В: его вход рассчитан максимум на 28 В.<br>"
     "• Входы DM542 опторазвязанные, подключение «общий катод»: PUL+→D6, DIR+→D7, ENA+→D8, PUL−/DIR−/ENA−→GND. "
     "Прошивка выдаёт EN = LOW как «включено» (GyverStepper, _enDir=false). DM542 при LOW на ENA+ тоже включён, "
     "поэтому прошивку менять не нужно. Не подключать по схеме «общий анод»: логика ENA инвертируется, и BRAKE перестанет освобождать вал.<br>"
     "• Бюджет питания (3 А RMS, R≈0,9 Ом): мотор и драйвер ≈ 20–22 Вт → 36 В × 0,6 А → от АКБ ≈ 2,1–2,5 А (КПД XL6019 ≈ 85–88 %). "
     "С SW4=OFF в покое ≈ 0,7 А от АКБ.<br>"
     "• Светодиод 12 В: А5 открывает Q1 (ток базы ≈ 4 мА), коллектор Q1 замыкает минус светодиода на GND, плюс светодиода — на +12 В после FUSE1. "
     "Если светодиод обычный (без резистора), вместо него — LED + R 200 Ом прямо на A5, как в v1.<br>"
     "• <b>*</b> 5V* и GND* — общие шины. Все GND (АКБ−, XL6019 OUT−, DM542 GND, сигнальный общий DM542, Nano) соединяются в одной точке.",
     fill="#fffde7", stroke="#d6b656")

out = sys.argv[1]
with open(out, "w", encoding="utf-8") as f:
    f.write('<mxGraphModel dx="1600" dy="1200" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" '
            'arrows="1" fold="1" page="1" pageScale="1" pageWidth="1660" pageHeight="1360" math="0" shadow="0">\n'
            '<root>\n<mxCell id="0"/>\n<mxCell id="1" parent="0"/>\n')
    f.write("\n".join(cells))
    f.write("\n</root>\n</mxGraphModel>\n")
