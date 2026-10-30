import os
import math
from PIL import Image, ImageDraw, ImageFont

# Canvas dimensions
WIDTH = 2200
HEIGHT = 1350

# Colors
BG_COLOR = "#FFFFFF"
PANEL_BG = "#F8FAFC"
PANEL_BORDER = "#CBD5E1"
TEXT_MAIN = "#0F172A"
TEXT_MUTED = "#64748B"
TEXT_ACCENT = "#2563EB"

COLOR_3V3 = "#DC2626"       # Red
COLOR_GND = "#1E293B"       # Dark Slate / Ground
COLOR_TX = "#2563EB"        # Blue (ESP TX -> MAX3232 T1IN -> T1OUT -> Battery RX)
COLOR_RX = "#16A34A"        # Green (Battery TX -> R1IN -> MAX3232 R1OUT -> ESP RX)
COLOR_ORANGE = "#EA580C"
COLOR_PURPLE = "#7C3AED"

def get_font(size, bold=False):
    try:
        font_name = "segoeuib.ttf" if bold else "segoeui.ttf"
        return ImageFont.truetype(f"C:/Windows/Fonts/{font_name}", size)
    except:
        try:
            font_name = "arialbd.ttf" if bold else "arial.ttf"
            return ImageFont.truetype(f"C:/Windows/Fonts/{font_name}", size)
        except:
            return ImageFont.load_default()

def get_mono_font(size, bold=False):
    try:
        font_name = "consolab.ttf" if bold else "consola.ttf"
        return ImageFont.truetype(f"C:/Windows/Fonts/{font_name}", size)
    except:
        return get_font(size, bold)

img = Image.new("RGBA", (WIDTH, HEIGHT), BG_COLOR)
draw = ImageDraw.Draw(img)

# Grid background (subtle technical blueprint grid)
for x in range(0, WIDTH, 40):
    draw.line([(x, 0), (x, HEIGHT)], fill="#F1F5F9", width=1)
for y in range(0, HEIGHT, 40):
    draw.line([(0, y), (WIDTH, y)], fill="#F1F5F9", width=1)

# Header Banner
draw.rectangle([(40, 30), (WIDTH - 40, 110)], fill="#0F172A")
f_title = get_font(34, bold=True)
f_sub = get_font(18, bold=False)
draw.text((70, 42), "PYLONTECH BATTERY MONITOR - HARDWARE WIRING SCHEMATIC", fill="#FFFFFF", font=f_title)
draw.text((72, 82), "ESP8266 (Wemos D1 Mini)  <->  MAX3232 RS-232 Level Shifter  <->  Pylontech Console (RJ10 / RJ45)", fill="#94A3B8", font=f_sub)

# Badge on header right
draw.rounded_rectangle([(WIDTH - 310, 50), (WIDTH - 70, 95)], radius=8, fill="#1E293B", outline="#334155", width=2)
draw.text((WIDTH - 290, 62), "BMS RS-232 CONSOLE", fill="#38BDF8", font=get_font(18, bold=True))

# -------------------------------------------------------------
# MODULE 1: WEMOS D1 MINI (ESP8266)
# -------------------------------------------------------------
m1_x, m1_y, m1_w, m1_h = 70, 150, 440, 660

# Module container
draw.rounded_rectangle([(m1_x, m1_y), (m1_x + m1_w, m1_y + m1_h)], radius=16, fill="#0284C7", outline="#0369A1", width=3)
# PCB inner
draw.rounded_rectangle([(m1_x + 8, m1_y + 8), (m1_x + m1_w - 8, m1_y + m1_h - 8)], radius=12, fill="#0369A1")

# USB Port at bottom
usb_w, usb_h = 100, 35
usb_x = m1_x + (m1_w - usb_w)//2
draw.rounded_rectangle([(usb_x, m1_y + m1_h - 15), (usb_x + usb_w, m1_y + m1_h + 20)], radius=6, fill="#CBD5E1", outline="#64748B", width=2)
draw.text((usb_x + 12, m1_y + m1_h - 6), "USB 5V IN", fill="#0F172A", font=get_font(14, bold=True))

