"""
BIL4123 — Moth-Flame Optimization (MFO)
300 DPI Akademik Grafik, Diyagram, Gercek 2D Simulasyon ve LaTeX Denklem Uretici
Tema: Akademik Gece & Alev (Night & Flame)
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge, Polygon
from PIL import Image

OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ── Renk Paleti: Akademik Gece & Alev ──────────────────────────────────────────
DARK_BG = "#0F172A"
DARK_CARD = "#1E293B"
DARK_BORDER = "#334155"
LIGHT_BG = "#F8FAFC"
LIGHT_CARD = "#FFFFFF"
LIGHT_BORDER = "#CBD5E1"

FLAME = "#E85D04"
FLAME_BRIGHT = "#F97316"
AMBER = "#F59E0B"
GOLD = "#FBBF24"
BLUE = "#0284C7"
SKY = "#38BDF8"
NAVY = "#1E3A5F"
GREEN = "#15803D"
MINT = "#34D399"
RED = "#DC2626"
TEXT_DARK = "#0F172A"
TEXT_MUTED = "#475569"
TEXT_LIGHT = "#F1F5F9"
TEXT_LIGHT_MUTED = "#CBD5E1"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "mathtext.fontset": "dejavusans",
    "axes.unicode_minus": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
})


def save_fig(fig: plt.Figure, name: str, transparent: bool = False, pad: float = 0.12) -> Path:
    path = OUT_DIR / name
    fig.savefig(
        path,
        dpi=300,
        bbox_inches="tight",
        pad_inches=pad,
        transparent=transparent,
        facecolor="none" if transparent else fig.get_facecolor(),
    )
    plt.close(fig)
    return path


# ── 1. Biyolojik Ilham: Enine Yonelim (Transverse Orientation) ────────────────
def make_fig01_transverse_orientation() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.4), facecolor=LIGHT_BG)
    fig.subplots_adjust(wspace=0.14)

    # ---- Sol Panel: Ay (Uzak Isik) -> Duz Ucus ----
    ax1.set_facecolor("#0F172A")
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6.2)
    ax1.set_xticks([])
    ax1.set_yticks([])
    for sp in ax1.spines.values():
        sp.set_edgecolor(BLUE)
        sp.set_linewidth(2.0)

    # Yildizlar
    rng = np.random.default_rng(7)
    ax1.scatter(rng.uniform(0.3, 9.7, 30), rng.uniform(0.5, 5.9, 30),
                s=rng.uniform(2, 10, 30), color="#E2E8F0", alpha=0.55, zorder=1)

    # Ay (Ustte sag)
    moon = Circle((8.25, 4.45), 0.44, color="#FEF08A", zorder=4)
    ax1.add_patch(moon)
    moon_glow = Circle((8.25, 4.45), 0.68, color="#FEF08A", alpha=0.18, zorder=3)
    ax1.add_patch(moon_glow)
    ax1.text(8.25, 3.68, "Ay\n(Uzak Işık)", color="#FEF08A", fontsize=8.4,
             ha="center", va="top", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#0F172A", alpha=0.75, edgecolor="none"))

    # Paralel isinlar
    for x0 in [1.4, 3.0, 4.6, 6.2, 7.8]:
        ax1.annotate("", xy=(x0 - 0.65, 0.85), xytext=(x0 + 1.0, 5.25),
                     arrowprops=dict(arrowstyle="->", color="#FDE047", lw=1.0,
                                     ls="--", alpha=0.45), zorder=2)

    # Guve duz rotasi
    route_x = np.array([1.2, 8.6])
    route_y = np.array([1.5, 2.35])
    ax1.plot(route_x, route_y, color=SKY, lw=2.8, zorder=5)
    ax1.annotate("", xy=(8.6, 2.35), xytext=(7.6, 2.23),
                 arrowprops=dict(arrowstyle="-|>", color=SKY, lw=2.8, mutation_scale=16), zorder=5)

    # 3 guve noktasi ve sabit alpha acisi
    for px in [2.3, 4.5, 6.7]:
        py = 1.5 + (px - 1.2) * (2.35 - 1.5) / (8.6 - 1.2)
        ax1.scatter([px], [py], s=95, color="#FFFFFF", edgecolor=SKY, lw=1.8, zorder=6)
        # Sabit aci yayi (isik yonu yukari-sag, rota hafif yukari-sag)
        arc = Wedge((px, py), 0.48, 6.5, 71.0, width=0.05, color="#34D399", zorder=5)
        ax1.add_patch(arc)
        ax1.text(px + 0.44, py + 0.36, "α", color="#34D399", fontsize=10.5, fontweight="bold")

    # Etiket
    ax1.text(5.0, 5.82, "1. Uzak Işık Kaynağı (Ay): Düz Rota",
             color="#FFFFFF", fontsize=11.0, ha="center", va="top", fontweight="bold")
    ax1.text(5.0, 0.55, "Paralel ışınlar → sabit α açısı → doğrusal uçuş",
             color="#CBD5E1", fontsize=8.8, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.32", facecolor="#1E293B", edgecolor=SKY, lw=0.9))

    # ---- Sag Panel: Alev (Yakin Yapay Isik) -> Spiral Tuzak ----
    ax2.set_facecolor("#0F172A")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6.2)
    ax2.set_xticks([])
    ax2.set_yticks([])
    for sp in ax2.spines.values():
        sp.set_edgecolor(FLAME_BRIGHT)
        sp.set_linewidth(2.0)

    cx, cy = 5.0, 2.95
    # Radyal isik isinlari
    for deg in np.linspace(0, 360, 12, endpoint=False):
        rad = np.deg2rad(deg)
        ax2.plot([cx, cx + 3.4 * np.cos(rad)], [cy, cy + 2.4 * np.sin(rad)],
                 color=AMBER, lw=0.95, ls="--", alpha=0.32, zorder=1)

    # Alev pariltisi ve sekli
    for r, a, c in [(1.1, 0.14, FLAME_BRIGHT), (0.72, 0.25, AMBER), (0.42, 0.42, GOLD)]:
        ax2.add_patch(Circle((cx, cy), r, color=c, alpha=a, zorder=2))
    flame_poly = Polygon([[cx, cy + 0.55], [cx - 0.24, cy + 0.05],
                          [cx - 0.17, cy - 0.24], [cx, cy - 0.30],
                          [cx + 0.17, cy - 0.24], [cx + 0.24, cy + 0.05]],
                         closed=True, facecolor=FLAME_BRIGHT, edgecolor=GOLD, lw=1.2, zorder=6)
    ax2.add_patch(flame_poly)
    flame_inner = Polygon([[cx, cy + 0.28], [cx - 0.11, cy - 0.02],
                           [cx, cy - 0.18], [cx + 0.11, cy - 0.02]],
                          closed=True, facecolor="#FEF08A", edgecolor="none", zorder=7)
    ax2.add_patch(flame_inner)

    # Logaritmik spiral guve yorungesi
    theta = np.linspace(0.15, 3.6 * np.pi, 500)
    r_sp = 3.15 * np.exp(-0.22 * theta)
    sx = cx + r_sp * np.cos(theta)
    sy = cy + 0.72 * r_sp * np.sin(theta)
    ax2.plot(sx, sy, color=SKY, lw=2.6, zorder=4)

    # Yon oklari
    for idx in [55, 165, 290]:
        ax2.annotate("", xy=(sx[idx + 5], sy[idx + 5]), xytext=(sx[idx], sy[idx]),
                     arrowprops=dict(arrowstyle="-|>", color=SKY, lw=2.0, mutation_scale=13), zorder=5)

    # Baslangic guvesi
    ax2.scatter([sx[0]], [sy[0]], s=110, color="#FFFFFF", edgecolor=SKY, lw=2.0, zorder=8)
    ax2.text(sx[0] + 0.02, sy[0] - 0.36, "Güve\n(Başlangıç)", color="#E0F2FE",
             fontsize=8.2, ha="center", va="top", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.16", facecolor="#0F172A", alpha=0.80, edgecolor="none"))
    ax2.scatter([sx[140]], [sy[140]], s=75, color="#FFFFFF", edgecolor=SKY, lw=1.6, zorder=8)
    ax2.text(cx, cy - 0.82, "Alev (F)", color=GOLD, fontsize=8.8, ha="center", va="top", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#0F172A", alpha=0.88, edgecolor=AMBER, lw=0.7), zorder=9)

    ax2.text(5.0, 5.82, "2. Yakın Yapay Işık (Alev): Spiral Tuzak",
             color="#FFFFFF", fontsize=11.0, ha="center", va="top", fontweight="bold")
    ax2.text(5.0, 0.55, "Radyal ışınlar → sabit α çabası → logaritmik spiral",
             color="#FED7AA", fontsize=8.8, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.32", facecolor="#1E293B", edgecolor=FLAME_BRIGHT, lw=0.9))

    save_fig(fig, "fig01_transverse_orientation.png", pad=0.06)


# ── 2. Logaritmik Spiral Denklemi (1B + 2B) ───────────────────────────────────
def make_fig02_logarithmic_spiral() -> None:
    fig = plt.figure(figsize=(6.8, 4.6), facecolor=LIGHT_BG)
    gs = fig.add_gridspec(2, 1, height_ratios=[1.22, 1.0], hspace=0.44)

    # Ust: 1B S(M, F) vs t
    ax1 = fig.add_subplot(gs[0])
    ax1.set_facecolor(LIGHT_CARD)
    b = 1.0
    F_pos = 0.0
    M_pos = 10.0
    D = abs(F_pos - M_pos)
    t = np.linspace(-1.0, 1.0, 500)
    S = D * np.exp(b * t) * np.cos(2 * np.pi * t) + F_pos

    # Alevin obur tarafi (S < F)
    ax1.fill_between(t, S, F_pos, where=(S < F_pos), color="#DBEAFE", alpha=0.75,
                     label="Alevin öbür tarafı (cos 2πt < 0)")
    ax1.axhline(F_pos, color=FLAME, lw=2.0, ls="--", label="Alev konumu ($F_j = 0$)")
    ax1.plot(t, S, color=BLUE, lw=2.5, label="$S(M_i, F_j)$ eğrisi ($b=1$)")

    # Kritik noktalar
    pts = [
        (-1.0, D * np.exp(-1) * np.cos(-2 * np.pi), "t = -1\n(En yakın)", (0.14, 5.2), FLAME),
        (0.0, D * np.exp(0) * np.cos(0), "t = 0\n($M_i$ başlangıç)", (0.04, 15.0), NAVY),
        (1.0, D * np.exp(1) * np.cos(2 * np.pi), "t = +1\n(En uzak)", (-0.30, 21.0), GREEN),
    ]
    for tx, ty, lbl, offset, col in pts:
        ax1.scatter([tx], [ty], s=72, color=col, zorder=6, edgecolor="#FFFFFF", lw=1.2)
        ax1.annotate(lbl, xy=(tx, ty), xytext=(tx + offset[0], offset[1]),
                     fontsize=7.6, color=col, fontweight="bold", ha="center",
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.0))

    ax1.set_xlim(-1.08, 1.08)
    ax1.set_ylim(-14, 30)
    ax1.set_xlabel("Rastgele konum parametresi $t \\in [r, 1]$", fontsize=9.0, color=TEXT_DARK)
    ax1.set_ylabel("Konum $S(M_i, F_j)$", fontsize=9.0, color=TEXT_DARK)
    ax1.set_title("1B Spiral Güncelleme Profili ($M_i = 10,\\; F_j = 0,\\; b = 1$)",
                  fontsize=10.2, fontweight="bold", color=TEXT_DARK, pad=8)
    ax1.grid(True, color="#E2E8F0", lw=0.7)
    ax1.legend(loc="upper left", fontsize=7.2, frameon=True, facecolor="#FFFFFF", edgecolor=LIGHT_BORDER)
    ax1.tick_params(labelsize=8.0, colors=TEXT_MUTED)

    # Alt: 2B Logaritmik Spiral Gorunumu
    ax2 = fig.add_subplot(gs[1])
    ax2.set_facecolor(LIGHT_CARD)
    tt = np.linspace(-1.2, 0.45, 500)
    rr = np.exp(0.95 * tt)
    ang = 2 * np.pi * tt
    xx = rr * np.cos(ang)
    yy = rr * np.sin(ang)

    ax2.plot(xx, yy, color=BLUE, lw=2.3, label="Logaritmik spiral yörünge")
    ax2.scatter([0], [0], s=170, marker="*", color=FLAME, edgecolor="#7C2D12", lw=0.8,
                zorder=6, label="Alev ($F_j$)")
    ax2.scatter([xx[-1]], [yy[-1]], s=75, color=NAVY, edgecolor="#FFFFFF", lw=1.2,
                zorder=6, label="Güve ($M_i$)")
    ax2.scatter([xx[0]], [yy[0]], s=55, color=GREEN, edgecolor="#FFFFFF", lw=1.0,
                zorder=6, label="Yakınsama ($t \\to -1$)")

    # 360 derece cevre tarama kesikli cemberi
    c_scan = Circle((0, 0), 0.72, fill=False, edgecolor=AMBER, ls=":", lw=1.4, label="360° çevre taraması")
    ax2.add_patch(c_scan)
    ax2.axhline(0, color="#CBD5E1", lw=0.7)
    ax2.axvline(0, color="#CBD5E1", lw=0.7)
    ax2.set_aspect("equal", adjustable="box")
    ax2.set_xlim(-1.60, 1.55)
    ax2.set_ylim(-1.12, 1.15)
    ax2.set_title("2B Alev Etrafında Logaritmik Spiral ve 360° Tarama",
                  fontsize=10.2, fontweight="bold", color=TEXT_DARK, pad=6)
    ax2.set_xlabel("$x_1$ ekseni", fontsize=8.5, color=TEXT_DARK)
    ax2.set_ylabel("$x_2$ ekseni", fontsize=8.5, color=TEXT_DARK)
    ax2.grid(True, color="#E2E8F0", lw=0.6)
    ax2.legend(loc="center left", bbox_to_anchor=(1.04, 0.5), fontsize=7.6,
               frameon=True, facecolor="#FFFFFF", edgecolor=LIGHT_BORDER)
    ax2.tick_params(labelsize=7.5, colors=TEXT_MUTED)

    save_fig(fig, "fig02_logarithmic_spiral.png", pad=0.08)


# ── 3. Adaptif Alev Azaltma ve Yakinsama Sabiti r ─────────────────────────────
def make_fig03_adaptive_flame_and_r() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.65), facecolor=LIGHT_BG)
    fig.subplots_adjust(wspace=0.25)

    N = 30
    T_max = 500
    iters = np.arange(1, T_max + 1)
    flame_no = np.round(N - iters * ((N - 1) / T_max))
    r_vals = -1.0 + iters * (-1.0 / T_max)

    # Sol: flame_no
    ax1.set_facecolor(LIGHT_CARD)
    ax1.axvspan(1, 170, color="#E0F2FE", alpha=0.55, label="Keşif ağırlıklı")
    ax1.axvspan(170, 340, color="#FEF3C7", alpha=0.45, label="Geçiş / Denge")
    ax1.axvspan(340, 500, color="#FFEDD5", alpha=0.65, label="Sömürü ağırlıklı")
    ax1.step(iters, flame_no, where="post", color=FLAME, lw=2.8, label="Aktif alev (flame_no)")
    ax1.scatter([1, 250, 500], [30, 16, 1], color=NAVY, s=50, zorder=5)
    ax1.annotate("N = 30\n(yüksek çeşitlilik)", xy=(1, 30), xytext=(88, 25.8),
                 fontsize=7.8, color=NAVY, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.9))
    ax1.annotate("1 alev ($F_1$)\n(odaklı sömürü)", xy=(500, 1), xytext=(378, 12.2),
                 fontsize=7.8, color=FLAME, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=FLAME, lw=0.9))
    ax1.set_title("Adaptif Alev Sayısı Azaltma ($N=30,\\; T_{max}=500$)",
                  fontsize=10.0, fontweight="bold", color=TEXT_DARK, pad=8)
    ax1.set_xlabel("İterasyon ($l$)", fontsize=9.0, color=TEXT_DARK)
    ax1.set_ylabel("Aktif Alev Sayısı (flame_no)", fontsize=9.0, color=TEXT_DARK)
    ax1.set_xlim(0, 510)
    ax1.set_ylim(0, 33.5)
    ax1.grid(True, color="#E2E8F0", lw=0.7)
    ax1.legend(loc="upper right", fontsize=7.2, frameon=True, facecolor="#FFFFFF", edgecolor=LIGHT_BORDER)
    ax1.tick_params(labelsize=8.0, colors=TEXT_MUTED)

    # Sag: r ve t in [r, 1] araligi
    ax2.set_facecolor(LIGHT_CARD)
    ax2.fill_between(iters, r_vals, np.ones_like(iters), color="#DBEAFE", alpha=0.65,
                     label="$t \\in [r, 1]$ rastgele aralığı")
    ax2.plot(iters, r_vals, color=BLUE, lw=2.8, label="$r$ (alt sınır: $-1 \\to -2$)")
    ax2.axhline(1.0, color=TEXT_MUTED, lw=1.2, ls="--", label="Üst sınır ($t = 1$)")
    ax2.axhline(-1.0, color=FLAME, lw=1.3, ls=":", label="Aleve en yakın ($t = -1$)")

    ax2.annotate("Başlangıç:\n$t \\in [-1, 1]$", xy=(12, -1.02), xytext=(32, -1.82),
                 fontsize=7.8, color=NAVY, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.9))
    ax2.annotate("Son iterasyon:\n$t \\in [-2, 1]$", xy=(495, -1.98), xytext=(310, -1.38),
                 fontsize=7.8, color=BLUE, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.9))
    ax2.set_title("Yakınsama Sabiti $r$ ve $t$ Aralığının Evrimi",
                  fontsize=10.0, fontweight="bold", color=TEXT_DARK, pad=8)
    ax2.set_xlabel("İterasyon ($l$)", fontsize=9.0, color=TEXT_DARK)
    ax2.set_ylabel("Parametre Değeri ($r$ ve $t$)", fontsize=9.0, color=TEXT_DARK)
    ax2.set_xlim(0, 510)
    ax2.set_ylim(-2.22, 1.32)
    ax2.grid(True, color="#E2E8F0", lw=0.7)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.02, 0.90), fontsize=7.0, frameon=True, facecolor="#FFFFFF", edgecolor=LIGHT_BORDER)
    ax2.tick_params(labelsize=8.0, colors=TEXT_MUTED)

    save_fig(fig, "fig03_adaptive_flame_and_r.png", pad=0.07)


# ── 4. MFO Algoritma Akis Semasi ──────────────────────────────────────────────
def _box(ax, x, y, w, h, text, fc, ec, tc=TEXT_DARK, fs=8.3, fw="bold", ls="round"):
    pad = 0.08
    if ls == "round":
        p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.14",
                           facecolor=fc, edgecolor=ec, lw=1.7, zorder=3)
    elif ls == "pill":
        p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad={pad},rounding_size=0.42",
                           facecolor=fc, edgecolor=ec, lw=1.9, zorder=3)
    else:
        cx, cy = x + w / 2, y + h / 2
        p = Polygon([[cx, y + h + 0.14], [x + w + 0.14, cy],
                     [cx, y - 0.14], [x - 0.14, cy]],
                    closed=True, facecolor=fc, edgecolor=ec, lw=1.7, zorder=3)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, color=tc, fontweight=fw, zorder=4, linespacing=1.25)


def _arrow(ax, x1, y1, x2, y2, col="#334155", lw=1.6, rad=0.0, label=None, lx=None, ly=None, lc=None):
    arr = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle="-|>,head_length=6,head_width=3.8",
                          color=col, lw=lw, zorder=2,
                          connectionstyle=f"arc3,rad={rad}")
    ax.add_patch(arr)
    if label:
        tx = lx if lx is not None else (x1 + x2) / 2
        ty = ly if ly is not None else (y1 + y2) / 2
        ax.text(tx, ty, label, fontsize=7.5, fontweight="bold",
                color=lc if lc else col, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.14", facecolor=LIGHT_BG, edgecolor="none"))


def make_fig04_mfo_flowchart() -> None:
    fig, ax = plt.subplots(figsize=(11.2, 5.25), facecolor=LIGHT_BG)
    ax.set_xlim(0, 14.5)
    ax.set_ylim(-0.55, 6.2)
    ax.axis("off")

    # Ust sira: Basla -> Baslatma -> Sinir & Uygunluk -> l == 1?
    _box(ax, 0.35, 4.55, 1.35, 0.72, "BAŞLA\n($l = 1$)", "#0F172A", "#0F172A", tc="#FFFFFF", fs=8.5, ls="pill")
    _box(ax, 2.35, 4.45, 2.35, 0.92, "1. Başlatma ($I$)\nRastgele $M$ matrisi\n($N \\times d$) üret", "#E0F2FE", BLUE, fs=8.2)
    _box(ax, 5.45, 4.45, 2.55, 0.92, "2. Değerlendirme\nSınır kontrolü yap ve\n$OM_i = f(M_i)$ hesapla", "#FFFFFF", NAVY, fs=8.2)
    _box(ax, 8.75, 4.45, 1.75, 0.92, "$l == 1$ mi?", "#FEF3C7", AMBER, fs=8.6, ls="diamond")

    # Sag iki dal: l==1 -> F=sort(M) | l>1 -> 2N->N Elitizm
    _box(ax, 11.40, 5.05, 2.55, 0.74, "İlk Alevler\n$F = \\mathrm{sort}(M),\\; OF = \\mathrm{sort}(OM)$", "#DCFCE7", GREEN, fs=7.7)
    _box(ax, 11.40, 3.70, 2.55, 0.92, "Elitizm ($2N \\to N$)\n$F_{t-1} \\cup M_t$ birleştir,\nsırala, en iyi $N$'i seç", "#DCFCE7", GREEN, fs=7.7)

    # Orta sira: flame_no & r -> i <= flame_no? -> Spiral Guncellemeler
    _box(ax, 9.65, 2.02, 2.95, 0.92, "3. Parametre Güncelleme\nflame_no azalt ($N \\to 1$)\n$r = -1 + l(-1/T_{max})$", "#FFEDD5", FLAME, fs=7.9)
    _box(ax, 6.85, 2.02, 1.95, 0.92, "$i \\leq$ flame_no\nmi?", "#FEF3C7", AMBER, fs=8.0, ls="diamond")
    _box(ax, 3.15, 2.62, 2.85, 0.80, "Kendi Alevi Etrafında\n$M_i = S(M_i, F_i)$  ($t \\in [r,1]$)", "#E0F2FE", BLUE, fs=7.8)
    _box(ax, 3.15, 1.32, 2.85, 0.80, "Son Aktif Alev Etrafında\n$M_i = S(M_i, F_{\\mathrm{flame\\_no}})$", "#FFEDD5", FLAME, fs=7.8)

    # Alt sira: l++ ve Durma kosulu -> Cikti
    _box(ax, 0.45, 2.02, 1.85, 0.92, "4. Durma ($T$)\n$l = l + 1$\n$l \\leq T_{max}$ mi?", "#FEF3C7", AMBER, fs=8.0, ls="diamond")
    _box(ax, 0.35, 0.25, 2.05, 0.78, "BİTİR: $F_1, OF_1$\n(Global En İyi)", "#0F172A", FLAME_BRIGHT, tc="#FFFFFF", fs=8.2, ls="pill")

    # Oklar (Ust)
    _arrow(ax, 1.78, 4.91, 2.27, 4.91)
    _arrow(ax, 4.78, 4.91, 5.37, 4.91)
    _arrow(ax, 8.08, 4.91, 8.61, 4.91)

    # l==1? -> Evet / Hayir
    _arrow(ax, 10.58, 5.10, 11.32, 5.42, col=GREEN, label="Evet", lx=10.88, ly=5.55, lc=GREEN)
    _arrow(ax, 10.58, 4.72, 11.32, 4.16, col=GREEN, label="Hayır", lx=10.76, ly=4.16, lc=GREEN)

    # Iki yesil kutudan -> Parametre Guncelleme
    ax.plot([14.03, 14.22, 14.22, 12.68], [5.42, 5.42, 2.48, 2.48], color="#334155", lw=1.6, zorder=1)
    ax.plot([14.03, 14.22], [4.16, 4.16], color="#334155", lw=1.6, zorder=1)
    _arrow(ax, 12.90, 2.48, 12.68, 2.48)

    # Parametre -> i <= flame_no? -> 2 spiral kutusu
    _arrow(ax, 9.57, 2.48, 8.94, 2.48)
    _arrow(ax, 6.72, 2.68, 6.08, 3.02, col=BLUE, label="Evet", lx=6.42, ly=3.12, lc=BLUE)
    _arrow(ax, 6.72, 2.26, 6.08, 1.72, col=FLAME, label="Hayır", lx=6.55, ly=1.62, lc=FLAME)

    # Spiral kutularindan -> Durma kosulu
    _arrow(ax, 3.07, 3.02, 2.38, 2.62, col=BLUE)
    _arrow(ax, 3.07, 1.72, 2.38, 2.34, col=FLAME)

    # Durma -> Evet (Dongu Geri: Degerlendirmeye) & Hayir (Bitir)
    _arrow(ax, 1.37, 1.88, 1.37, 1.11, col=FLAME, label="Hayır", lx=1.78, ly=1.48, lc=FLAME)
    ax.plot([1.37, 1.37, 6.72, 6.72], [3.08, 3.82, 3.82, 4.37], color=NAVY, lw=1.7, ls="--", zorder=1)
    _arrow(ax, 6.72, 4.12, 6.72, 4.37, col=NAVY, label="Evet (Yeni İterasyon)", lx=4.15, ly=3.98, lc=NAVY)

    # Faz rozetleri ayri alt seritte (SIFIR CAKISMA)
    badges = [
        (2.45, -0.25, "KEŞİF: Başlangıçta N farklı alev", "#E0F2FE", BLUE),
        (7.25, -0.25, "GEÇİŞ: Her iterasyonda flame_no azalır", "#FEF3C7", "#B45309"),
        (12.05, -0.25, "SÖMÜRÜ: Sonda tek en iyi alev (F₁)", "#FFEDD5", FLAME),
    ]
    for bx, by, txt, fc, ec in badges:
        ax.text(bx, by, txt, ha="center", va="center", fontsize=7.9, fontweight="bold",
                color=ec, bbox=dict(boxstyle="round,pad=0.34", facecolor=fc, edgecolor=ec, lw=1.15))

    save_fig(fig, "fig04_mfo_flowchart.png", pad=0.05)


# ── 5. Gercek Python MFO 2D Simulasyonu (Rastrigin) ───────────────────────────
def rastrigin(x: np.ndarray) -> np.ndarray:
    A = 10.0
    return A * x.shape[1] + np.sum(x ** 2 - A * np.cos(2 * np.pi * x), axis=1)


def run_mfo_2d(n: int = 30, t_max: int = 150, lb: float = -5.12, ub: float = 5.12, seed: int = 42):
    rng = np.random.default_rng(seed)
    d = 2
    b = 1.0
    M = rng.uniform(lb, ub, (n, d))
    F = M.copy()
    OF = np.full(n, np.inf)
    best_hist = []
    snapshots = {}

    for l in range(1, t_max + 1):
        flame_no = int(round(n - l * ((n - 1) / t_max)))
        M = np.clip(M, lb, ub)
        OM = rastrigin(M)

        if l == 1:
            order = np.argsort(OM)
            F = M[order].copy()
            OF = OM[order].copy()
        else:
            comb_pos = np.vstack([F, M])
            comb_fit = np.concatenate([OF, OM])
            order = np.argsort(comb_fit)[:n]
            F = comb_pos[order].copy()
            OF = comb_fit[order].copy()

        best_hist.append(float(OF[0]))
        if l in (1, 40, t_max):
            snapshots[l] = (M.copy(), F[:flame_no].copy(), float(OF[0]), flame_no)

        r = -1.0 + l * (-1.0 / t_max)
        for i in range(n):
            target = F[i] if i < flame_no else F[flame_no - 1]
            for j in range(d):
                D = abs(target[j] - M[i, j])
                t = (r - 1.0) * rng.random() + 1.0
                M[i, j] = D * np.exp(b * t) * np.cos(2 * np.pi * t) + target[j]

    return snapshots, best_hist


def make_fig05_mfo_2d_simulation() -> dict:
    snapshots, best_hist = run_mfo_2d(n=30, t_max=150, seed=42)

    gx = np.linspace(-5.12, 5.12, 220)
    gy = np.linspace(-5.12, 5.12, 220)
    GX, GY = np.meshgrid(gx, gy)
    GZ = 20.0 + (GX ** 2 - 10.0 * np.cos(2 * np.pi * GX)) + (GY ** 2 - 10.0 * np.cos(2 * np.pi * GY))

    fig, axes = plt.subplots(1, 4, figsize=(12.2, 3.35), facecolor=DARK_BG,
                             gridspec_kw={"width_ratios": [1, 1, 1, 1.18]})
    fig.subplots_adjust(wspace=0.28, left=0.04, right=0.98, top=0.80, bottom=0.17)

    panel_titles = [
        (1, "İterasyon 1 — Keşif"),
        (40, "İterasyon 40 — Odaklanma"),
        (150, "İterasyon 150 — Sömürü"),
    ]
    for ax, (it, title) in zip(axes[:3], panel_titles):
        M_snap, F_snap, best_val, fno = snapshots[it]
        ax.set_facecolor(DARK_CARD)
        ax.contourf(GX, GY, GZ, levels=20, cmap="magma_r", alpha=0.72)
        ax.scatter(M_snap[:, 0], M_snap[:, 1], s=26, color=SKY, edgecolor="#0F172A",
                   lw=0.5, label="Güveler ($M$)", zorder=5)
        ax.scatter(F_snap[:, 0], F_snap[:, 1], s=58, marker="*", color=GOLD,
                   edgecolor="#7C2D12", lw=0.5, label="Aktif Alevler ($F$)", zorder=6)
        ax.scatter([0], [0], s=70, marker="+", color=MINT, lw=2.0, label="Global min (0,0)", zorder=7)
        ax.set_xlim(-5.12, 5.12)
        ax.set_ylim(-5.12, 5.12)
        ax.set_title(title, fontsize=9.2, fontweight="bold", color=TEXT_LIGHT, pad=7)
        ax.set_xlabel("$x_1$", fontsize=8.0, color=TEXT_LIGHT_MUTED)
        ax.set_ylabel("$x_2$", fontsize=8.0, color=TEXT_LIGHT_MUTED)
        ax.tick_params(labelsize=7.0, colors=TEXT_LIGHT_MUTED)
        for sp in ax.spines.values():
            sp.set_edgecolor(DARK_BORDER)
        ax.text(0.03, 0.04, f"flame_no={fno}\nOF₁={best_val:.3f}",
                transform=ax.transAxes, fontsize=7.0, color="#FFFFFF", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#0F172A", alpha=0.84, edgecolor=FLAME_BRIGHT, lw=0.8))

    # Yakinsama egrisi
    axc = axes[3]
    axc.set_facecolor(DARK_CARD)
    iters = np.arange(1, len(best_hist) + 1)
    yvals = np.maximum(np.array(best_hist), 1e-10)
    axc.semilogy(iters, yvals, color=FLAME_BRIGHT, lw=2.5, label="En iyi $OF_1$")
    axc.fill_between(iters, yvals, 1e-10, color=FLAME_BRIGHT, alpha=0.14)
    axc.scatter([1, 40, 150], [yvals[0], yvals[39], yvals[-1]], color=GOLD, s=36, zorder=5)
    axc.annotate(f"Başlangıç:\n{best_hist[0]:.2f}", xy=(1, yvals[0]), xytext=(40, yvals[0] * 0.25),
                 fontsize=7.1, color=GOLD, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=GOLD, lw=0.8))
    axc.annotate(f"Nihai:\n{best_hist[-1]:.2e}", xy=(150, yvals[-1]), xytext=(86, 1e-4),
                 fontsize=7.1, color=MINT, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=MINT, lw=0.8))
    axc.set_title("Yakınsama Eğrisi (Log Ölçek)", fontsize=9.2, fontweight="bold", color=TEXT_LIGHT, pad=7)
    axc.set_xlabel("İterasyon ($l$)", fontsize=8.0, color=TEXT_LIGHT_MUTED)
    axc.set_ylabel("En İyi Uygunluk $OF_1$", fontsize=8.0, color=TEXT_LIGHT_MUTED)
    axc.grid(True, which="both", color=DARK_BORDER, lw=0.55, alpha=0.7)
    axc.tick_params(labelsize=7.0, colors=TEXT_LIGHT_MUTED)
    for sp in axc.spines.values():
        sp.set_edgecolor(DARK_BORDER)

    # Ortak ust lejant
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False,
               fontsize=8.2, labelcolor=TEXT_LIGHT, bbox_to_anchor=(0.40, 0.99))

    save_fig(fig, "fig05_mfo_2d_simulation.png", pad=0.06)
    return {
        "iter_1_best": best_hist[0],
        "iter_40_best": best_hist[39],
        "iter_150_best": best_hist[-1],
    }


# ── 6. Uygulama Alanlari Radyal Haritasi ──────────────────────────────────────
def make_fig06_application_map() -> None:
    fig, ax = plt.subplots(figsize=(6.4, 4.9), facecolor=LIGHT_BG)
    ax.set_xlim(-4.05, 4.05)
    ax.set_ylim(-3.15, 3.15)
    ax.axis("off")

    # Merkez halka ve dugum
    ax.add_patch(Circle((0, 0), 1.75, fill=False, edgecolor="#CBD5E1", lw=1.2, ls="--", zorder=1))
    ax.add_patch(Circle((0, 0), 0.74, facecolor=DARK_BG, edgecolor=FLAME, lw=3.0, zorder=4))
    ax.text(0, 0.08, "MFO", color="#FFFFFF", fontsize=14.5, ha="center", va="center", fontweight="bold", zorder=5)
    ax.text(0, -0.26, "Uygulama\nAlanları", color=GOLD, fontsize=7.2, ha="center", va="center", fontweight="bold", zorder=5)

    domains = [
        (90, "Enerji / PV\nAllam 2016", FLAME, "#FFEDD5"),
        (45, "Güç Sistemleri\nOPF · Buch 2017", "#B45309", "#FEF3C7"),
        (0, "Mekanik Tasarım\nMirjalili 2015", NAVY, "#E2E8F0"),
        (315, "Kontrol / PID\nDhyani 2018", BLUE, "#E0F2FE"),
        (270, "WSN & FANET\nBharany 2022", "#0F766E", "#CCFBF1"),
        (225, "Tıbbi Teşhis\nWang 2017", "#BE123C", "#FFE4E6"),
        (180, "Öznitelik Seçimi\nB-MFO · 2021", "#6D28D9", "#EDE9FE"),
        (135, "Görüntü İşleme\nAziz 17 · Khan 21", GREEN, "#DCFCE7"),
    ]
    Rx, Ry = 2.65, 2.38
    for deg, label, ec, fc in domains:
        rad = np.deg2rad(deg)
        dx = Rx * np.cos(rad)
        dy = Ry * np.sin(rad)
        ax.plot([0.72 * np.cos(rad), dx * 0.74], [0.72 * np.sin(rad), dy * 0.74],
                color=ec, lw=2.0, alpha=0.8, zorder=2)
        bw, bh = 1.92, 0.78
        box = FancyBboxPatch((dx - bw / 2, dy - bh / 2), bw, bh,
                             boxstyle="round,pad=0.06,rounding_size=0.18",
                             facecolor=fc, edgecolor=ec, lw=1.8, zorder=5)
        ax.add_patch(box)
        ax.text(dx, dy, label, ha="center", va="center", fontsize=7.6,
                color=TEXT_DARK, fontweight="bold", zorder=6, linespacing=1.22)

    save_fig(fig, "fig06_application_map.png", pad=0.05)


# ── 7. LaTeX Denklem Kartlari (Seffaf, 300 DPI) ───────────────────────────────
def make_equation(name: str, lines: list[tuple[str, float, str]], figsize=(6.0, 1.4)):
    fig = plt.figure(figsize=figsize, facecolor="none")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    n = len(lines)
    for i, (txt, fs, col) in enumerate(lines):
        y = 1.0 - (i + 0.5) / n
        ax.text(0.5, y, txt, ha="center", va="center", fontsize=fs, color=col)
    save_fig(fig, name, transparent=True, pad=0.04)


def _draw_matrix(ax, x0, y0, w, h, rows, col_color=TEXT_DARK, label_left="", sub_right="", fs=10.5):
    """matplotlib mathtext'in desteklemedigi bmatrix yerine kusursuz vektor matris cizer."""
    lw = 1.6
    tick = 0.14
    # Sol koseli parantez
    ax.plot([x0 + tick, x0, x0, x0 + tick], [y0 + h, y0 + h, y0, y0], color=col_color, lw=lw)
    # Sag koseli parantez
    ax.plot([x0 + w - tick, x0 + w, x0 + w, x0 + w - tick], [y0 + h, y0 + h, y0, y0], color=col_color, lw=lw)
    # Sol etiket (orn M =)
    if label_left:
        ax.text(x0 - 0.12, y0 + h / 2, label_left, ha="right", va="center", fontsize=fs + 1.8, color=col_color, fontweight="bold")
    # Sag alt indis (orn n x d)
    if sub_right:
        ax.text(x0 + w + 0.08, y0 - 0.02, sub_right, ha="left", va="bottom", fontsize=fs - 1.8, color=TEXT_MUTED)
    nrows = len(rows)
    ncols = len(rows[0])
    for r, row in enumerate(rows):
        cy = y0 + h - (r + 0.5) * (h / nrows)
        for c, val in enumerate(row):
            cx = x0 + (c + 0.5) * (w / ncols)
            ax.text(cx, cy, val, ha="center", va="center", fontsize=fs, color=col_color)


