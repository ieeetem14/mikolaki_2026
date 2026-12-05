import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Interaktywny Święty Mikołaj", page_icon="🎅", layout="centered")

st.title("Interaktywny Święty Mikołaj 🎅❄️")
st.write("Dostosuj wygląd Mikołaja i zimową aurę za pomocą poniższych kontrolek!")

# --- Kontrolki Streamlit ---
col1, col2 = st.columns(2)
with col1:
    beard_scale = st.slider("Rozmiar brody Mikołaja", min_value=0.5, max_value=2.0, value=1.0, step=0.1)
    body_scale = st.slider("Wielkość ciała (brzucha)", min_value=0.6, max_value=1.5, value=1.0, step=0.1)
    snow_count = st.slider("Intensywność opadów śniegu", min_value=10, max_value=150, value=50, step=10)

with col2:
    sack_scale = st.slider("Wielkość worka z prezentami", min_value=0.5, max_value=2.0, value=1.0, step=0.1)
    suit_color = st.color_picker("Kolor ubrania Mikołaja", "#E74C3C")
    accent_color = st.color_picker("Kolor rękawic i butów", "#2C3E50")

# --- Generowanie wykresu ---
fig, ax = plt.subplots(figsize=(9, 9))
ax.set_aspect('equal')
ax.axis('off')

# Tło (zimowe, ciemnoniebieskie niebo)
ax.set_facecolor('#1a2a6c')
fig.patch.set_facecolor('#1a2a6c')

# Gwiazdy w tle
np.random.seed(42)
stars_x = np.random.uniform(-10, 10, 30)
stars_y = np.random.uniform(-10, 10, 30)
ax.scatter(stars_x, stars_y, color='white', s=np.random.uniform(5, 15, 30), alpha=0.5)

# Dynamiczny opadający śnieg (generowany na żądanie na podstawie suwaka)
np.random.seed(100)
snow_x = np.random.uniform(-10, 10, snow_count)
snow_y = np.random.uniform(-10, 10, snow_count)
snow_sizes = np.random.uniform(10, 80, snow_count)
snow_alphas = np.random.uniform(0.4, 0.9, snow_count)
for sx, sy, size, alpha in zip(snow_x, snow_y, snow_sizes, snow_alphas):
    ax.scatter(sx, sy, color='white', s=size, alpha=alpha, edgecolors='none', zorder=4.5)

# --- 1. WOREK Z PREZENTAMI (Skalowany suwakiem) ---
sack_radius = 2.2 * sack_scale
sack_body = plt.Circle((-2.5, -2.5), sack_radius, color='#8B4513', zorder=1)
ax.add_patch(sack_body)

# Dynamiczne wiązanie worka dopasowane do jego rozmiaru
sack_neck = plt.Polygon([
    [-2.2, -2.5 + sack_radius * 0.86],
    [-1.4, -2.5 + sack_radius * 0.95],
    [-1.8, -2.5 + sack_radius * 1.09]
], color='#A0522D', zorder=1.2)
ax.add_patch(sack_neck)

ribbon1 = plt.Circle((-1.8, -2.5 + sack_radius * 0.95), 0.3 * sack_scale, color='#F1C40F', zorder=1.3)
ax.add_patch(ribbon1)

# --- 2. NOGI ---
leg_left = plt.Rectangle((-1.2 * body_scale, -5.2), 0.8 * body_scale, 1.5, color=suit_color, zorder=1.5)
leg_right = plt.Rectangle((0.4 * body_scale, -5.2), 0.8 * body_scale, 1.5, color=suit_color, zorder=1.5)
ax.add_patch(leg_left)
ax.add_patch(leg_right)

boot_left = plt.Polygon([[-1.5 * body_scale, -5.2], [-0.4 * body_scale, -5.2], [-0.4 * body_scale, -5.7], [-1.8 * body_scale, -5.7]], color=accent_color, zorder=1.6)
boot_right = plt.Polygon([[0.4 * body_scale, -5.2], [1.5 * body_scale, -5.2], [1.8 * body_scale, -5.7], [0.4 * body_scale, -5.7]], color=accent_color, zorder=1.6)
ax.add_patch(boot_left)
ax.add_patch(boot_right)

# --- 3. BRZUCH (Skalowany suwakiem) ---
belly_radius = 2.6 * body_scale
belly = plt.Circle((0, -2.2), belly_radius, color=suit_color, zorder=2)
ax.add_patch(belly)

belt_width = 4.8 * body_scale
belt = plt.Rectangle((-belt_width / 2, -2.5), belt_width, 0.6, color='#2C3E50', zorder=2.1)
ax.add_patch(belt)

buckle_outer = plt.Rectangle((-0.5, -2.65), 1.0, 0.9, color='#F1C40F', zorder=2.2)
buckle_inner = plt.Rectangle((-0.25, -2.45), 0.5, 0.5, color='#2C3E50', zorder=2.3)
ax.add_patch(buckle_outer)
ax.add_patch(buckle_inner)

button1 = plt.Circle((0, -0.8), 0.2, color='#2C3E50', zorder=2.2)
button2 = plt.Circle((0, -1.4), 0.2, color='#2C3E50', zorder=2.2)
ax.add_patch(button1)
ax.add_patch(button2)

