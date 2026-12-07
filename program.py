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
reindeer_custom_color = st.sidebar.color_picker(
    "Kolor sierści renifera",
    value="#8B5A2B"
)

# Pozostałe parametry sterujące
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
        ax.plot([sx, hx], [sy, hy], color=arm_color, linewidth=8.8 * scale, solid_capstyle="round", zorder=arm_z + 1)
        ax.add_patch(patches.Circle(
            (hx, hy), 0.15 * scale,
            facecolor="#1D1E22", edgecolor="#000000", linewidth=1.5, zorder=10
        ))

    if holding_gift:
        draw_gift_in_hands(ax, center_x=hand_target_x + 0.14, center_y=hand_target_y + 0.02, scale=scale, custom_gift_scale=custom_gift_scale)

    head_y = suit_y + 1.52 * scale
    ax.add_patch(patches.Circle(
        (x, head_y), 0.35 * scale,
        facecolor="#F7C59F", edgecolor="#B57C52", linewidth=1.8, zorder=6
    ))

    for eye_dx in [-0.12, 0.12]:
        ax.add_patch(patches.Circle(
            (x + eye_dx * scale, head_y + 0.05 * scale), 0.038 * scale,
            facecolor="#1A1A1A", zorder=8
        ))
    ax.add_patch(patches.Circle(
        (x + 0.05 * scale, head_y - 0.04 * scale), 0.06 * scale,
        facecolor="#E63946", edgecolor="#9B1B26", linewidth=1, zorder=8
    ))

    ax.add_patch(patches.Ellipse(
        (x, head_y - 0.23 * scale), 0.74 * scale, 0.55 * scale,
        facecolor="#FFFFFF", edgecolor="#D8DCE3", linewidth=1.8, zorder=7
    ))

    total_hat_scale = scale * hat_scale
    tri_scale = total_hat_scale * hat_triangle_scale
    base_y = head_y + 0.24 * scale

    if hat_tilted_right:
        tip_x = x + 0.92 * tri_scale
        tip_y = base_y + 0.56 * tri_scale
    else:
        tip_x = x - 0.92 * tri_scale
        tip_y = base_y + 0.56 * tri_scale

    hat_pts = np.array([
        [x - 0.44 * tri_scale, base_y],
        [x + 0.44 * tri_scale, base_y],
        [tip_x, tip_y]
    ])
    ax.add_patch(patches.Polygon(hat_pts, closed=True, facecolor="#D62828", edgecolor="#780000", linewidth=2, zorder=7))

    ax.add_patch(patches.FancyBboxPatch(
        (x - 0.48 * total_hat_scale, head_y + 0.16 * scale), 0.96 * total_hat_scale, 0.18 * total_hat_scale,
        boxstyle="round,pad=0.02,rounding_size=0.07",
        facecolor="#FFFFFF", edgecolor="#D8DCE3", linewidth=1.5, zorder=8
    ))

    ax.add_patch(patches.Circle(
        (tip_x, tip_y), 0.15 * total_hat_scale,
        facecolor="#FFFFFF", edgecolor="#D8DCE3", linewidth=1.5, zorder=8
    ))