# ESP-12 Shield (metal can)
can_x, can_y, can_w, can_h = m1_x + 50, m1_y + 40, 340, 260
draw.rounded_rectangle([(can_x, can_y), (can_x + can_w, can_y + can_h)], radius=10, fill="#E2E8F0", outline="#94A3B8", width=2)
# Antenna section on shield
draw.rectangle([(can_x + 20, can_y + 10), (can_x + can_w - 20, can_y + 70)], fill="#B45309")
draw.text((can_x + 95, can_y + 30), "Wi-Fi ANTENNA", fill="#FEF08A", font=get_font(16, bold=True))
# Chip Label
draw.text((can_x + 90, can_y + 110), "ESP8266MOD", fill="#0F172A", font=get_font(24, bold=True))
draw.text((can_x + 80, can_y + 150), "AI-THINKER / ESP-12", fill="#475569", font=get_font(18))
draw.text((can_x + 100, can_y + 200), "Wemos D1 Mini", fill="#0284C7", font=get_font(20, bold=True))

# Left Pin Header
left_pins = [
    ("RST", False),
    ("A0", False),
    ("D0", False),
    ("D5 (SCK)", False),
    ("D6 (MISO)", False),
    ("D7 (MOSI)", False),
    ("D8 (CS)", False),
    ("3V3", True)   # Active
]
# Right Pin Header
right_pins = [
    ("TX (GPIO1)", True),  # Active
    ("RX (GPIO3)", True),  # Active
    ("D1 (SCL)", False),
    ("D2 (SDA)", False),
    ("D3", False),
    ("D4", False),
    ("GND (G)", True),     # Active
    ("5V", False)
]

wemos_pin_coords = {}

# Draw Left Pins
py_start = m1_y + 330
p_spacing = 42
for i, (pname, active) in enumerate(left_pins):
    cy = py_start + i * p_spacing
    cx = m1_x + 25
    # Pin hole
    pin_fill = "#FEF08A" if active else "#94A3B8"
    draw.ellipse([(cx - 10, cy - 10), (cx + 10, cy + 10)], fill=pin_fill, outline="#0F172A", width=2)
    label_col = "#FFFFFF" if active else "#CBD5E1"
    draw.text((cx + 18, cy - 9), pname, fill=label_col, font=get_font(15, bold=active))
    wemos_pin_coords[pname.split()[0]] = (cx, cy)

# Draw Right Pins
for i, (pname, active) in enumerate(right_pins):
    cy = py_start + i * p_spacing
    cx = m1_x + m1_w - 25
    pin_fill = "#FEF08A" if active else "#94A3B8"
    draw.ellipse([(cx - 10, cy - 10), (cx + 10, cy + 10)], fill=pin_fill, outline="#0F172A", width=2)
    label_col = "#FFFFFF" if active else "#CBD5E1"
    f_p = get_font(15, bold=active)
    bbox = draw.textbbox((0, 0), pname, font=f_p)
    tw = bbox[2] - bbox[0]
    draw.text((cx - 18 - tw, cy - 9), pname, fill=label_col, font=f_p)
    wemos_pin_coords[pname.split()[0]] = (cx, cy)

# -------------------------------------------------------------
# MODULE 2: MAX3232 TRANSCEIVER BREAKOUT
# -------------------------------------------------------------
m2_x, m2_y, m2_w, m2_h = 750, 180, 480, 600

# Board outline (SparkFun Red / Dark red PCB)
draw.rounded_rectangle([(m2_x, m2_y), (m2_x + m2_w, m2_y + m2_h)], radius=16, fill="#991B1B", outline="#7F1D1D", width=3)
draw.rounded_rectangle([(m2_x + 8, m2_y + 8), (m2_x + m2_w - 8, m2_y + m2_h - 8)], radius=12, fill="#B91C1C")

# Title & chip
draw.text((m2_x + 90, m2_y + 25), "MAX3232 BREAKOUT", fill="#FFFFFF", font=get_font(26, bold=True))
draw.text((m2_x + 95, m2_y + 60), "RS-232 <-> 3.3V TTL TRANSCEIVER", fill="#FECACA", font=get_font(15, bold=True))

