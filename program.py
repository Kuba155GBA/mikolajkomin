%%writefile app.py
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Mikołaj na dachu - Streamlit", layout="centered")

st.title("Zimowa Scena z Mikołajem")
st.write("Dostosuj parametry sceny za pomocą suwaków i kontrolek w panelu bocznym.")

# --- Kontrolki w panelu bocznym (Sidebar) ---
st.sidebar.header("Ustawienia Sceny")

# Możliwość zmiany wielkości prezentu przy kominie
gift_scale_factor = st.sidebar.slider(
    "Wielkość prezentu przy kominie",
    min_value=0.3,
    max_value=2.0,
    value=1.0,
    step=0.1
)

# Możliwość zmiany koloru renifera
reindeer_color = st.sidebar.color_picker(
    "Kolor sierści renifera",
    value="#8B5A2B"
)

# Pozostałe podstawowe parametry sterujące (opcjonalnie)
red_nose = st.sidebar.checkbox("Czerwony nos lidera (Rudolf)", value=True)
has_gift_sack = st.sidebar.checkbox("Pokaż worek w saniach", value=True)
holding_gift = st.sidebar.checkbox("Mikołaj trzyma prezent", value=True)


def draw_flat_snow_roof_and_chimney(ax, roof_y=2.3, chimney_x=7.3, has_snow_cap=True):
    """Rysuje płaski dach pokryty śniegiem oraz komin po prawej stronie."""
    roof_h = 0.70
    ax.add_patch(patches.Rectangle(
        (0.0, roof_y - roof_h), 10.0, roof_h,
        facecolor="#3A3F47", edgecolor="#22252A", linewidth=2, zorder=2
    ))

    snow_h = 0.25
    ax.add_patch(patches.FancyBboxPatch(
        (0.0, roof_y - 0.04), 10.0, snow_h,
        boxstyle="round,pad=0.02,rounding_size=0.07",
        facecolor="#FFFFFF", edgecolor="#D8E6F3", linewidth=1.5, zorder=3
    ))

    chimney_w = 1.35
    chimney_h = 1.85
    chimney_top_y = roof_y + chimney_h

    ax.add_patch(patches.Rectangle(
        (chimney_x, roof_y), chimney_w, chimney_h,
        facecolor="#A8382B", edgecolor="#5C1B14", linewidth=2, zorder=4
    ))

    num_rows = 5
    row_h = chimney_h / num_rows
    for row in range(1, num_rows):
        y_line = roof_y + row * row_h
        ax.plot([chimney_x, chimney_x + chimney_w], [y_line, y_line], color="#6E2118", linewidth=1.2, zorder=5)

        if row % 2 == 0:
            brick_x = chimney_x + chimney_w * 0.35
        else:
            brick_x = chimney_x + chimney_w * 0.65
        ax.plot([brick_x, brick_x], [y_line - row_h, y_line], color="#6E2118", linewidth=1.2, zorder=5)

    if has_snow_cap:
        ax.add_patch(patches.FancyBboxPatch(
            (chimney_x - 0.12, chimney_top_y - 0.08), 0.42, 0.22,
            boxstyle="round,pad=0.02,rounding_size=0.07",
            facecolor="#FFFFFF", edgecolor="#CBE0F5", linewidth=1.4, zorder=6
        ))
        ax.add_patch(patches.FancyBboxPatch(
            (chimney_x + chimney_w - 0.30, chimney_top_y - 0.08), 0.42, 0.22,
            boxstyle="round,pad=0.02,rounding_size=0.07",
            facecolor="#FFFFFF", edgecolor="#CBE0F5", linewidth=1.4, zorder=6
        ))

    ax.add_patch(patches.Ellipse(
        (chimney_x + chimney_w / 2, chimney_top_y + 0.03),
        chimney_w * 0.68, 0.20,
        facecolor="#1E1E1E", edgecolor="#000000", linewidth=1.5, zorder=5
    ))

    return chimney_top_y


