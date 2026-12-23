/* ============================================================================
 * BIL4123 — "MFO: Alev Avı"
 * Sol/Orta Ekran: 2D Sürü/Isı Haritası + Canlı Log-Ölçekli Yakınsama Eğrisi
 * %100 Offline Uyumlu (ES module yok; window.MFO namespace'i)
 * ============================================================================ */
(function () {
  "use strict";

  const MFO = (window.MFO = window.MFO || {});

  // ── Soğuk Gece Isı Haritası Paleti (Zümrüt → Lacivert → Çivit/Mor) ─────────
  // Arka planda hiç turuncu/sıcak sarı yoktur; böylece sıcak alevler net ayrışır.
  const HEAT_STOPS = [
    { t: 0.00, c: [5, 59, 49] },    // #053b31 — optimum vadi (koyu zümrüt)
    { t: 0.16, c: [13, 92, 87] },   // #0d5c57 — koyu camgöbeği/teal
    { t: 0.30, c: [15, 76, 110] },  // #0f4c6e — derin okyanus mavisi
    { t: 0.46, c: [23, 37, 84] },   // #172554 — derin arduvaz mavisi
    { t: 0.62, c: [30, 27, 75] },   // #1e1b4b — gece yarısı lacivert
    { t: 0.76, c: [49, 46, 129] },  // #312e81 — zengin çivit
    { t: 0.89, c: [76, 29, 149] },  // #4c1d95 — kraliyet moru
    { t: 1.00, c: [91, 33, 182] },  // #5b21b6 — yüksek zirve moru
  ];

  function heatColor(norm) {
    const t = Math.max(0, Math.min(1, norm));
    for (let i = 0; i < HEAT_STOPS.length - 1; i++) {
      const a = HEAT_STOPS[i];
      const b = HEAT_STOPS[i + 1];
      if (t <= b.t) {
        const k = (t - a.t) / (b.t - a.t);
        return [
          (a.c[0] + (b.c[0] - a.c[0]) * k) | 0,
          (a.c[1] + (b.c[1] - a.c[1]) * k) | 0,
          (a.c[2] + (b.c[2] - a.c[2]) * k) | 0,
        ];
      }
    }
    return HEAT_STOPS[HEAT_STOPS.length - 1].c;
  }

  function roundRectPath(ctx, x, y, w, h, r) {
    const rr = Math.min(r, w * 0.5, h * 0.5);
    ctx.beginPath();
    ctx.moveTo(x + rr, y);
    ctx.lineTo(x + w - rr, y);
    ctx.quadraticCurveTo(x + w, y, x + w, y + rr);
    ctx.lineTo(x + w, y + h - rr);
    ctx.quadraticCurveTo(x + w, y + h, x + w - rr, y + h);
    ctx.lineTo(x + rr, y + h);
    ctx.quadraticCurveTo(x, y + h, x, y + h - rr);
    ctx.lineTo(x, y + rr);
    ctx.quadraticCurveTo(x, y, x + rr, y);
    ctx.closePath();
  }

  function clamp(v, lo, hi) {
    return v < lo ? lo : v > hi ? hi : v;
  }

  class OverviewRenderer {
    constructor(canvas, engine) {
      this.canvas = canvas;
      this.ctx = canvas.getContext("2d");
      this.engine = engine;
      this.bgCanvas = document.createElement("canvas");
      this.cachedKey = "";
      this.cachedSize = 0;
      this.plotRect = { x: 0, y: 0, w: 1, h: 1 };
    }

    _ensureHeatmap(size) {
      const key = `${this.engine.fnKey}_${Math.round(size)}`;
      if (this.cachedKey === key) return;
      this.cachedKey = key;
      this.cachedSize = size;

      const res = Math.max(160, Math.min(280, Math.round(size * 0.65)));
      this.bgCanvas.width = res;
      this.bgCanvas.height = res;
      const bctx = this.bgCanvas.getContext("2d");
      const img = bctx.createImageData(res, res);
      const { lb, ub, fn, maxViz } = this.engine.bench;
      const span = ub - lb;

      for (let py = 0; py < res; py++) {
        const wy = ub - (py / (res - 1)) * span;
        for (let px = 0; px < res; px++) {
          const wx = lb + (px / (res - 1)) * span;
          const val = fn(wx, wy);
          const norm = Math.pow(Math.min(1, val / maxViz), 0.55);
          const [r, g, b] = heatColor(norm);
          // İnce, soğuk-açık tonlu izohips kontur çizgileri
          const band = (norm * 14) % 1;
          const isContour = band < 0.042;
          const idx = (py * res + px) * 4;
          img.data[idx] = isContour ? Math.min(255, r + 14) : r;
          img.data[idx + 1] = isContour ? Math.min(255, g + 22) : g;
          img.data[idx + 2] = isContour ? Math.min(255, b + 32) : b;
          img.data[idx + 3] = 255;
        }
      }
      bctx.putImageData(img, 0, 0);
    }

    worldToScreen(wx, wy) {
      const { lb, ub } = this.engine.bench;
      const { x, y, w, h } = this.plotRect;
      const sx = x + ((wx - lb) / (ub - lb)) * w;
      const sy = y + ((ub - wy) / (ub - lb)) * h;
      return { sx, sy };
    }

    screenToWorld(sx, sy) {
      const { lb, ub } = this.engine.bench;
      const { x, y, w, h } = this.plotRect;
      const wx = lb + ((sx - x) / w) * (ub - lb);
      const wy = ub - ((sy - y) / h) * (ub - lb);
      return { wx, wy };
    }

    _drawFlameGlow(ctx, cx, cy, radius, alpha) {
      const grd = ctx.createRadialGradient(cx, cy, 0.8, cx, cy, radius);
      grd.addColorStop(0, `rgba(254, 249, 195, ${0.55 * alpha})`);
      grd.addColorStop(0.32, `rgba(249, 115, 22, ${0.55 * alpha})`);
      grd.addColorStop(1, "rgba(249, 115, 22, 0)");
      ctx.fillStyle = grd;
      ctx.beginPath();
      ctx.arc(cx, cy, radius, 0, Math.PI * 2);
      ctx.fill();
    }

    _drawFlameSilhouette(ctx, cx, cy, scale, flickerPhase, isBest, alpha, withRing) {
      const hMul = 0.93 + 0.1 * Math.sin(flickerPhase);
      const sway = Math.sin(flickerPhase * 1.37) * 0.95 * scale;
      const w = 6.2 * scale;
      const botY = cy + 5.2 * scale;
      const topY = cy - 9.4 * scale * hMul;

      ctx.save();
      ctx.globalAlpha = alpha;

      // En iyi alev (F₁) için parlak altın halka
      if (isBest && withRing) {
        const ringPulse = 1 + 0.08 * Math.sin(flickerPhase * 0.7);
        const rr = 11.8 * scale * ringPulse;
        ctx.beginPath();
        ctx.arc(cx, cy - 0.8 * scale, rr, 0, Math.PI * 2);
        ctx.strokeStyle = "rgba(251, 191, 36, 0.35)";
        ctx.lineWidth = 4;
        ctx.stroke();

        ctx.beginPath();
        ctx.arc(cx, cy - 0.8 * scale, rr, 0, Math.PI * 2);
        ctx.strokeStyle = "#FBBF24";
        ctx.lineWidth = 1.9;
        ctx.stroke();
      }

      // Dış damla (turuncu #F97316)
      ctx.beginPath();
      ctx.moveTo(cx + sway, topY);
      ctx.bezierCurveTo(
        cx + w * 0.95, cy - 2.6 * scale * hMul,
        cx + w * 1.15, botY - 1.2 * scale,
        cx, botY
      );
      ctx.bezierCurveTo(
        cx - w * 1.15, botY - 1.2 * scale,
        cx - w * 0.95, cy - 2.6 * scale * hMul,
        cx + sway, topY
      );
      ctx.closePath();
      ctx.fillStyle = "#F97316";
      ctx.fill();
      ctx.strokeStyle = "rgba(124, 45, 18, 0.85)";
      ctx.lineWidth = Math.max(0.7, 0.85 * scale);
      ctx.stroke();

      // Orta katman (#FBBF24)
      const mw = w * 0.64;
      const mTop = cy - 4.8 * scale * hMul;
      const mBot = botY - 0.9 * scale;
      ctx.beginPath();
      ctx.moveTo(cx + sway * 0.55, mTop);
      ctx.bezierCurveTo(
        cx + mw * 0.95, cy - 0.5 * scale,
        cx + mw * 1.1, mBot - 0.8 * scale,
        cx, mBot
      );
      ctx.bezierCurveTo(
        cx - mw * 1.1, mBot - 0.8 * scale,
        cx - mw * 0.95, cy - 0.5 * scale,
        cx + sway * 0.55, mTop
      );
      ctx.closePath();
      ctx.fillStyle = "#FBBF24";
      ctx.fill();

      // İç sıcak çekirdek (#FEF9C3)
      const iw = w * 0.34;
      const iTop = cy - 1.1 * scale * hMul;
      const iBot = botY - 1.7 * scale;
      ctx.beginPath();
      ctx.moveTo(cx + sway * 0.2, iTop);
      ctx.bezierCurveTo(
        cx + iw, cy + 1.1 * scale,
        cx + iw * 1.05, iBot - 0.4 * scale,
        cx, iBot
      );
      ctx.bezierCurveTo(
        cx - iw * 1.05, iBot - 0.4 * scale,
        cx - iw, cy + 1.1 * scale,
        cx + sway * 0.2, iTop
      );
      ctx.closePath();
      ctx.fillStyle = "#FEF9C3";
      ctx.fill();

      ctx.restore();
    }

    _drawExtinguished(ctx, cx, cy, arm, alpha) {
      ctx.save();
      ctx.globalAlpha = alpha;
      ctx.lineCap = "round";
      // Koyu kontrast kontur
      ctx.strokeStyle = "rgba(15, 23, 42, 0.72)";
      ctx.lineWidth = 2.8;
      ctx.beginPath();
      ctx.moveTo(cx - arm, cy - arm);
      ctx.lineTo(cx + arm, cy + arm);
      ctx.moveTo(cx + arm, cy - arm);
      ctx.lineTo(cx - arm, cy + arm);
      ctx.stroke();

      // Sönük gri × işareti
      ctx.strokeStyle = "#94A3B8";
      ctx.lineWidth = 1.4;
      ctx.beginPath();
      ctx.moveTo(cx - arm, cy - arm);
      ctx.lineTo(cx + arm, cy + arm);
      ctx.moveTo(cx + arm, cy - arm);
      ctx.lineTo(cx - arm, cy + arm);
      ctx.stroke();
      ctx.restore();
    }

    _drawGlobalMin(ctx, cx, cy, arm, ringR, pulse) {
      if (ringR > 0) {
        ctx.beginPath();
        ctx.arc(cx, cy, ringR + pulse * 4, 0, Math.PI * 2);
        ctx.strokeStyle = `rgba(52, 211, 153, ${0.42 + 0.35 * pulse})`;
        ctx.lineWidth = 1.5;
        ctx.stroke();
      }
      ctx.lineCap = "round";
      ctx.strokeStyle = "rgba(6, 78, 59, 0.85)";
      ctx.lineWidth = 3.2;
      ctx.beginPath();
      ctx.moveTo(cx - arm, cy);
      ctx.lineTo(cx + arm, cy);
      ctx.moveTo(cx, cy - arm);
      ctx.lineTo(cx, cy + arm);
      ctx.stroke();

      ctx.strokeStyle = "#34D399";
      ctx.lineWidth = 1.9;
      ctx.beginPath();
      ctx.moveTo(cx - arm, cy);
      ctx.lineTo(cx + arm, cy);
      ctx.moveTo(cx, cy - arm);
      ctx.lineTo(cx, cy + arm);
      ctx.stroke();
    }

    _drawMoth(ctx, cx, cy, angle, wingPhase, size, wingFill, wingStroke, isSelected, time) {
      const flap = 0.7 + 0.3 * Math.sin(wingPhase);
      ctx.save();
      ctx.translate(cx, cy);

      if (isSelected) {
        const pulse = 1 + 0.08 * Math.sin((time || 0) * 5.2);
        const hr = size * 1.95 * pulse;
        ctx.beginPath();
        ctx.arc(0, 0, hr, 0, Math.PI * 2);
        ctx.strokeStyle = "rgba(251, 191, 36, 0.32)";
        ctx.lineWidth = 4.2;
        ctx.stroke();

        ctx.beginPath();
        ctx.arc(0, 0, hr, 0, Math.PI * 2);
        ctx.strokeStyle = "#FBBF24";
        ctx.lineWidth = 2.0;
        ctx.stroke();
      }

      ctx.rotate(-angle); // ekran Y ekseni ters

      // Ön ve arka kanatlar
      ctx.fillStyle = wingFill;
      ctx.strokeStyle = wingStroke;
      ctx.lineWidth = Math.max(0.85, size * 0.16);
      ctx.lineJoin = "round";
      for (const side of [-1, 1]) {
        ctx.beginPath();
        ctx.moveTo(size * 0.52, 0);
        ctx.quadraticCurveTo(
          size * 0.25, side * size * 1.48 * flap,
          -size * 0.58, side * size * 1.02 * flap
        );
        ctx.quadraticCurveTo(
          -size * 0.85, side * size * 0.52 * flap,
          -size * 0.32, side * size * 0.18
        );
        ctx.quadraticCurveTo(
          -size * 0.52, side * size * 0.56 * flap,
          -size * 0.86, side * size * 0.32 * flap
        );
        ctx.quadraticCurveTo(-size * 0.56, side * size * 0.08, -size * 0.58, 0);
        ctx.closePath();
        ctx.fill();
        ctx.stroke();
      }

      // İnce antenler
      ctx.strokeStyle = "#E2E8F0";
      ctx.lineWidth = Math.max(0.65, size * 0.1);
      ctx.beginPath();
      ctx.moveTo(size * 0.52, -size * 0.08);
      ctx.lineTo(size * 0.92, -size * 0.34);
      ctx.moveTo(size * 0.52, size * 0.08);
      ctx.lineTo(size * 0.92, size * 0.34);
      ctx.stroke();

      // Net beyaz gövde
      ctx.fillStyle = "#FFFFFF";
      ctx.strokeStyle = wingStroke;
      ctx.lineWidth = Math.max(0.6, size * 0.09);
      ctx.beginPath();
      ctx.ellipse(0, 0, size * 0.58, size * 0.21, 0, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.restore();
    }

    _drawBadge(ctx, text, cx, cy, bg, border, fg, fontSize, clampToPlot) {
      ctx.save();
      ctx.font = `bold ${fontSize}px system-ui, sans-serif`;
      const tw = ctx.measureText(text).width;
      const padX = Math.max(4, fontSize * 0.48);
      const bw = tw + padX * 2;
      const bh = fontSize + 6;
      let x = cx - bw * 0.5;
      let y = cy - bh * 0.5;
      if (clampToPlot) {
        const pr = this.plotRect;
        x = clamp(x, pr.x + 2, pr.x + pr.w - bw - 2);
        y = clamp(y, pr.y + 2, pr.y + pr.h - bh - 2);
      }
      roundRectPath(ctx, x, y, bw, bh, 4.5);
      ctx.fillStyle = bg;
      ctx.fill();
      ctx.strokeStyle = border;
      ctx.lineWidth = 1.2;
      ctx.stroke();

      ctx.fillStyle = fg;
      ctx.textAlign = "center";
      ctx.textBaseline = "middle";
      ctx.fillText(text, x + bw * 0.5, y + bh * 0.5 + 0.5);
      ctx.restore();
    }

    _drawLegendStrip(ctx, cw, legendH) {
      ctx.fillStyle = "#0B1222";
      ctx.fillRect(0, 0, cw, legendH);
      ctx.strokeStyle = "#1E293B";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(0, legendH - 0.5);
      ctx.lineTo(cw, legendH - 0.5);
      ctx.stroke();

      const isCompact = cw < 460;
      const items = isCompact
        ? [
            { key: "flame", label: "Alev", iconW: 13 },
            { key: "best", label: "F₁", iconW: 16 },
            { key: "moth", label: "Güve", iconW: 14 },
            { key: "ext", label: "Sönen", iconW: 11 },
            { key: "global", label: "Min", iconW: 13 },
          ]
        : [
            { key: "flame", label: "Aktif Alev", iconW: 14 },
            { key: "best", label: "En İyi F₁", iconW: 18 },
            { key: "moth", label: "Güve (Mᵢ)", iconW: 16 },
            { key: "ext", label: "Sönen", iconW: 12 },
            { key: "global", label: "Global Min", iconW: 14 },
          ];

      let fontSize = isCompact ? 10.5 : 10.5;
      let gap = isCompact ? 11 : 16;
      const measureTotal = () => {
        ctx.font = `600 ${fontSize}px system-ui, sans-serif`;
        let sum = 0;
        for (let i = 0; i < items.length; i++) {
          sum += items[i].iconW + 4 + ctx.measureText(items[i].label).width;
          if (i < items.length - 1) sum += gap;
        }
        return sum;
      };

      let total = measureTotal();
      if (total > cw - 16) {
        gap = 10;
        fontSize = 9.5;
        total = measureTotal();
      }
      if (total > cw - 12) {
        gap = 7;
        fontSize = 8.8;
        total = measureTotal();
      }

      let cursorX = Math.max(8, (cw - total) * 0.5);
      const cy = legendH * 0.5;
      ctx.font = `600 ${fontSize}px system-ui, sans-serif`;
      ctx.textAlign = "left";
      ctx.textBaseline = "middle";

      for (const item of items) {
        const iconCx = cursorX + item.iconW * 0.5;
        if (item.key === "flame") {
          this._drawFlameSilhouette(ctx, iconCx, cy + 1, 0.58, 0.6, false, 1, false);
        } else if (item.key === "best") {
          this._drawFlameSilhouette(ctx, iconCx, cy + 0.5, 0.62, 0.9, true, 1, true);
        } else if (item.key === "moth") {
          this._drawMoth(ctx, iconCx, cy, 0, 1.1, 4.9, "#38BDF8", "#082F49", false, 0);
        } else if (item.key === "ext") {
          this._drawExtinguished(ctx, iconCx, cy, 3.3, 0.85);
        } else if (item.key === "global") {
          this._drawGlobalMin(ctx, iconCx, cy, 4.2, 0, 0);
        }

        cursorX += item.iconW + 4;
        ctx.fillStyle = "#CBD5E1";
        ctx.fillText(item.label, cursorX, cy + 0.5);
        cursorX += ctx.measureText(item.label).width + gap;
      }
    }

    render() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const cw = this.canvas.clientWidth;
      const ch = this.canvas.clientHeight;
      if (cw < 10 || ch < 10) return;

      if (this.canvas.width !== Math.round(cw * dpr) || this.canvas.height !== Math.round(ch * dpr)) {
        this.canvas.width = Math.round(cw * dpr);
        this.canvas.height = Math.round(ch * dpr);
      }

      const ctx = this.ctx;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = "#090F1E";
      ctx.fillRect(0, 0, cw, ch);

      // Üstte kare harita ile çakışmayan görsel gösterge şeridi
      const legendH = 30;
      this._drawLegendStrip(ctx, cw, legendH);

      const padL = cw < 460 ? 28 : 38;
      const padR = cw < 460 ? 10 : 16;
      const padT = legendH + 8;
      const padB = cw < 460 ? 22 : 26;
      const side = Math.max(80, Math.min(cw - padL - padR, ch - padT - padB));
      const ox = padL + (cw - padL - padR - side) * 0.5;
      const oy = padT + (ch - padT - padB - side) * 0.5;
      this.plotRect = { x: ox, y: oy, w: side, h: side };

      this._ensureHeatmap(side);
      ctx.imageSmoothingEnabled = true;
      ctx.drawImage(this.bgCanvas, ox, oy, side, side);

      const eng = this.engine;
      const isMoon = eng.bioMode === "moon" && eng.mode === "watch";

      // Ay Modu: paralel sarı ışık ışınları katmanı
      if (isMoon) {
        ctx.save();
        ctx.beginPath();
        ctx.rect(ox, oy, side, side);
        ctx.clip();
        const ma = -eng.moonHeadingAngle; // ekran ekseni
        const dx = Math.cos(ma);
        const dy = Math.sin(ma);
        const nx = -dy;
        const ny = dx;
        ctx.strokeStyle = "rgba(254, 240, 138, 0.28)";
        ctx.lineWidth = 1.4;
        ctx.setLineDash([6, 6]);
        for (let off = -side; off <= side; off += 38) {
          const mx = ox + side * 0.5 + nx * off;
          const my = oy + side * 0.5 + ny * off;
          ctx.beginPath();
          ctx.moveTo(mx - dx * side, my - dy * side);
          ctx.lineTo(mx + dx * side, my + dy * side);
          ctx.stroke();
        }
        ctx.restore();
      }

      // Global minimum hedef işaretleri (+)
      const pulse = 0.65 + 0.35 * Math.sin(eng.time * 4.2);
      for (const g of eng.bench.globals) {
        const { sx, sy } = this.worldToScreen(g.x, g.y);
        this._drawGlobalMin(ctx, sx, sy, 6, 9.5, pulse);
      }

      // Güve hareket izleri — önce seçili olmayanlar (ince), sonra seçili (altın)
      for (let i = 0; i < eng.moths.length; i++) {
        const isSel = eng.mode === "watch" && i === eng.selectedMothIdx;
        if (isSel) continue;
        const m = eng.moths[i];
        if (m.trail.length < 2) continue;
        ctx.beginPath();
        for (let k = 0; k < m.trail.length; k++) {
          const p = this.worldToScreen(m.trail[k].x, m.trail[k].y);
          if (k === 0) ctx.moveTo(p.sx, p.sy);
          else ctx.lineTo(p.sx, p.sy);
        }
        ctx.strokeStyle = "rgba(56, 189, 248, 0.18)";
        ctx.lineWidth = 0.9;
        ctx.stroke();
      }

      if (eng.mode === "watch" && eng.moths[eng.selectedMothIdx]) {
        const sel = eng.moths[eng.selectedMothIdx];
        if (sel.trail.length >= 2) {
          ctx.beginPath();
          for (let k = 0; k < sel.trail.length; k++) {
            const p = this.worldToScreen(sel.trail[k].x, sel.trail[k].y);
            if (k === 0) ctx.moveTo(p.sx, p.sy);
            else ctx.lineTo(p.sx, p.sy);
          }
          ctx.strokeStyle = "rgba(251, 191, 36, 0.9)";
          ctx.lineWidth = 2.3;
          ctx.stroke();
        }
      }

      // Oyuncu izi (Oyun Modu)
      if (eng.mode === "game" && eng.player.trail.length >= 2) {
        ctx.beginPath();
        for (let k = 0; k < eng.player.trail.length; k++) {
          const pt = this.worldToScreen(eng.player.trail[k].x, eng.player.trail[k].y);
          if (k === 0) ctx.moveTo(pt.sx, pt.sy);
          else ctx.lineTo(pt.sx, pt.sy);
        }
        ctx.strokeStyle = "rgba(52, 211, 153, 0.92)";
        ctx.lineWidth = 2.6;
        ctx.stroke();
      }

      // Seçili güve -> Hedef alev kesikli altın vektörü ve D etiketi
      let vecPill = null;
      if (eng.mode === "watch" && eng.bioMode === "flame") {
        const sel = eng.moths[eng.selectedMothIdx];
        const f = sel ? eng.flames[sel.targetFlameIdx] : null;
        if (sel && f) {
          const pm = this.worldToScreen(sel.dispX, sel.dispY);
          const pf = this.worldToScreen(f.x, f.y);
          const lineLen = Math.hypot(pf.sx - pm.sx, pf.sy - pm.sy);
          ctx.save();
          // Koyu ince alt çizgiyle kontrastı güçlendir
          ctx.strokeStyle = "rgba(15, 23, 42, 0.55)";
          ctx.lineWidth = 3.2;
          ctx.setLineDash([6, 4]);
          ctx.beginPath();
          ctx.moveTo(pm.sx, pm.sy);
          ctx.lineTo(pf.sx, pf.sy);
          ctx.stroke();

          ctx.strokeStyle = "#FBBF24";
          ctx.lineWidth = 1.7;
          ctx.beginPath();
          ctx.moveTo(pm.sx, pm.sy);
          ctx.lineTo(pf.sx, pf.sy);
          ctx.stroke();
          ctx.restore();

          if (lineLen > 40) {
            const distVal = Math.hypot(f.x - sel.dispX, f.y - sel.dispY);
            const fmtD = distVal >= 10 ? distVal.toFixed(1) : distVal >= 1 ? distVal.toFixed(2) : distVal.toFixed(3);
            vecPill = {
              text: `D=${fmtD}`,
              x: (pm.sx + pf.sx) * 0.5,
              y: (pm.sy + pf.sy) * 0.5,
            };
          }
        }
      }

      // Sönük alevler (i >= flameNo) — belirgin gri × işareti
      const extAlpha = isMoon ? 0.25 : 0.65;
      for (let i = eng.flames.length - 1; i >= eng.flameNo; i--) {
        const f = eng.flames[i];
        const { sx, sy } = this.worldToScreen(f.x, f.y);
        this._drawExtinguished(ctx, sx, sy, 3.6, extAlpha);
      }

      // Aktif alevler (i < flameNo) — önce sıcak haleler, sonra alev silüetleri
      const flameAlphaScale = isMoon ? 0.22 : 1.0;
      const activeLimit = Math.min(eng.flameNo, eng.flames.length);
      for (let i = activeLimit - 1; i >= 0; i--) {
        const f = eng.flames[i];
        const { sx, sy } = this.worldToScreen(f.x, f.y);
        const isBest = i === 0;
        const flick = eng.time * 8.5 + i * 1.7;
        const glowR = (isBest ? 24 : 14.5) * (0.94 + 0.1 * Math.sin(flick));
        this._drawFlameGlow(ctx, sx, sy, glowR, flameAlphaScale);
      }
      for (let i = activeLimit - 1; i >= 0; i--) {
        const f = eng.flames[i];
        const { sx, sy } = this.worldToScreen(f.x, f.y);
        const isBest = i === 0;
        const flick = eng.time * 8.5 + i * 1.7;
        this._drawFlameSilhouette(
          ctx, sx, sy,
          isBest ? 1.32 : 0.88,
          flick,
          isBest,
          flameAlphaScale,
          isBest
        );
      }

      // Güveler — önce seçili olmayanlar, seçili en üstte
      for (let i = 0; i < eng.moths.length; i++) {
        const isSel = eng.mode === "watch" && i === eng.selectedMothIdx;
        if (isSel) continue;
        const m = eng.moths[i];
        const { sx, sy } = this.worldToScreen(m.dispX, m.dispY);
        this._drawMoth(ctx, sx, sy, m.heading, m.wingPhase, 5.5, "#38BDF8", "#082F49", false, eng.time);
      }

      let selMothBadge = null;
      if (eng.mode === "watch" && eng.moths[eng.selectedMothIdx]) {
        const sel = eng.moths[eng.selectedMothIdx];
        const { sx, sy } = this.worldToScreen(sel.dispX, sel.dispY);
        this._drawMoth(ctx, sx, sy, sel.heading, sel.wingPhase, 7.6, "#38BDF8", "#082F49", true, eng.time);
        const label = `M#${(sel.id != null ? sel.id : eng.selectedMothIdx) + 1}`;
        selMothBadge = { text: label, x: sx, y: sy + 22 };
      }

      // Oyuncu Güvesi (en üstte)
      if (eng.mode === "game") {
        const p = eng.player;
        const { sx, sy } = this.worldToScreen(p.x, p.y);
        const g = ctx.createRadialGradient(sx, sy, 2, sx, sy, 22);
        g.addColorStop(0, "rgba(52, 211, 153, 0.72)");
        g.addColorStop(1, "rgba(52, 211, 153, 0)");
        ctx.fillStyle = g;
        ctx.beginPath();
        ctx.arc(sx, sy, 22, 0, Math.PI * 2);
        ctx.fill();
        this._drawMoth(ctx, sx, sy, p.heading, eng.time * 18, 9.2, "#34D399", "#064E3B", false, eng.time);
        this._drawBadge(ctx, "SEN", sx, sy - 19, "rgba(6, 78, 59, 0.92)", "#34D399", "#ECFDF5", 9, true);
      }

      // Mesafe hapı D=<val> (kesikli vektörün tam ortasında)
      if (vecPill) {
        this._drawBadge(
          ctx, vecPill.text, vecPill.x, vecPill.y,
          "rgba(15, 23, 42, 0.88)", "#FBBF24", "#FEF08A", 9, true
        );
      }

      // Alev etiketleri (F₃, F₂ ve en üstte F₁)
      if (!isMoon) {
        const subLabels = ["F₁", "F₂", "F₃"];
        for (let i = Math.min(2, activeLimit - 1); i >= 0; i--) {
          const f = eng.flames[i];
          const { sx, sy } = this.worldToScreen(f.x, f.y);
          if (i === 0) {
            this._drawBadge(
              ctx, subLabels[i], sx, sy - 23,
              "rgba(124, 45, 18, 0.94)", "#FBBF24", "#FEF9C3", 9.5, true
            );
          } else {
            this._drawBadge(
              ctx, subLabels[i], sx, sy - 16,
              "rgba(15, 23, 42, 0.86)", "#F97316", "#FDE68A", 8.5, true
            );
          }
        }
      }

      // Seçili güve etiketi (M#<id+1>)
      if (selMothBadge) {
        this._drawBadge(
          ctx, selMothBadge.text, selMothBadge.x, selMothBadge.y,
          "rgba(8, 47, 73, 0.92)", "#FBBF24", "#E0F2FE", 9, true
        );
      }

      // Harita çerçevesi ve temiz eksen etiketleri (lb, 0, ub)
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 1.25;
      ctx.strokeRect(ox, oy, side, side);

      const { lb, ub } = eng.bench;
      ctx.fillStyle = "#94A3B8";
      ctx.font = "10px system-ui, sans-serif";
      ctx.textBaseline = "alphabetic";
      ctx.textAlign = "center";
      ctx.fillText(lb.toFixed(1), ox, oy + side + 14);
      ctx.fillText("0", ox + side * 0.5, oy + side + 14);
      ctx.fillText(ub.toFixed(1), ox + side, oy + side + 14);

      ctx.textAlign = "right";
      ctx.fillText(ub.toFixed(1), ox - 6, oy + 9);
      ctx.fillText("0", ox - 6, oy + side * 0.5 + 3);
      ctx.fillText(lb.toFixed(1), ox - 6, oy + side);
    }
  }

  // ── Log-Ölçekli Yakınsama Grafiği ──────────────────────────────────────────
  class ConvergenceRenderer {
    constructor(canvas, engine) {
      this.canvas = canvas;
      this.ctx = canvas.getContext("2d");
      this.engine = engine;
    }

    render() {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const cw = this.canvas.clientWidth;
      const ch = this.canvas.clientHeight;
      if (cw < 20 || ch < 20) return;

      if (this.canvas.width !== Math.round(cw * dpr) || this.canvas.height !== Math.round(ch * dpr)) {
        this.canvas.width = Math.round(cw * dpr);
        this.canvas.height = Math.round(ch * dpr);
      }

      const ctx = this.ctx;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.fillStyle = "#0B1222";
      ctx.fillRect(0, 0, cw, ch);

      const padL = 40, padR = 10, padT = 19, padB = 18;
      const w = cw - padL - padR;
      const h = ch - padT - padB;
      const eng = this.engine;

      const minLog = -6;
      const maxLog = 2.4;

      // Arka plan grafik alanı
      ctx.fillStyle = "#0F172A";
      ctx.fillRect(padL, padT, w, h);

      // Yatay ızgara ve temiz log eksen değerleri
      ctx.strokeStyle = "#1E293B";
      ctx.lineWidth = 1;
      for (let lg = -6; lg <= 2; lg += 2) {
        const y = padT + (1 - (lg - minLog) / (maxLog - minLog)) * h;
        ctx.beginPath();
        ctx.moveTo(padL, y);
        ctx.lineTo(padL + w, y);
        ctx.stroke();

        ctx.fillStyle = "#64748B";
        ctx.font = "9px ui-monospace, monospace";
        ctx.textAlign = "right";
        ctx.textBaseline = "middle";
        ctx.fillText(`1e${lg}`, padL - 4, y);
      }

      // L-şeklinde net eksen çizgileri
      ctx.strokeStyle = "#334155";
      ctx.lineWidth = 1.1;
      ctx.beginPath();
      ctx.moveTo(padL, padT);
      ctx.lineTo(padL, padT + h);
      ctx.lineTo(padL + w, padT + h);
      ctx.stroke();

      const plotLine = (arr, color, fillRgba) => {
        if (!arr || arr.length < 1) return;
        let lastX = padL;
        let lastY = padT + h;
        ctx.beginPath();
        for (let i = 0; i < arr.length; i++) {
          const x = padL + (i / Math.max(1, eng.Tmax - 1)) * w;
          const v = Math.max(1e-6, arr[i]);
          const lg = Math.max(minLog, Math.min(maxLog, Math.log10(v)));
          const y = padT + (1 - (lg - minLog) / (maxLog - minLog)) * h;
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
          lastX = x;
          lastY = y;
        }
        ctx.strokeStyle = color;
        ctx.lineWidth = 2.0;
        ctx.stroke();

        if (fillRgba && arr.length >= 2) {
          ctx.lineTo(lastX, padT + h);
          ctx.lineTo(padL, padT + h);
          ctx.closePath();
          ctx.fillStyle = fillRgba;
          ctx.fill();
        }

        // Son nokta vurgusu
        ctx.beginPath();
        ctx.arc(lastX, lastY, 2.5, 0, Math.PI * 2);
        ctx.fillStyle = color;
        ctx.fill();
      };

      plotLine(eng.bestHistory, "#F97316", "rgba(249, 115, 22, 0.14)");
      if (eng.mode === "game") {
        plotLine(eng.playerHistory, "#34D399", null);
      }

      // Üst başlık — sağdaki etiketlerle kesinlikle çakışmaz
      ctx.font = "bold 9.5px system-ui, sans-serif";
      ctx.textBaseline = "middle";
      ctx.textAlign = "left";
      ctx.fillStyle = "#CBD5E1";
      ctx.fillText(eng.mode === "game" ? "Yakınsama (Log)" : "Yakınsama Eğrisi (Log)", padL, 10);

      if (eng.mode === "game") {
        ctx.font = "bold 9px system-ui, sans-serif";
        ctx.textAlign = "right";
        const senLabel = "● SEN";
        const mfoLabel = "● MFO";
        const senW = ctx.measureText(senLabel).width;
        ctx.fillStyle = "#34D399";
        ctx.fillText(senLabel, cw - padR, 10);
        ctx.fillStyle = "#F97316";
        ctx.fillText(mfoLabel, cw - padR - senW - 8, 10);
      }

      // Alt eksen etiketi
      ctx.fillStyle = "#64748B";
      ctx.font = "9px system-ui, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "alphabetic";
      ctx.fillText(`İterasyon (l / ${eng.Tmax})`, padL + w * 0.5, ch - 4);
    }
  }

  MFO.OverviewRenderer = OverviewRenderer;
  MFO.ConvergenceRenderer = ConvergenceRenderer;
})();
