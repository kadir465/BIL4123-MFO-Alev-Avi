/* ============================================================================
 * BIL4123 — "MFO: Alev Avı"
 * Sade, Büyük ve Yukarı Doğru Akan Canlı Matematik Günlüğü (Live Math Stream)
 * ============================================================================ */
(function () {
  "use strict";

  const MFO = (window.MFO = window.MFO || {});
  const MAX_ENTRIES = 60;

  function fmtNum(v, dec) {
    if (typeof v !== "number" || !isFinite(v)) return "0.00";
    const d = dec === undefined ? 2 : dec;
    if (Math.abs(v) > 0 && Math.abs(v) < 0.001) {
      return v.toExponential(1).replace("-", "−");
    }
    const s = v.toFixed(d);
    return s.startsWith("-") ? "−" + s.slice(1) : s;
  }

  function fmtFit(v) {
    if (typeof v !== "number" || !isFinite(v)) return "0.000";
    if (v === 0) return "0.000";
    if (v < 0.001) return v.toExponential(2);
    if (v >= 100) return v.toFixed(1);
    return v.toFixed(2);
  }

  class MathPanelRenderer {
    constructor(container, engine, onMothChange) {
      this.container = container;
      this.engine = engine;
      this.onMothChange = onMothChange || function () {};
      this.autoScroll = true;
      this.lastKey = "";
      this.lastMothIdx = engine.selectedMothIdx;
      this.lastMode = engine.mode;
      this.lastBio = engine.bioMode;

      this._buildDOM();
    }

    _buildDOM() {
      this.container.innerHTML = `
        <div class="mp-head">
          <div class="mp-head-top">
            <span class="mp-title">Canlı Matematik Akışı</span>
            <div id="mpPicker" class="mp-moth-picker">
              <button id="mpPrev" class="btn" type="button" title="Önceki Güve">◀</button>
              <span id="mpMothLbl" class="mp-moth-label">Güve #1</span>
              <button id="mpNext" class="btn" type="button" title="Sonraki Güve">▶</button>
              <button id="mpBest" class="btn" type="button" title="En iyi güveyi seç">★</button>
            </div>
          </div>
          <div class="mp-head-sub">
            <span id="mpFormulaChip" class="mp-formula-chip">S = D · e^(b·t) · cos(2πt) + F</span>
            <button id="mpClear" class="btn btn-clear" type="button" title="Akışı temizle">Temizle</button>
          </div>
        </div>

        <div id="mpGameBar" class="mp-game-bar hidden">
          <div class="mp-game-scores">
            <div class="mp-gbox g-player">
              <div class="glbl">SEN (ANLIK)</div>
              <div id="mpGNow" class="gval">0.00</div>
            </div>
            <div class="mp-gbox g-player">
              <div class="glbl">EN İYİ SKORUN</div>
              <div id="mpGBest" class="gval">0.00</div>
            </div>
            <div class="mp-gbox g-mfo">
              <div class="glbl">MFO (OF₁)</div>
              <div id="mpGMfo" class="gval">0.00</div>
            </div>
          </div>
          <div class="mp-cooldown">
            <div id="mpCoolFill" class="mp-cooldown-fill ready" style="width: 100%;"></div>
            <div id="mpCoolText" class="mp-cooldown-text">SPACE: Spiral Sıçrama HAZIR</div>
          </div>
        </div>

        <div id="mpStream" class="math-stream" role="log" aria-live="polite"></div>
        <button id="mpScrollBtn" class="mp-scroll-btn hidden" type="button">↓ En Güncel Adıma Git</button>
      `;

      this.elPicker = this.container.querySelector("#mpPicker");
      this.elMothLbl = this.container.querySelector("#mpMothLbl");
      this.elFormulaChip = this.container.querySelector("#mpFormulaChip");
      this.elGameBar = this.container.querySelector("#mpGameBar");
      this.elGNow = this.container.querySelector("#mpGNow");
      this.elGBest = this.container.querySelector("#mpGBest");
      this.elGMfo = this.container.querySelector("#mpGMfo");
      this.elCoolFill = this.container.querySelector("#mpCoolFill");
      this.elCoolText = this.container.querySelector("#mpCoolText");
      this.elStream = this.container.querySelector("#mpStream");
      this.elScrollBtn = this.container.querySelector("#mpScrollBtn");

      const bindBtn = (sel, fn) => {
        const el = this.container.querySelector(sel);
        if (!el) return;
        el.addEventListener("click", (ev) => {
          ev.currentTarget.blur();
          fn();
        });
      };

      bindBtn("#mpPrev", () => {
        this.engine.selectedMothIdx = (this.engine.selectedMothIdx - 1 + this.engine.N) % this.engine.N;
        this.resetStream(true);
        this.onMothChange();
      });
      bindBtn("#mpNext", () => {
        this.engine.selectedMothIdx = (this.engine.selectedMothIdx + 1) % this.engine.N;
        this.resetStream(true);
        this.onMothChange();
      });
      bindBtn("#mpBest", () => {
        this.engine.focusBestMoth();
        this.resetStream(true);
        this.onMothChange();
      });
      bindBtn("#mpClear", () => {
        this.resetStream(true);
      });
      bindBtn("#mpScrollBtn", () => {
        this.autoScroll = true;
        this.elStream.scrollTop = this.elStream.scrollHeight;
        this.elScrollBtn.classList.add("hidden");
      });

      this.elStream.addEventListener("scroll", () => {
        const gap = this.elStream.scrollHeight - this.elStream.scrollTop - this.elStream.clientHeight;
        if (gap > 48) {
          this.autoScroll = false;
          this.elScrollBtn.classList.remove("hidden");
        } else {
          this.autoScroll = true;
          this.elScrollBtn.classList.add("hidden");
        }
      });
    }

    resetStream(pushCurrent) {
      this.elStream.innerHTML = "";
      this.lastKey = "";
      this.lastMode = this.engine.mode;
      this.lastBio = this.engine.bioMode;
      this.lastMothIdx = this.engine.selectedMothIdx;
      this.autoScroll = true;
      this.elScrollBtn.classList.add("hidden");
      if (pushCurrent) {
        this.recordCurrentStep();
      }
    }

    _phaseClass(phaseText) {
      const p = String(phaseText || "").toLowerCase();
      if (p.includes("ay")) return "ay";
      if (p.includes("oyun")) return "oyun";
      if (p.includes("keş")) return "kesif";
      if (p.includes("den")) return "denge";
      return "somuru";
    }

    _appendEntry(html, phaseCls) {
      const prev = this.elStream.querySelector(".math-entry.latest");
      if (prev) prev.classList.remove("latest");

      const card = document.createElement("div");
      card.className = `math-entry phase-${phaseCls} latest`;
      card.innerHTML = html;
      this.elStream.appendChild(card);

      while (this.elStream.children.length > MAX_ENTRIES) {
        this.elStream.removeChild(this.elStream.firstChild);
      }

      if (this.autoScroll) {
        this.elStream.scrollTop = this.elStream.scrollHeight;
      }
    }

    recordCurrentStep() {
      const eng = this.engine;
      const isGame = eng.mode === "game";
      const isMoon = eng.bioMode === "moon" && !isGame;
      const m = eng.moths[eng.selectedMothIdx] || eng.moths[0];
      if (!m) return;

      const sum = eng.lastStepSummary || {
        iter: eng.iter,
        Tmax: eng.Tmax,
        N: eng.N,
        flameNoRaw: eng.N - eng.iter * ((eng.N - 1) / eng.Tmax),
        flameNo: eng.flameNo,
        r: eng.r,
        newBestFit: eng.flames[0] ? eng.flames[0].fitness : 0,
        phaseType: eng.iter / eng.Tmax <= 0.35 ? "Keşif" : eng.iter / eng.Tmax <= 0.7 ? "Denge" : "Sömürü",
      };

      if (isMoon) {
        const html = `
          <div class="me-top">
            <span class="me-iter">Ay Modu · Düz Uçuş</span>
            <span class="me-phase ay">Enine Yönelim</span>
          </div>
          <div class="me-line"><span class="lbl">Açı</span><span class="eq">α = <strong class="val-gold">${eng.moonAlphaDeg}°</strong> (sabit)</span></div>
          <div class="me-line"><span class="lbl">Işınlar</span><span class="eq">Paralel → doğrusal rota</span></div>
          <div class="me-spiral-box">
            <div>M' = M + v · (cos θ, sin θ)</div>
            <div>Güve #${m.id + 1}: (${fmtNum(m.dispX)}, ${fmtNum(m.dispY)})</div>
          </div>
        `;
        this._appendEntry(html, "ay");
        this.lastKey = `moon_${eng.selectedMothIdx}`;
        return;
      }

      if (isGame) {
        const p = eng.player;
        const mfoBest = eng.flames[0] ? eng.flames[0].fitness : 0;
        const lead = p.bestFitness <= mfoBest ? "Sen Öndesin!" : "MFO Önde";
        const leadCls = p.bestFitness <= mfoBest ? "better" : "explore";
        const html = `
          <div class="me-top">
            <span class="me-iter">İterasyon ${eng.iter} / ${eng.Tmax}</span>
            <span class="me-phase oyun">Yarış</span>
          </div>
          <div class="me-line"><span class="lbl">SEN</span><span class="eq">f = <strong class="val-mint">${fmtFit(p.bestFitness)}</strong>  (${fmtNum(p.x)}, ${fmtNum(p.y)})</span></div>
          <div class="me-line"><span class="lbl">MFO (F₁)</span><span class="eq">OF₁ = <strong class="val-flame">${fmtFit(mfoBest)}</strong>  ·  Alev: <strong class="val-gold">${eng.flameNo}</strong></span></div>
          <div class="me-result">
            <span>r = ${fmtNum(eng.r)}</span>
            <span class="me-tag ${leadCls}">${lead}</span>
          </div>
        `;
        this._appendEntry(html, "somuru");
        this.lastKey = `game_${eng.iter}`;
        return;
      }

      // İzleme Modu — Sade, Büyük, Alt Alta Gerçek Sayısal Hesap
      const tr = m.mathTrace || {
        oldX: m.prevX,
        oldY: m.prevY,
        oldFit: eng.evalFn(m.prevX, m.prevY),
        flameIdx: m.targetFlameIdx,
        flameX: (eng.flames[m.targetFlameIdx] || eng.flames[0]).x,
        flameY: (eng.flames[m.targetFlameIdx] || eng.flames[0]).y,
        usedLastFlame: m.id >= eng.flameNo,
        Dx: m.lastDx || 0,
        Dy: m.lastDy || 0,
        tx: m.lastTx || 0,
        ty: m.lastTy || 0,
        newX: m.x,
        newY: m.y,
        newFit: m.fitness,
      };

      const phaseCls = this._phaseClass(sum.phaseType);
      const fk = tr.flameIdx + 1;
      const branchTxt = tr.usedLastFlame
        ? `i=${m.id + 1} > ${sum.flameNo} ⇒ son alev F${fk}`
        : `M${m.id + 1} → F${fk} (${fmtNum(tr.flameX)}, ${fmtNum(tr.flameY)})`;

      const diff = tr.newFit - tr.oldFit;
      let tagText = "= Aynı";
      let tagCls = "same";
      if (diff < -1e-6) {
        tagText = "↓ İyileşti";
        tagCls = "better";
      } else if (diff > 1e-6) {
        tagText = "↗ Keşif";
        tagCls = "explore";
      }

      const html = `
        <div class="me-top">
          <span class="me-iter">İterasyon ${sum.iter} / ${sum.Tmax}</span>
          <span class="me-phase ${phaseCls}">${sum.phaseType}</span>
        </div>
        <div class="me-line">
          <span class="lbl">Aktif Alev</span>
          <span class="eq">round(${sum.N} − ${sum.iter}·${sum.N - 1}/${sum.Tmax}) = <strong class="val-gold">${sum.flameNo}</strong></span>
        </div>
        <div class="me-line">
          <span class="lbl">Yakınsama</span>
          <span class="eq">r = <strong class="val-sky">${fmtNum(sum.r)}</strong> &nbsp; (t ∈ [${fmtNum(sum.r)}, 1.00])</span>
        </div>
        <div class="me-line">
          <span class="lbl">Atama</span>
          <span class="eq"><strong class="val-flame">${branchTxt}</strong></span>
        </div>
        <div class="me-spiral-box">
          <div>X: &nbsp;D=${fmtNum(tr.Dx)}, &nbsp;t=${fmtNum(tr.tx)} &nbsp;⇒&nbsp; x' = <strong class="val-sky">${fmtNum(tr.newX)}</strong></div>
          <div>Y: &nbsp;D=${fmtNum(tr.Dy)}, &nbsp;t=${fmtNum(tr.ty)} &nbsp;⇒&nbsp; y' = <strong class="val-sky">${fmtNum(tr.newY)}</strong></div>
        </div>
        <div class="me-result">
          <span>f(M${m.id + 1}): ${fmtFit(tr.oldFit)} → ${fmtFit(tr.newFit)}</span>
          <span class="me-tag ${tagCls}">${tagText}</span>
        </div>
        <div class="me-line" style="font-size:12px; color:#94a3b8;">
          <span class="lbl">En İyi F₁</span>
          <span class="eq">OF₁ = <strong class="val-mint">${fmtFit(sum.newBestFit)}</strong></span>
        </div>
      `;
      this._appendEntry(html, phaseCls);
      this.lastKey = `watch_${sum.iter}_${m.id}`;
    }

    render(forceSync) {
      const eng = this.engine;
      const isGame = eng.mode === "game";
      const isMoon = eng.bioMode === "moon" && !isGame;

      this.elPicker.classList.toggle("hidden", isGame);
      this.elGameBar.classList.toggle("hidden", !isGame);
      this.elMothLbl.textContent = `Güve #${eng.selectedMothIdx + 1}`;
      this.elFormulaChip.textContent = isMoon
        ? "M' = M + v · (cos θ, sin θ)"
        : "S = D · e^(b·t) · cos(2πt) + F";

      if (isGame) {
        const p = eng.player;
        const mfoBest = eng.flames[0] ? eng.flames[0].fitness : 0;
        this.elGNow.textContent = fmtFit(p.fitness);
        this.elGBest.textContent = fmtFit(p.bestFitness);
        this.elGMfo.textContent = fmtFit(mfoBest);
        const ready = p.spiralCooldown <= 0;
        const pct = (1 - Math.min(1, p.spiralCooldown / 2.0)) * 100;
        this.elCoolFill.style.width = `${pct.toFixed(1)}%`;
        this.elCoolFill.classList.toggle("ready", ready);
        this.elCoolText.classList.toggle("charging", !ready);
        this.elCoolText.textContent = ready
          ? "SPACE: Spiral Sıçrama HAZIR"
          : `Spiral yükleniyor (${p.spiralCooldown.toFixed(1)}s)`;
      }

      // Mod / biyoloji / seçili güve değiştiyse akışı yenile
      if (
        this.lastMode !== eng.mode ||
        this.lastBio !== eng.bioMode ||
        this.lastMothIdx !== eng.selectedMothIdx
      ) {
        this.lastMode = eng.mode;
        this.lastBio = eng.bioMode;
        this.lastMothIdx = eng.selectedMothIdx;
        this.resetStream(true);
        return;
      }

      const key = isMoon
        ? `moon_${eng.selectedMothIdx}`
        : isGame
        ? `game_${eng.iter}`
        : `watch_${eng.iter}_${eng.selectedMothIdx}`;

      if (key !== this.lastKey || (forceSync && this.elStream.children.length === 0)) {
        this.recordCurrentStep();
      }
    }
  }

  MFO.MathPanelRenderer = MathPanelRenderer;
})();