def draw_large_sleigh_and_one_reindeer(ax, sleigh_x=1.45, roof_y=2.42, scale=1.22, red_nose=True, has_gift_sack=True, reindeer_color="#8B5A2B"):
    """Rysuje duże sanie oraz jednego renifera ze zmiennym kolorem."""
    runner_y = roof_y + 0.08 * scale
    ax.plot(
        [sleigh_x - 1.15 * scale, sleigh_x + 1.25 * scale],
        [runner_y, runner_y],
        color="#D4AF37", linewidth=4.2 * scale, solid_capstyle="round", zorder=4
    )
    front_arc_x = np.linspace(sleigh_x + 1.25 * scale, sleigh_x + 1.65 * scale, 18)
    front_arc_y = runner_y + 0.34 * scale * ((front_arc_x - (sleigh_x + 1.25 * scale)) / (0.40 * scale)) ** 1.6
    ax.plot(front_arc_x, front_arc_y, color="#D4AF37", linewidth=4.2 * scale, solid_capstyle="round", zorder=4)

    for dx in [-0.70, 0.65]:
        ax.plot(
            [sleigh_x + dx * scale, sleigh_x + dx * scale],
            [runner_y, runner_y + 0.26 * scale],
            color="#8D5B2C", linewidth=3.0 * scale, zorder=4
        )

    if has_gift_sack:
        sack_x = sleigh_x + 0.10 * scale
        sack_y = runner_y + 0.64 * scale
        sack_r = 0.44 * scale

        box_size = 0.40 * scale
        box_x = sack_x - 0.04 * scale
        box_y = sack_y + 0.28 * scale
        ax.add_patch(patches.Rectangle(
            (box_x, box_y), box_size, box_size,
            facecolor="#2A9D8F", edgecolor="#164A43", linewidth=1.6, zorder=4
        ))

        ax.add_patch(patches.Rectangle(
            (box_x + box_size * 0.42, box_y), box_size * 0.16, box_size,
            facecolor="#F4C430", edgecolor="#8A6500", linewidth=0.9, zorder=5
        ))
        ax.add_patch(patches.Rectangle(
            (box_x, box_y + box_size * 0.42), box_size, box_size * 0.16,
            facecolor="#F4C430", edgecolor="#8A6500", linewidth=0.9, zorder=5
        ))
        bow_y = box_y + box_size
        bow_cx = box_x + box_size * 0.50
        ax.add_patch(patches.Rectangle(
            (bow_cx - 0.11 * scale, bow_y), 0.10 * scale, 0.07 * scale,
            facecolor="#F4C430", edgecolor="#8A6500", linewidth=0.9, zorder=5
        ))
        ax.add_patch(patches.Rectangle(
            (bow_cx + 0.01 * scale, bow_y), 0.10 * scale, 0.07 * scale,
            facecolor="#F4C430", edgecolor="#8A6500", linewidth=0.9, zorder=5
        ))

        ax.add_patch(patches.Circle(
            (sack_x, sack_y), sack_r,
            facecolor="#C68B59", edgecolor="#6F4518", linewidth=1.8, zorder=5
        ))

    sleigh_body = np.array([
        [sleigh_x - 1.05 * scale, runner_y + 0.92 * scale],
        [sleigh_x - 0.80 * scale, runner_y + 0.24 * scale],
        [sleigh_x + 1.00 * scale, runner_y + 0.24 * scale],
        [sleigh_x + 1.42 * scale, runner_y + 0.96 * scale],
        [sleigh_x + 1.18 * scale, runner_y + 1.02 * scale],
        [sleigh_x + 0.86 * scale, runner_y + 0.46 * scale],
        [sleigh_x - 0.65 * scale, runner_y + 0.46 * scale],
        [sleigh_x - 0.82 * scale, runner_y + 0.98 * scale]
    ])
    ax.add_patch(patches.Polygon(sleigh_body, closed=True, facecolor="#C1121F", edgecolor="#660708", linewidth=2.0, zorder=6))

    ax.plot(
        [sleigh_x - 0.72 * scale, sleigh_x + 0.94 * scale],
        [runner_y + 0.36 * scale, runner_y + 0.36 * scale],
        color="#F4C430", linewidth=2.2 * scale, zorder=7
    )

    rx = sleigh_x + 2.35 * scale
    ry = roof_y + 0.04

    for leg_x in [rx - 0.28 * scale, rx - 0.11 * scale, rx + 0.16 * scale, rx + 0.32 * scale]:
        ax.plot([leg_x, leg_x], [ry, ry + 0.44 * scale], color="#6F4518", linewidth=3.0 * scale, zorder=4)

    ax.add_patch(patches.Ellipse(
        (rx, ry + 0.56 * scale), 0.84 * scale, 0.42 * scale,
        facecolor=reindeer_color, edgecolor="#4A2E14", linewidth=1.8, zorder=5
    ))

    neck_x = rx + 0.34 * scale
    neck_y = ry + 0.70 * scale
    head_x = rx + 0.54 * scale
    head_y = ry + 0.98 * scale
    ax.plot([neck_x, head_x], [neck_y, head_y], color=reindeer_color, linewidth=8.5 * scale, solid_capstyle="round", zorder=5)
    ax.add_patch(patches.Ellipse(
        (head_x + 0.08 * scale, head_y), 0.34 * scale, 0.24 * scale,
        facecolor=reindeer_color, edgecolor="#4A2E14", linewidth=1.6, zorder=6
    ))

    antler_x = head_x - 0.02 * scale
    antler_y = head_y + 0.11 * scale
    ax.plot([antler_x, antler_x - 0.10 * scale], [antler_y, antler_y + 0.28 * scale], color="#D4A373", linewidth=2.3 * scale, zorder=5)
    ax.plot([antler_x - 0.04 * scale, antler_x + 0.10 * scale], [antler_y + 0.16 * scale, antler_y + 0.26 * scale], color="#D4A373", linewidth=2.0 * scale, zorder=5)

    ax.add_patch(patches.Circle((head_x + 0.12 * scale, head_y + 0.04 * scale), 0.03 * scale, facecolor="#111111", zorder=7))

    if red_nose:
        nose_color = "#FF2A2A"
    else:
        nose_color = "#2B190C"
    ax.add_patch(patches.Circle((head_x + 0.24 * scale, head_y - 0.01 * scale), 0.048 * scale, facecolor=nose_color, zorder=7))

    ax.plot(
        [sleigh_x + 1.25 * scale, rx + 0.12 * scale],
        [runner_y + 0.52 * scale, ry + 0.62 * scale],
        color="#D4AF37", linewidth=1.7 * scale, zorder=6
    )