# --- 4. GŁOWA I BRODA (Skalowana suwakiem) ---
# Główna baza brody
beard = plt.Circle((0, 0.8), 2.2 * beard_scale, color='#F0F0F0', zorder=3)
ax.add_patch(beard)

# Puszyste elementy brody skalowane suwakiem
beard_details = [
    (-1.2 * beard_scale, -0.4 * beard_scale + 0.8*(1-beard_scale), 0.8 * beard_scale),
    (1.2 * beard_scale, -0.4 * beard_scale + 0.8*(1-beard_scale), 0.8 * beard_scale),
    (0, -0.8 * beard_scale + 0.8*(1-beard_scale), 1.0 * beard_scale),
    (-1.8 * beard_scale, 0.5 * beard_scale + 0.8*(1-beard_scale), 0.6 * beard_scale),
    (1.8 * beard_scale, 0.5 * beard_scale + 0.8*(1-beard_scale), 0.6 * beard_scale),
    (-0.6 * beard_scale, -0.6 * beard_scale + 0.8*(1-beard_scale), 0.8 * beard_scale),
    (0.6 * beard_scale, -0.6 * beard_scale + 0.8*(1-beard_scale), 0.8 * beard_scale)
]
for x, y, r in beard_details:
    ax.add_patch(plt.Circle((x, y), r, color='#F0F0F0', zorder=3.1))

# Twarz
face = plt.Circle((0, 1.7), 1.4, color='#FFD1A9', zorder=3.2)
ax.add_patch(face)

# Oczy
eye_left = plt.Circle((-0.5, 1.9), 0.16, color='#2C3E50', zorder=3.4)
eye_right = plt.Circle((0.5, 1.9), 0.16, color='#2C3E50', zorder=3.4)
ax.add_patch(eye_left)
ax.add_patch(eye_right)

# Błyski w oczach
ax.add_patch(plt.Circle((-0.45, 1.96), 0.05, color='white', zorder=3.5))
ax.add_patch(plt.Circle((0.55, 1.96), 0.05, color='white', zorder=3.5))

# Różowe policzki
cheek_left = plt.Circle((-0.9, 1.6), 0.25, color='#FF8080', alpha=0.6, zorder=3.3)
cheek_right = plt.Circle((0.9, 1.6), 0.25, color='#FF8080', alpha=0.6, zorder=3.3)
ax.add_patch(cheek_left)
ax.add_patch(cheek_right)

# Nos
nose = plt.Circle((0, 1.6), 0.3, color='#E74C3C', zorder=3.6)
ax.add_patch(nose)

# Uśmiech
smile_x = np.linspace(-0.3, 0.3, 50)
smile_y = 1.25 + 0.15 * (smile_x**2) - 0.1
ax.plot(smile_x, smile_y, color='#C0392B', lw=3, solid_capstyle='round', zorder=3.5)

# Czapka Mikołaja
hat_x = [-1.4, 0, 1.4, 2.2, 1.8, 0]
hat_y = [2.6, 4.8, 2.6, 3.4, 3.8, 4.8]
hat = plt.Polygon(np.column_stack([hat_x, hat_y]), color=suit_color, zorder=3.3)
ax.add_patch(hat)

# Pompon
pompon = plt.Circle((2.2, 3.5), 0.45, color='white', zorder=3.5)
ax.add_patch(pompon)

# Futerko czapki
for x in np.linspace(-1.4, 1.4, 8):
    ax.add_patch(plt.Circle((x, 2.65), 0.35, color='white', zorder=3.4))

# --- 5. RĘCE ---
arm_left = plt.Polygon([[-1.5, -1.0], [-2.3, -1.8], [-1.8, -2.2], [-1.0, -1.5]], color=suit_color, zorder=2.5)
glove_left = plt.Circle((-2.1, -2.0), 0.35, color=accent_color, zorder=2.6)
ax.add_patch(arm_left)
ax.add_patch(glove_left)

arm_right = plt.Polygon([[1.5, -1.0], [2.5, -0.2], [2.2, 0.3], [1.2, -0.5]], color=suit_color, zorder=2.5)
glove_right = plt.Circle((2.4, 0.1), 0.35, color=accent_color, zorder=2.6)
ax.add_patch(arm_right)
ax.add_patch(glove_right)

# --- 6. ŚNIEŻYNKA ---
snowflake_center_x, snowflake_center_y = 3.8, 1.5
for angle in range(0, 360, 60):
    rad = np.radians(angle)
    x_end = snowflake_center_x + 1.2 * np.cos(rad)
    y_end = snowflake_center_y + 1.2 * np.sin(rad)
    ax.plot([snowflake_center_x, x_end], [snowflake_center_y, y_end], color='#AED6F1', lw=3.5, zorder=4)
    
    for dist in [0.5, 0.9]:
        bx = snowflake_center_x + dist * np.cos(rad)
        by = snowflake_center_y + dist * np.sin(rad)
        ax.plot([bx, bx + 0.35 * np.cos(rad + np.pi/4)], [by, by + 0.35 * np.sin(rad + np.pi/4)], color='#AED6F1', lw=2.5, zorder=4)
        ax.plot([bx, bx + 0.35 * np.cos(rad - np.pi/4)], [by, by + 0.35 * np.sin(rad - np.pi/4)], color='#AED6F1', lw=2.5, zorder=4)

# Ograniczenia osi
ax.set_xlim(-6, 6)
ax.set_ylim(-6, 6)

st.pyplot(fig)