def make_matrices_eq() -> None:
    fig = plt.figure(figsize=(5.8, 2.55), facecolor="none")
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 10.0)
    ax.set_ylim(0, 4.4)
    ax.axis("off")

    # M matrisi ve OM vektoru
    m_rows = [
        [r"$m_{1,1}$", r"$m_{1,2}$", r"$\cdots$", r"$m_{1,d}$"],
        [r"$m_{2,1}$", r"$m_{2,2}$", r"$\cdots$", r"$m_{2,d}$"],
        [r"$\vdots$", r"$\vdots$", r"$\ddots$", r"$\vdots$"],
        [r"$m_{n,1}$", r"$m_{n,2}$", r"$\cdots$", r"$m_{n,d}$"],
    ]
    om_rows = [[r"$OM_1$"], [r"$OM_2$"], [r"$\vdots$"], [r"$OM_n$"]]
    _draw_matrix(ax, 1.35, 2.35, 4.25, 1.75, m_rows, col_color=TEXT_DARK, label_left=r"$M =$", sub_right=r"$n \times d$", fs=10.2)
    _draw_matrix(ax, 7.65, 2.35, 1.25, 1.75, om_rows, col_color=TEXT_DARK, label_left=r"$OM =$", sub_right=r"$n \times 1$", fs=10.2)

    # F matrisi ve OF vektoru
    f_rows = [
        [r"$f_{1,1}$", r"$f_{1,2}$", r"$\cdots$", r"$f_{1,d}$"],
        [r"$f_{2,1}$", r"$f_{2,2}$", r"$\cdots$", r"$f_{2,d}$"],
        [r"$\vdots$", r"$\vdots$", r"$\ddots$", r"$\vdots$"],
        [r"$f_{n,1}$", r"$f_{n,2}$", r"$\cdots$", r"$f_{n,d}$"],
    ]
    of_rows = [[r"$OF_1$"], [r"$OF_2$"], [r"$\vdots$"], [r"$OF_n$"]]
    _draw_matrix(ax, 1.35, 0.25, 4.25, 1.75, f_rows, col_color=FLAME, label_left=r"$F =$", sub_right=r"$n \times d$", fs=10.2)
    _draw_matrix(ax, 7.65, 0.25, 1.25, 1.75, of_rows, col_color=FLAME, label_left=r"$OF =$", sub_right=r"$n \times 1$", fs=10.2)

    save_fig(fig, "eq_matrices.png", transparent=True, pad=0.05)