def draw_gift_in_hands(ax, center_x, center_y, scale=0.82, custom_gift_scale=1.0):
    """Rysuje w rękach Mikołaja prezent z dynamicznym rozmiarem."""
    # Zastosowanie wybranego w Streamlit mnożnika skali
    effective_scale = scale * custom_gift_scale
    box_size = 0.44 * effective_scale
    box_x = center_x - box_size * 0.35
    box_y = center_y - box_size * 0.48

    ax.add_patch(patches.Rectangle(
        (box_x, box_y), box_size, box_size,
        facecolor="#E63946", edgecolor="#780000", linewidth=1.6, zorder=8
    ))

    ribbon_w = box_size * 0.18
    ax.add_patch(patches.Rectangle(
        (box_x + (box_size - ribbon_w) / 2, box_y), ribbon_w, box_size,
        facecolor="#FFD166", edgecolor="#9A6B00", linewidth=0.9, zorder=9
    ))
    ax.add_patch(patches.Rectangle(
        (box_x, box_y + (box_size - ribbon_w) / 2), box_size, ribbon_w,
        facecolor="#FFD166", edgecolor="#9A6B00", linewidth=0.9, zorder=9
    ))

    bow_y = box_y + box_size
    bow_cx = box_x + box_size / 2
    bow_w = 0.12 * effective_scale
    bow_h = 0.08 * effective_scale
    ax.add_patch(patches.Rectangle(
        (bow_cx - bow_w - 0.01 * effective_scale, bow_y), bow_w, bow_h,
        facecolor="#FFD166", edgecolor="#9A6B00", linewidth=0.9, zorder=9
    ))
    ax.add_patch(patches.Rectangle(
        (bow_cx + 0.01 * effective_scale, bow_y), bow_w, bow_h,
        facecolor="#FFD166", edgecolor="#9A6B00", linewidth=0.9, zorder=9
    ))


def draw_santa_at_chimney(
    ax,
    x=6.15,
    y=2.42,
    hand_target_x=7.36,
    hand_target_y=4.15,
    scale=0.82,
    hat_scale=1.0,
    hat_triangle_scale=1.1,
    hat_tilted_right=True,
    holding_gift=True,
    custom_gift_scale=1.0
):
    """Rysuje Świętego Mikołaja na równym poziomie z kominem."""
    for leg_dx in [-0.26, 0.26]:
        ax.add_patch(patches.Rectangle(
            (x + leg_dx * scale - 0.11 * scale, y - 0.04), 0.22 * scale, 0.40 * scale,
            facecolor="#B51D1D", edgecolor="#780000", linewidth=1.5, zorder=4
        ))
        ax.add_patch(patches.FancyBboxPatch(
            (x + leg_dx * scale - 0.14 * scale, y - 0.07), 0.30 * scale, 0.18 * scale,
            boxstyle="round,pad=0.02,rounding_size=0.05",
            facecolor="#1D1E22", edgecolor="#000000", linewidth=1.5, zorder=5
        ))

    suit_y = y + 0.32 * scale
    suit_pts = np.array([
        [x - 0.72 * scale, suit_y],
        [x + 0.72 * scale, suit_y],
        [x + 0.48 * scale, suit_y + 1.22 * scale],
        [x - 0.48 * scale, suit_y + 1.22 * scale]
    ])
    ax.add_patch(patches.Polygon(suit_pts, closed=True, facecolor="#D62828", edgecolor="#780000", linewidth=2, zorder=5))

    ax.add_patch(patches.Rectangle(
        (x - 0.58 * scale, suit_y + 0.40 * scale), 1.16 * scale, 0.20 * scale,
        facecolor="#1D1E22", edgecolor="#000000", linewidth=1.5, zorder=6
    ))
    ax.add_patch(patches.FancyBboxPatch(
        (x - 0.15 * scale, suit_y + 0.36 * scale), 0.30 * scale, 0.28 * scale,
        boxstyle="round,pad=0.02,rounding_size=0.04",
        facecolor="#F4C430", edgecolor="#8A6500", linewidth=1.4, zorder=7
    ))

    for i in range(2):
        button_y = suit_y + (0.74 + i * 0.24) * scale
        ax.add_patch(patches.Circle(
            (x + 0.05 * scale, button_y), 0.06 * scale,
            facecolor="#FFFFFF", edgecolor="#CCCCCC", linewidth=1, zorder=7
        ))

    shoulder_y = suit_y + 1.04 * scale
    hands = [
        (x - 0.22 * scale, shoulder_y + 0.04 * scale, hand_target_x - 0.04, hand_target_y + 0.06, "#B81D1D", 4),
        (x + 0.34 * scale, shoulder_y - 0.04 * scale, hand_target_x + 0.07, hand_target_y - 0.03, "#D62828", 7),
    ]
    for sx, sy, hx, hy, arm_color, arm_z in hands:
        ax.plot([sx, hx], [sy, hy], color="#780000", linewidth=12 * scale, solid_capstyle="round", zorder=arm_z)
        ax.plot([sx, hx], [sy, hy], color=arm_color, linewidth=8.8 * scale, solid_capstyle=