def draw_snowfall(ax, num_flakes=45, seed=2026):
    """Rysuje płatki śniegu w tle."""
    rng = np.random.default_rng(seed)
    xs = rng.uniform(0.3, 9.7, num_flakes)
    ys = rng.uniform(5.0, 8.6, num_flakes)
    radii = rng.uniform(0.03, 0.07, num_flakes)

    for i in range(num_flakes):
        ax.add_patch(patches.Circle(
            (xs[i], ys[i]), radii[i],
            facecolor="#FFFFFF", edgecolor="none", alpha=0.85, zorder=1
        ))


# --- Główna pętla renderująca aplikację Streamlit ---
roof_y = 2.35
chimney_x = 7.35
santa_x = 6.18
sleigh_x = 1.45
sleigh_scale = 1.22
hat_scale = 1.0
hat_triangle_scale = 1.1

fig, ax = plt.subplots(figsize=(11.5, 6.8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 9)
ax.set_aspect("equal")
ax.axis("off")

# Zimowe niebo
bands = 10
for i in range(bands):
    t = i / (bands - 1)
    color = (0.05 + 0.07 * t, 0.10 + 0.15 * t, 0.24 + 0.20 * t)
    y_pos = 9.0 - (i + 1) * (9.0 / bands)
    ax.add_patch(patches.Rectangle((0, y_pos), 10, 9.0 / bands + 0.04, facecolor=color, edgecolor="none", zorder=0))

# Księżyc
ax.add_patch(patches.Circle((8.8, 7.7), 0.58, facecolor="#FFF3B0", edgecolor="#E9D8A6", linewidth=1.5, zorder=1))

# Rysowanie elementów
draw_snowfall(ax, num_flakes=45, seed=2026)
chimney_top_y = draw_flat_snow_roof_and_chimney(ax, roof_y=roof_y, chimney_x=chimney_x, has_snow_cap=True)

draw_santa_at_chimney(
    ax,
    x=santa_x,
    y=roof_y + 0.10,
    hand_target_x=chimney_x + 0.08,
    hand_target_y=chimney_top_y - 0.04,
    scale=0.82,
    hat_scale=hat_scale,
    hat_triangle_scale=hat_triangle_scale,
    hat_tilted_right=True,
    holding_gift=holding_gift,
    custom_gift_scale=gift_scale_factor
)

draw_large_sleigh_and_one_reindeer(
    ax,
    sleigh_x=sleigh_x,
    roof_y=roof_y + 0.10,
    scale=sleigh_scale,
    red_nose=red_nose,
    has_gift_sack=has_gift_sack,
    reindeer_color=reindeer_custom_color
)

plt.tight_layout()

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