def make_all_equations() -> None:
    # Baslatma
    make_equation(
        "eq_init.png",
        [
            (r"$M(i, j) = (ub_j - lb_j) \cdot \mathrm{rand}() + lb_j$", 14.5, TEXT_DARK),
            (r"$\forall i \in \{1,\dots,n\},\quad \forall j \in \{1,\dots,d\}$", 10.2, TEXT_MUTED),
        ],
        figsize=(5.4, 0.92),
    )

    # Matrisler M, OM, F, OF
    make_matrices_eq()

    # Spiral Denklemi
    make_equation(
        "eq_spiral.png",
        [
            (r"$M_i = S(M_i, F_j) = D_i \cdot e^{b t} \cdot \cos(2\pi t) + F_j$", 15.0, TEXT_DARK),
            (r"$D_i = |F_j - M_i|,\qquad b = 1,\qquad t \in [r, 1]$", 11.8, FLAME),
        ],
        figsize=(6.2, 1.15),
    )

    # Adaptif flame_no ve r
    make_equation(
        "eq_flame_r.png",
        [
            (r"$\mathrm{flame\_no} = \mathrm{round}\left( N - l \cdot \frac{N - 1}{T_{\max}} \right)$", 13.2, FLAME),
            (r"$r = -1 + l \cdot \left(\frac{-1}{T_{\max}}\right), \qquad t = (r-1)\cdot\mathrm{rand}() + 1$", 10.8, BLUE),
        ],
        figsize=(5.8, 1.28),
    )

    # Zaman karmasikligi
    make_equation(
        "eq_complexity.png",
        [
            (r"En kötü durum:   $O\left(T\,(n^2 + n d)\right)$", 12.6, FLAME),
            (r"Ortalama durum:   $O\left(T\,(n\log n + n d)\right)$", 12.6, BLUE),
        ],
        figsize=(4.9, 1.05),
    )


def build_manifest(sim_stats: dict) -> None:
    manifest = {"images": {}, "simulation": sim_stats}
    for p in sorted(OUT_DIR.glob("*.png")):
        with Image.open(p) as im:
            w, h = im.size
        manifest["images"][p.name] = {
            "width_px": w,
            "height_px": h,
            "aspect_ratio": round(w / h, 4),
            "bytes": p.stat().st_size,
        }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    print("Grafikler uretiliyor...")
    make_fig01_transverse_orientation()
    make_fig02_logarithmic_spiral()
    make_fig03_adaptive_flame_and_r()
    make_fig04_mfo_flowchart()
    sim_stats = make_fig05_mfo_2d_simulation()
    make_fig06_application_map()
    make_all_equations()
    build_manifest(sim_stats)
    print(f"Tamamlandi! Simulasyon sonuclari: {sim_stats}")
    for p in sorted(OUT_DIR.glob("*.png")):
        print(f"  - {p.name} ({p.stat().st_size:,} bayt)")