# SMD Chip in center
chip_w, chip_h = 160, 220
chip_x = m2_x + (m2_w - chip_w)//2
chip_y = m2_y + 190
draw.rectangle([(chip_x, chip_y), (chip_x + chip_w, chip_y + chip_h)], fill="#0F172A", outline="#334155", width=2)
# Chip notch
draw.ellipse([(chip_x + chip_w//2 - 12, chip_y - 12), (chip_x + chip_w//2 + 12, chip_y + 12)], fill="#1E293B")
draw.text((chip_x + 20, chip_y + 70), "MAX3232", fill="#F8FAFC", font=get_mono_font(24, bold=True))
draw.text((chip_x + 35, chip_y + 115), "ESE+", fill="#94A3B8", font=get_mono_font(18))
draw.text((chip_x + 25, chip_y + 150), "TI / SO-16", fill="#64748B", font=get_mono_font(16))

# Center separation indicator
draw.rectangle([(m2_x + 30, m2_y + 95), (m2_x + m2_w - 30, m2_y + 130)], fill="#7F1D1D", outline="#FECACA", width=1)
draw.text((m2_x + 50, m2_y + 102), "LOGIC LEVEL (3.3V)", fill="#FEF08A", font=get_font(15, bold=True))
draw.text((m2_x + 280, m2_y + 102), "RS-232 LEVEL (±12V)", fill="#BAE6FD", font=get_font(15, bold=True))

# Logic side pins (Left of MAX3232)
logic_pins = [
    ("VCC (3.3V)", True, COLOR_3V3),
    ("GND", True, COLOR_GND),
    ("T1 IN", True, COLOR_TX),
    ("R1 OUT", True, COLOR_RX),
    ("T2 IN", False, "#94A3B8"),
    ("R2 OUT", False, "#94A3B8")
]

max_logic_coords = {}
ly_start = m2_y + 170
l_spacing = 68
for i, (pname, active, pcol) in enumerate(logic_pins):
    cy = ly_start + i * l_spacing
    cx = m2_x + 30
    pin_fill = "#FEF08A" if active else "#64748B"
    draw.ellipse([(cx - 11, cy - 11), (cx + 11, cy + 11)], fill=pin_fill, outline="#0F172A", width=2)
    draw.text((cx + 20, cy - 10), pname, fill="#FFFFFF" if active else "#FECACA", font=get_font(17, bold=active))
    max_logic_coords[pname.split()[0]] = (cx, cy)

# RS-232 side pins (Right of MAX3232)
rs232_pins = [
    ("T1 OUT", True, COLOR_TX),
    ("R1 IN", True, COLOR_RX),
    ("T2 OUT", False, "#94A3B8"),
    ("R2 IN", False, "#94A3B8"),
    ("GND", True, COLOR_GND),
    ("VCC (NC)", False, "#94A3B8")
]

max_rs_coords = {}
ry_start = m2_y + 170
for i, (pname, active, pcol) in enumerate(rs232_pins):
    cy = ry_start + i * l_spacing
    cx = m2_x + m2_w - 30
    pin_fill = "#FEF08A" if active else "#64748B"
    draw.ellipse([(cx - 11, cy - 11), (cx + 11, cy + 11)], fill=pin_fill, outline="#0F172A", width=2)
    f_p = get_font(17, bold=active)
    bbox = draw.textbbox((0, 0), pname, font=f_p)
    tw = bbox[2] - bbox[0]
    draw.text((cx - 20 - tw, cy - 10), pname, fill="#FFFFFF" if active else "#FECACA", font=f_p)
    max_rs_coords[pname.split()[0] + str(i)] = (cx, cy)

# -------------------------------------------------------------
# FILTERING / DECOUPLING CAPACITORS (C1: 10uF, C2: 0.1uF)
# -------------------------------------------------------------
# Located between Wemos and MAX3232 or right near VCC/GND
cap_box_x = 555
cap_box_y = 190
cap_box_w = 155
cap_box_h = 160
draw.rounded_rectangle([(cap_box_x, cap_box_y), (cap_box_x + cap_box_w, cap_box_y + cap_box_h)], radius=10, fill="#F1F5F9", outline="#94A3B8", width=2)
draw.text((cap_box_x + 24, cap_box_y + 8), "DECOUPLING", fill="#0F172A", font=get_font(15, bold=True))
draw.text((cap_box_x + 30, cap_box_y + 28), "CAPACITORS", fill="#475569", font=get_font(13, bold=True))

# Draw C1 (10uF Electrolytic)
c1_cx = cap_box_x + 44
c1_cy = cap_box_y + 85
draw.rectangle([(c1_cx - 16, c1_cy - 20), (c1_cx + 16, c1_cy + 20)], fill="#1E293B", outline="#0F172A")
draw.text((c1_cx - 7, c1_cy - 12), "+", fill="#EF4444", font=get_font(18, bold=True))
draw.text((c1_cx - 24, c1_cy + 26), "C1: 10uF", fill="#0F172A", font=get_font(13, bold=True))

# Draw C2 (0.1uF / 100nF Ceramic)
c2_cx = cap_box_x + 110
c2_cy = cap_box_y + 85
draw.rectangle([(c2_cx - 14, c2_cy - 16), (c2_cx + 14, c2_cy + 16)], fill="#D97706", outline="#78350F")
draw.text((c2_cx - 26, c2_cy + 26), "C2: 0.1uF", fill="#0F172A", font=get_font(13, bold=True))

# -------------------------------------------------------------
# MODULE 3A: PYLONTECH US2000B (RJ10 - 4P4C)
# -------------------------------------------------------------
rj10_x = 1450
rj10_y = 150
rj10_w = 680
rj10_h = 290

draw.rounded_rectangle([(rj10_x, rj10_y), (rj10_x + rj10_w, rj10_y + rj10_h)], radius=14, fill=PANEL_BG, outline="#CBD5E1", width=2)
# Header
draw.rounded_rectangle([(rj10_x, rj10_y), (rj10_x + rj10_w, rj10_y + 45)], radius=14, fill="#047857")
draw.rectangle([(rj10_x, rj10_y + 30), (rj10_x + rj10_w, rj10_y + 45)], fill="#047857")
draw.text((rj10_x + 20, rj10_y + 10), "OPTION A: US2000B CONSOLE PORT  (RJ10 / 4P4C Cable)", fill="#FFFFFF", font=get_font(18, bold=True))

# Visual RJ10 plug socket representation
plug10_x = rj10_x + 30
plug10_y = rj10_y + 70
draw.rectangle([(plug10_x, plug10_y), (plug10_x + 220, plug10_y + 180)], fill="#E2E8F0", outline="#64748B", width=2)
# Notch
draw.rectangle([(plug10_x + 75, plug10_y), (plug10_x + 145, plug10_y + 25)], fill="#F8FAFC", outline="#64748B", width=1)
draw.text((plug10_x + 50, plug10_y + 35), "FRONT OF RJ10", fill="#475569", font=get_font(14, bold=True))

rj10_pins_info = [
    ("Pin 1", "Not Connected (N/C)", "#94A3B8", False),
    ("Pin 2", "Battery RX  (Console In)", COLOR_TX, True),
    ("Pin 3", "Battery TX  (Console Out)", COLOR_RX, True),
    ("Pin 4", "GND  (Ground)", COLOR_GND, True)
]

rj10_pin_coords = {}
for idx, (pnum, desc, col, active) in enumerate(rj10_pins_info):
    px = plug10_x + 35 + idx * 45
    py = plug10_y + 140
    pfill = "#FEF08A" if active else "#94A3B8"
    draw.rectangle([(px - 8, py - 35), (px + 8, py + 10)], fill="#EAB308", outline="#713F12")
    draw.text((px - 5, py + 16), str(idx+1), fill="#0F172A", font=get_font(15, bold=True))
    
    # Legend row on the right
    ly = rj10_y + 68 + idx * 48
    draw.rounded_rectangle([(rj10_x + 270, ly), (rj10_x + rj10_w - 20, ly + 40)], radius=6, fill="#FFFFFF", outline=col, width=2 if active else 1)
    draw.text((rj10_x + 285, ly + 9), pnum, fill="#0F172A", font=get_font(16, bold=True))
    draw.text((rj10_x + 355, ly + 10), f"->  {desc}", fill=col if active else "#64748B", font=get_font(15, bold=active))
    if active:
        rj10_pin_coords[pnum] = (rj10_x + 270, ly + 20)

# -------------------------------------------------------------
# MODULE 3B: PYLONTECH US2000C / US3000C / US5000 (RJ45 - 8P8C)
# -------------------------------------------------------------
rj45_x = 1450
rj45_y = 470
rj45_w = 680
rj45_h = 390

draw.rounded_rectangle([(rj45_x, rj45_y), (rj45_x + rj45_w, rj45_y + rj45_h)], radius=14, fill=PANEL_BG, outline="#CBD5E1", width=2)
# Header
draw.rounded_rectangle([(rj45_x, rj45_y), (rj45_x + rj45_w, rj45_y + 45)], radius=14, fill="#1D4ED8")
draw.rectangle([(rj45_x, rj45_y + 30), (rj45_x + rj45_w, rj45_y + 45)], fill="#1D4ED8")
draw.text((rj45_x + 20, rj45_y + 10), "OPTION B: US2000C / US3000C / US5000 / UP2500  (RJ45)", fill="#FFFFFF", font=get_font(18, bold=True))

rj45_pins_info = [
    ("Pin 1 & 2", "N/C (Unused)", "#94A3B8", False, ""),
    ("Pin 3", "Battery TX  (Console Out)", COLOR_RX, True, "White/Green"),
    ("Pin 4 & 5", "N/C (Unused)", "#94A3B8", False, ""),
    ("Pin 6", "Battery RX  (Console In)", COLOR_TX, True, "Green"),
    ("Pin 7", "N/C (Unused)", "#94A3B8", False, ""),
    ("Pin 8", "GND  (Ground)", COLOR_GND, True, "Brown")
]

rj45_pin_coords = {}
ry_base = rj45_y + 60
for idx, (pnum, desc, col, active, wire_color) in enumerate(rj45_pins_info):
    ly = ry_base + idx * 52
    draw.rounded_rectangle([(rj45_x + 30, ly), (rj45_x + rj45_w - 30, ly + 44)], radius=6, fill="#FFFFFF", outline=col, width=2 if active else 1)
    draw.text((rj45_x + 50, ly + 11), pnum, fill="#0F172A", font=get_font(16, bold=True))
    draw.text((rj45_x + 160, ly + 11), f"->  {desc}", fill=col if active else "#64748B", font=get_font(15, bold=active))
    if wire_color:
        draw.rounded_rectangle([(rj45_x + rj45_w - 180, ly + 8), (rj45_x + rj45_w - 45, ly + 36)], radius=4, fill="#F1F5F9", outline="#94A3B8")
        draw.text((rj45_x + rj45_w - 170, ly + 12), wire_color, fill="#334155", font=get_font(13, bold=True))
    if active:
        rj45_pin_coords[pnum] = (rj45_x + 30, ly + 22)


# -------------------------------------------------------------
# WIRING CONNECTIONS (Polylines with clear corner routing)
# -------------------------------------------------------------
# Line width
W_PWR = 4
W_SIG = 4

# 1. 3.3V POWER WIRE (Wemos 3V3 -> Caps -> MAX3232 VCC)
p_3v3_start = wemos_pin_coords["3V3"]
p_vcc_end = max_logic_coords["VCC"]
# Path: go left from wemos, up around, over to capacitors, then to VCC
line_3v3 = [
    p_3v3_start,
    (m1_x - 35, p_3v3_start[1]),
    (m1_x - 35, 130),
    (cap_box_x + 65, 130),
    (cap_box_x + 65, cap_box_y + 40),
    (cap_box_x + 65, 130),
    (p_vcc_end[0] - 60, 130),
    (p_vcc_end[0] - 60, p_vcc_end[1]),
    p_vcc_end
]
# Draw 3.3V Line
for i in range(len(line_3v3)-1):
    draw.line([line_3v3[i], line_3v3[i+1]], fill=COLOR_3V3, width=W_PWR)
# Junction dot
draw.ellipse([(cap_box_x + 65 - 6, 130 - 6), (cap_box_x + 65 + 6, 130 + 6)], fill=COLOR_3V3)

# 2. GND WIRE (Wemos GND -> Caps -> MAX3232 GND -> Battery GND)
p_gnd_wemos = wemos_pin_coords["GND"]
p_gnd_max = max_logic_coords["GND"]

# Wemos GND to intermediate bus
line_gnd1 = [
    p_gnd_wemos,
    (m1_x + m1_w + 35, p_gnd_wemos[1]),
    (m1_x + m1_w + 35, cap_box_y + 180),
    (cap_box_x + 65, cap_box_y + 180),
    (cap_box_x + 65, cap_box_y + 130), # to caps ground
    (cap_box_x + 65, cap_box_y + 180),
    (p_gnd_max[0] - 40, cap_box_y + 180),
    (p_gnd_max[0] - 40, p_gnd_max[1]),
    p_gnd_max
]
for i in range(len(line_gnd1)-1):
    draw.line([line_gnd1[i], line_gnd1[i+1]], fill=COLOR_GND, width=W_PWR)
draw.ellipse([(cap_box_x + 65 - 6, cap_box_y + 180 - 6), (cap_box_x + 65 + 6, cap_box_y + 180 + 6)], fill=COLOR_GND)

# 3. TX SIGNAL: Wemos TX -> MAX3232 T1 IN
p_tx_wemos = wemos_pin_coords["TX"]
p_t1_in = max_logic_coords["T1"]
line_tx = [
    p_tx_wemos,
    (m1_x + m1_w + 70, p_tx_wemos[1]),
    (m1_x + m1_w + 70, p_t1_in[1]),
    p_t1_in
]
for i in range(len(line_tx)-1):
    draw.line([line_tx[i], line_tx[i+1]], fill=COLOR_TX, width=W_SIG)

# 4. RX SIGNAL: MAX3232 R1 OUT -> Wemos RX
p_rx_wemos = wemos_pin_coords["RX"]
p_r1_out = max_logic_coords["R1"]
line_rx = [
    p_r1_out,
    (p_r1_out[0] - 50, p_r1_out[1]),
    (p_r1_out[0] - 50, p_rx_wemos[1]),
    p_rx_wemos
]
for i in range(len(line_rx)-1):
    draw.line([line_rx[i], line_rx[i+1]], fill=COLOR_RX, width=W_SIG)


# 5. RS-232 SIGNALS: From MAX3232 right side to Battery Connectors
p_t1_out = max_rs_coords["T10"]  # T1 OUT (Pin index 0)
p_r1_in = max_rs_coords["R11"]   # R1 IN (Pin index 1)
p_gnd_rs = max_rs_coords["GND4"] # GND (Pin index 4)

# Connect T1 OUT (Console RX) to:
# - RJ10 Pin 2
# - RJ45 Pin 6
p_rj10_rx = rj10_pin_coords["Pin 2"]
p_rj45_rx = rj45_pin_coords["Pin 6"]

t1_bus_x = 1320
line_t1_main = [
    p_t1_out,
    (t1_bus_x, p_t1_out[1]),
    (t1_bus_x, p_rj10_rx[1]),
    p_rj10_rx
]
for i in range(len(line_t1_main)-1):
    draw.line([line_t1_main[i], line_t1_main[i+1]], fill=COLOR_TX, width=W_SIG)

line_t1_branch = [
    (t1_bus_x, p_rj10_rx[1]),
    (t1_bus_x, p_rj45_rx[1]),
    p_rj45_rx
]
for i in range(len(line_t1_branch)-1):
    draw.line([line_t1_branch[i], line_t1_branch[i+1]], fill=COLOR_TX, width=W_SIG)
draw.ellipse([(t1_bus_x - 6, p_t1_out[1] - 6), (t1_bus_x + 6, p_t1_out[1] + 6)], fill=COLOR_TX)
draw.ellipse([(t1_bus_x - 6, p_rj10_rx[1] - 6), (t1_bus_x + 6, p_rj10_rx[1] + 6)], fill=COLOR_TX)

# Connect R1 IN (Console TX) to:
# - RJ10 Pin 3
# - RJ45 Pin 3
p_rj10_tx = rj10_pin_coords["Pin 3"]
p_rj45_tx = rj45_pin_coords["Pin 3"]

r1_bus_x = 1360
line_r1_main = [
    p_r1_in,
    (r1_bus_x, p_r1_in[1]),
    (r1_bus_x, p_rj10_tx[1]),
    p_rj10_tx
]
for i in range(len(line_r1_main)-1):
    draw.line([line_r1_main[i], line_r1_main[i+1]], fill=COLOR_RX, width=W_SIG)

line_r1_branch = [
    (r1_bus_x, p_r1_in[1]),
    (r1_bus_x, p_rj45_tx[1]),
    p_rj45_tx
]
for i in range(len(line_r1_branch)-1):
    draw.line([line_r1_branch[i], line_r1_branch[i+1]], fill=COLOR_RX, width=W_SIG)
draw.ellipse([(r1_bus_x - 6, p_r1_in[1] - 6), (r1_bus_x + 6, p_r1_in[1] + 6)], fill=COLOR_RX)

# Connect GND to:
# - RJ10 Pin 4
# - RJ45 Pin 8
p_rj10_gnd = rj10_pin_coords["Pin 4"]
p_rj45_gnd = rj45_pin_coords["Pin 8"]

gnd_bus_x = 1400
line_gnd_rs_main = [
    p_gnd_rs,
    (gnd_bus_x, p_gnd_rs[1]),
    (gnd_bus_x, p_rj10_gnd[1]),
    p_rj10_gnd
]
for i in range(len(line_gnd_rs_main)-1):
    draw.line([line_gnd_rs_main[i], line_gnd_rs_main[i+1]], fill=COLOR_GND, width=W_PWR)

line_gnd_rs_branch = [
    (gnd_bus_x, p_gnd_rs[1]),
    (gnd_bus_x, p_rj45_gnd[1]),
    p_rj45_gnd
]
for i in range(len(line_gnd_rs_branch)-1):
    draw.line([line_gnd_rs_branch[i], line_gnd_rs_branch[i+1]], fill=COLOR_GND, width=W_PWR)
draw.ellipse([(gnd_bus_x - 6, p_gnd_rs[1] - 6), (gnd_bus_x + 6, p_gnd_rs[1] + 6)], fill=COLOR_GND)


# -------------------------------------------------------------
# BOTTOM TECHNICAL SPECIFICATION / REFERENCE TABLE
# -------------------------------------------------------------
tbl_x = 70
tbl_y = 890
tbl_w = WIDTH - 140
tbl_h = 410

draw.rounded_rectangle([(tbl_x, tbl_y), (tbl_x + tbl_w, tbl_y + tbl_h)], radius=14, fill="#0F172A", outline="#334155", width=2)

# Table Header
draw.rounded_rectangle([(tbl_x, tbl_y), (tbl_x + tbl_w, tbl_y + 48)], radius=14, fill="#1E293B")
draw.rectangle([(tbl_x, tbl_y + 30), (tbl_x + tbl_w, tbl_y + 48)], fill="#1E293B")
draw.text((tbl_x + 30, tbl_y + 12), "COMPLETE PINOUT INTERCONNECTION & WIRING MATRIX", fill="#38BDF8", font=get_font(18, bold=True))

headers = [
    ("Signal Function", 220),
    ("Wemos D1 Pin", 160),
    ("MAX3232 TTL", 160),
    ("MAX3232 RS-232", 180),
    ("US2000B (RJ10)", 180),
    ("US2000C/3000C/5000 (RJ45)", 280),
    ("Electrical Level & Notes", 360)
]

# Column X offsets
col_x = [tbl_x + 30]
for h, w in headers[:-1]:
    col_x.append(col_x[-1] + w)

# Draw Column Titles
for i, (title, w) in enumerate(headers):
    draw.text((col_x[i], tbl_y + 55), title, fill="#94A3B8", font=get_font(15, bold=True))

draw.line([(tbl_x + 20, tbl_y + 85), (tbl_x + tbl_w - 20, tbl_y + 85)], fill="#334155", width=1)

rows = [
    ("Power VCC (+3.3V)", "3V3", "VCC (Pin 16)", "-", "-", "-", "+3.3V DC (Filter with C1: 10uF, C2: 0.1uF)", COLOR_3V3),
    ("Common Ground", "GND (G)", "GND (Pin 15)", "GND", "Pin 4", "Pin 8 (Brown wire)", "0V Reference (All devices linked)", COLOR_GND),
    ("ESP Transmit -> Battery RX", "TX (GPIO1)", "T1 IN", "T1 OUT", "Pin 2", "Pin 6 (Green wire)", "UART 115200 bps (Console Input)", COLOR_TX),
    ("Battery TX -> ESP Receive", "RX (GPIO3)", "R1 OUT", "R1 IN", "Pin 3", "Pin 3 (White-Green)", "UART 115200 bps (Console Output)", COLOR_RX),
    ("Microcontroller Supply", "Micro-USB 5V", "-", "-", "-", "-", "Standard 5V USB power adapter (>= 1A)", "#F59E0B")
]

row_y_start = tbl_y + 98
row_spacing = 46
for idx, (col0, col1, col2, col3, col4, col5, col6, col_badge) in enumerate(rows):
    curr_y = row_y_start + idx * row_spacing
    # Highlight band
    if idx % 2 == 1:
        draw.rectangle([(tbl_x + 15, curr_y - 6), (tbl_x + tbl_w - 15, curr_y + row_spacing - 8)], fill="#1E293B")
    
    # Badge dot
    draw.ellipse([(col_x[0] - 14, curr_y + 3), (col_x[0] - 4, curr_y + 13)], fill=col_badge)
    
    draw.text((col_x[0], curr_y), col0, fill="#FFFFFF", font=get_font(15, bold=True))
    draw.text((col_x[1], curr_y), col1, fill="#E2E8F0", font=get_mono_font(15, bold=True))
    draw.text((col_x[2], curr_y), col2, fill="#E2E8F0", font=get_mono_font(15))
    draw.text((col_x[3], curr_y), col3, fill="#E2E8F0", font=get_mono_font(15))
    draw.text((col_x[4], curr_y), col4, fill="#FCD34D", font=get_font(15, bold=True))
    draw.text((col_x[5], curr_y), col5, fill="#6EE7B7", font=get_font(15, bold=True))
    draw.text((col_x[6], curr_y), col6, fill="#CBD5E1", font=get_font(14))

# Critical Warning Banner at bottom of table
warn_y = tbl_y + tbl_h - 60
draw.rounded_rectangle([(tbl_x + 20, warn_y), (tbl_x + tbl_w - 20, warn_y + 44)], radius=8, fill="#450A0A", outline="#DC2626", width=2)
draw.text((tbl_x + 35, warn_y + 11), "[!] CRITICAL NOTICE:", fill="#FCA5A5", font=get_font(15, bold=True))
draw.text((tbl_x + 215, warn_y + 12), "Do NOT connect ESP8266 pins directly to the Pylontech Console! Pylontech uses true RS-232 (+/-12V) levels which will destroy 3.3V GPIOs without MAX3232.", fill="#FECACA", font=get_font(14))

# Save image
repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out_png = os.path.join(repo_root, "Schematics.png")
out_png_legacy = os.path.join(repo_root, "Schemetics.png")

img.save(out_png, "PNG", dpi=(300, 300))
img.save(out_png_legacy, "PNG", dpi=(300, 300))
print("Successfully generated high-resolution Schematics.png and Schemetics.png!")
