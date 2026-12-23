/* ============================================================================
 * BIL4123 — "MFO: Alev Avı"
 * Gerçek Mirjalili (2015) Moth-Flame Optimization Motoru + Oyun Mantığı
 * %100 Offline Uyumlu (ES module yok; window.MFO namespace'i)
 * ============================================================================ */
(function () {
  "use strict";

  const MFO = (window.MFO = window.MFO || {});

  // ── 4 Standart Benchmark Fonksiyonu ─────────────────────────────────────────
  const BENCHMARKS = {
    rastrigin: {
      key: "rastrigin",
      name: "Rastrigin",
      desc: "Çok yerel tuzaklı klasik test",
      lb: -5.12,
      ub: 5.12,
      maxViz: 82,
      winThreshold: 0.08,
      globals: [{ x: 0, y: 0 }],
      fn: function (x, y) {
        return (
          20 +
          (x * x - 10 * Math.cos(2 * Math.PI * x)) +
          (y * y - 10 * Math.cos(2 * Math.PI * y))
        );
      },
    },
    ackley: {
      key: "ackley",
      name: "Ackley",
      desc: "Düz plato + derin merkez çukur",
      lb: -5.0,
      ub: 5.0,
      maxViz: 14,
      winThreshold: 0.12,
      globals: [{ x: 0, y: 0 }],
      fn: function (x, y) {
        const a = 20;
        const b = 0.2;
        const c = 2 * Math.PI;
        const s1 = Math.sqrt(0.5 * (x * x + y * y));
        const s2 = 0.5 * (Math.cos(c * x) + Math.cos(c * y));
        return -a * Math.exp(-b * s1) - Math.exp(s2) + a + Math.E;
      },
    },
    sphere: {
      key: "sphere",
      name: "Sphere",
      desc: "Dışbükey tek vadili (unimodal)",
      lb: -5.12,
      ub: 5.12,
      maxViz: 52,
      winThreshold: 0.06,
      globals: [{ x: 0, y: 0 }],
      fn: function (x, y) {
        return x * x + y * y;
      },
    },
    himmelblau: {
      key: "himmelblau",
      name: "Himmelblau",
      desc: "4 eşit küresel minimumlu çoklu hedef",
      lb: -5.0,
      ub: 5.0,
      maxViz: 220,
      winThreshold: 0.15,
      globals: [
        { x: 3.0, y: 2.0 },
        { x: -2.805118, y: 3.131312 },
        { x: -3.77931, y: -3.283186 },
        { x: 3.584428, y: -1.848126 },
      ],
      fn: function (x, y) {
        const t1 = x * x + y - 11;
        const t2 = x + y * y - 7;
        return t1 * t1 + t2 * t2;
      },
    },
  };

  function clamp(v, lo, hi) {
    return v < lo ? lo : v > hi ? hi : v;
  }

  function lerpAngle(a, b, t) {
    let diff = ((b - a + Math.PI * 3) % (Math.PI * 2)) - Math.PI;
    return a + diff * t;
  }

  function wrapAngle(a) {
    return ((a + Math.PI) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2) - Math.PI;
  }

  function getPhaseType(iter, Tmax) {
    const ratio = Tmax > 0 ? iter / Tmax : 1;
    if (ratio <= 0.35) return "Keşif";
    if (ratio <= 0.70) return "Denge";
    return "Sömürü";
  }

  function pushTrail(trail, x, y, maxLen) {
    const last = trail[trail.length - 1];
    if (!last || Math.hypot(x - last.x, y - last.y) > 0.03) {
      trail.push({ x, y });
      if (trail.length > maxLen) trail.shift();
    }
  }

  // ── MFO Motor Sınıfı ────────────────────────────────────────────────────────
  class MFOEngine {
    constructor() {
      this.fnKey = "rastrigin";
      this.N = 30;
      this.Tmax = 150;
      this.b = 1.0;
      this.speed = 1.0;

      this.mode = "watch"; // "watch" | "game"
      this.bioMode = "flame"; // "flame" | "moon"
      this.running = false;
      this.phase = 0; // Iterasyonlar arası yumuşak animasyon fazı [0, 1]
      this.iterDuration = 0.65; // 1.0x hızda 1 iterasyon süresi (sn)
      this.time = 0;

      this.iter = 0;
      this.flameNo = this.N;
      this.r = -1.0;
      this.selectedMothIdx = 0;
      this.moonHeadingAngle = 0.68; // ~39° Ay yönü (dünya radyanı)
      this.moonAlphaDeg = 35; // Sabit enine yönelim açısı

      this.moths = [];
      this.flames = [];
      this.bestHistory = [];
      this.playerHistory = [];
      this.gameElapsed = 0;
      this.lastStepSummary = null;

      this.player = {
        x: 0,
        y: 0,
        heading: 0,
        speed: 0,
        turnRate: 0,
        fitness: 99,
        bestFitness: 99,
        bestX: 0,
        bestY: 0,
        trail: [],
        spiralCooldown: 0,
        spiralFlash: 0,
        spiralArc: null, // { sx, sy, fx, fy, tx, ty, t }
        finished: false,
        winner: null, // null | "player" | "mfo" | "draw"
        finishReason: "",
      };

      this.reset();
    }

    get bench() {
      return BENCHMARKS[this.fnKey];
    }

    evalFn(x, y) {
      return this.bench.fn(x, y);
    }

    setFunction(key) {
      if (!BENCHMARKS[key]) return;
      this.fnKey = key;
      this.reset();
    }

    setMode(mode) {
      if (mode !== "watch" && mode !== "game") return;
      this.mode = mode;
      if (mode === "game") {
        this.bioMode = "flame";
      }
      this.reset();
    }

    setBioMode(bio) {
      this.bioMode = bio === "moon" ? "moon" : "flame";
      if (this.bioMode === "moon" && this.mode === "watch") {
        // Seçili güvenin yönünü Ay'a göre sabit α açısına ayarla
        const m = this.moths[this.selectedMothIdx];
        if (m) {
          m.heading = wrapAngle(this.moonHeadingAngle - (this.moonAlphaDeg * Math.PI) / 180);
          m.trail = [{ x: m.dispX, y: m.dispY }];
        }
      }
    }

    reset() {
      const { lb, ub } = this.bench;
      this.running = false;
      this.iter = 1;
      this.phase = 0;
      this.flameNo = this.N;
      this.r = -1.0;
      this.bestHistory = [];
      this.playerHistory = [];
      this.gameElapsed = 0;

      // Popülasyonu [lb, ub] aralığında başlat (I)
      this.moths = [];
      for (let i = 0; i < this.N; i++) {
        const x = lb + Math.random() * (ub - lb);
        const y = lb + Math.random() * (ub - lb);
        const fit = this.evalFn(x, y);
        const ang = Math.atan2(-y, -x);
        this.moths.push({
          id: i,
          x,
          y,
          prevX: x,
          prevY: y,
          dispX: x,
          dispY: y,
          heading: ang,
          turnRate: 0,
          fitness: fit,
          targetFlameIdx: i,
          lastDx: 0,
          lastDy: 0,
          lastD: 0,
          lastTx: 0,
          lastTy: 0,
          lastT: 0,
          lastS: fit,
          mathTrace: null,
          wingPhase: Math.random() * Math.PI * 2,
          trail: [{ x, y }],
        });
      }

      // İlk alevler: F = sort(M), OF = sort(OM)
      this.flames = this.moths
        .map((m) => ({ x: m.x, y: m.y, fitness: m.fitness }))
        .sort((a, b) => a.fitness - b.fitness);

      const initBest = this.flames[0].fitness;
      const flameNoRaw = this.N - this.iter * ((this.N - 1) / this.Tmax);
      this.lastStepSummary = {
        iter: this.iter,
        Tmax: this.Tmax,
        N: this.N,
        flameNoRaw,
        flameNo: this.flameNo,
        r: this.r,
        prevBestFit: initBest,
        newBestFit: initBest,
        elitismImproved: false,
        phaseType: getPhaseType(this.iter, this.Tmax),
      };

      this.selectedMothIdx = clamp(this.selectedMothIdx, 0, this.N - 1);
      this.bestHistory.push(initBest);

      // Oyuncuyu rastgele bir başlangıç bölgesine koy (global min'e çok yakın olmasın)
      let px = 0;
      let py = 0;
      for (let tries = 0; tries < 25; tries++) {
        px = lb + (0.12 + 0.76 * Math.random()) * (ub - lb);
        py = lb + (0.12 + 0.76 * Math.random()) * (ub - lb);
        const nearGlobal = this.bench.globals.some((g) => Math.hypot(px - g.x, py - g.y) < 1.8);
        if (!nearGlobal) break;
      }
      const pfit = this.evalFn(px, py);
      this.player = {
        x: px,
        y: py,
        heading: Math.atan2(-py, -px),
        speed: 0,
        turnRate: 0,
        fitness: pfit,
        bestFitness: pfit,
        bestX: px,
        bestY: py,
        trail: [{ x: px, y: py }],
        spiralCooldown: 0,
        spiralFlash: 0,
        spiralArc: null,
        finished: false,
        winner: null,
        finishReason: "",
      };
      this.playerHistory.push(pfit);

      // İlk spiral hedeflerini hazırla ki 1. iterasyondan itibaren akıcı hareket etsin
      this._prepareNextSpiralTargets();
    }

    _prepareNextSpiralTargets() {
      const { lb, ub } = this.bench;
      const flameNoRaw = this.N - this.iter * ((this.N - 1) / this.Tmax);
      this.flameNo = Math.max(1, Math.round(flameNoRaw));
      this.r = -1.0 + this.iter * (-1.0 / this.Tmax);

      for (let i = 0; i < this.N; i++) {
        const m = this.moths[i];
        const oldX = m.x;
        const oldY = m.y;
        const oldFit = this.evalFn(oldX, oldY);
        m.prevX = oldX;
        m.prevY = oldY;

        // Indeks kontrolü: i < flame_no ise kendi alevi, değilse son aktif alev
        const usedLastFlame = i >= this.flameNo;
        const k = usedLastFlame ? this.flameNo - 1 : i;
        const F = this.flames[k];
        m.targetFlameIdx = k;

        const Dx = Math.abs(F.x - oldX);
        const Dy = Math.abs(F.y - oldY);
        const tx = (this.r - 1.0) * Math.random() + 1.0;
        const ty = (this.r - 1.0) * Math.random() + 1.0;
        const expBTx = Math.exp(this.b * tx);
        const expBTy = Math.exp(this.b * ty);
        const cosTx = Math.cos(2 * Math.PI * tx);
        const cosTy = Math.cos(2 * Math.PI * ty);

        const nx = clamp(Dx * expBTx * cosTx + F.x, lb, ub);
        const ny = clamp(Dy * expBTy * cosTy + F.y, lb, ub);
        const newFit = this.evalFn(nx, ny);

        m.x = nx;
        m.y = ny;
        m.lastDx = Dx;
        m.lastDy = Dy;
        m.lastD = Math.hypot(F.x - oldX, F.y - oldY);
        m.lastTx = tx;
        m.lastTy = ty;
        m.lastT = 0.5 * (tx + ty);
        m.lastS = Math.hypot(nx - F.x, ny - F.y);
        m.mathTrace = {
          oldX,
          oldY,
          oldFit,
          flameIdx: k,
          flameX: F.x,
          flameY: F.y,
          usedLastFlame,
          Dx,
          Dy,
          tx,
          ty,
          expBTx,
          expBTy,
          cosTx,
          cosTy,
          newX: nx,
          newY: ny,
          newFit,
        };
      }

      const fallbackBest = this.flames[0] ? this.flames[0].fitness : Infinity;
      const prevSummary = this.lastStepSummary;
      this.lastStepSummary = {
        iter: this.iter,
        Tmax: this.Tmax,
        N: this.N,
        flameNoRaw,
        flameNo: this.flameNo,
        r: this.r,
        prevBestFit: prevSummary ? prevSummary.prevBestFit : fallbackBest,
        newBestFit: prevSummary ? prevSummary.newBestFit : fallbackBest,
        elitismImproved: prevSummary ? prevSummary.elitismImproved : false,
        phaseType: getPhaseType(this.iter, this.Tmax),
      };
    }

    _commitIteration() {
      const { lb, ub } = this.bench;
      const prevBestFit = this.flames[0] ? this.flames[0].fitness : Infinity;

      // Güvenin son konumunu garantile, ara spiral eğrisi izi bırak ve uygunluğunu hesapla
      for (let i = 0; i < this.N; i++) {
        const m = this.moths[i];
        const F = this.flames[m.targetFlameIdx] || this.flames[0];
        const r0 = Math.hypot(m.prevX - F.x, m.prevY - F.y);
        const r1 = Math.hypot(m.x - F.x, m.y - F.y);
        const a0 = Math.atan2(m.prevY - F.y, m.prevX - F.x);
        const a1 = Math.atan2(m.y - F.y, m.x - F.x);
        const maxTrail = i === this.selectedMothIdx ? 34 : 10;
        for (let k = 1; k <= 5; k++) {
          const s = k / 5;
          const ease = s < 0.5 ? 2 * s * s : 1 - Math.pow(-2 * s + 2, 2) / 2;
          const swirl = (1 - ease) * Math.sin(ease * Math.PI) * 1.15;
          const rr = r0 + (r1 - r0) * ease;
          const aa = lerpAngle(a0, a1, ease) + swirl;
          const tx = clamp(F.x + rr * Math.cos(aa), lb, ub);
          const ty = clamp(F.y + rr * Math.sin(aa), lb, ub);
          pushTrail(m.trail, tx, ty, maxTrail);
        }
        m.x = clamp(m.x, lb, ub);
        m.y = clamp(m.y, lb, ub);
        m.dispX = m.x;
        m.dispY = m.y;
        m.fitness = this.evalFn(m.x, m.y);
        if (m.mathTrace) {
          m.mathTrace.newX = m.x;
          m.mathTrace.newY = m.y;
          m.mathTrace.newFit = m.fitness;
        }
        pushTrail(m.trail, m.dispX, m.dispY, maxTrail);
      }

      // Elitizm: 2N çözümü birleştir, sırala, en iyi N çözümü yeni alev yap
      const combined = this.flames.concat(
        this.moths.map((m) => ({ x: m.x, y: m.y, fitness: m.fitness }))
      );
      combined.sort((a, b) => a.fitness - b.fitness);
      this.flames = combined.slice(0, this.N);

      const newBestFit = this.flames[0].fitness;
      const elitismImproved = newBestFit < prevBestFit - 1e-12;

      this.iter += 1;
      this.bestHistory.push(newBestFit);
      if (this.mode === "game") {
        this.playerHistory.push(this.player.bestFitness);
      }

      // Oyun modu kazanma/bitiş kontrolü
      if (this.mode === "game" && !this.player.finished) {
        const thr = this.bench.winThreshold;
        const pWin = this.player.bestFitness <= thr;
        const mWin = this.flames[0].fitness <= thr;
        if (pWin && !mWin) {
          this.player.finished = true;
          this.player.winner = "player";
          this.player.finishReason = `Altın Alev'e (${this.player.bestFitness.toFixed(4)}) MFO'dan önce ulaştın!`;
          this.running = false;
        } else if (mWin && !pWin) {
          this.player.finished = true;
          this.player.winner = "mfo";
          this.player.finishReason = `MFO sürüsü Altın Alev'e ${this.iter}. iterasyonda ulaştı!`;
          this.running = false;
        } else if (pWin && mWin) {
          this.player.finished = true;
          this.player.winner = "draw";
          this.player.finishReason = "İnanılmaz! Aynı iterasyonda Altın Alev'e ulaştınız!";
          this.running = false;
        }
      }

      if (this.iter >= this.Tmax) {
        this.iter = this.Tmax;
        this.flameNo = 1;
        this.r = -2.0;
        this.running = false;
        const finalFlameNoRaw = this.N - this.iter * ((this.N - 1) / this.Tmax);
        this.lastStepSummary = {
          iter: this.iter,
          Tmax: this.Tmax,
          N: this.N,
          flameNoRaw: finalFlameNoRaw,
          flameNo: this.flameNo,
          r: this.r,
          prevBestFit,
          newBestFit,
          elitismImproved,
          phaseType: getPhaseType(this.iter, this.Tmax),
        };
        if (this.mode === "game" && !this.player.finished) {
          this.player.finished = true;
          if (this.player.bestFitness < this.flames[0].fitness) {
            this.player.winner = "player";
            this.player.finishReason = "Süre doldu ama senin skorun MFO'dan daha iyi!";
          } else if (this.flames[0].fitness < this.player.bestFitness) {
            this.player.winner = "mfo";
            this.player.finishReason = "Maksimum iterasyon tamamlandı — MFO sürüsü önde bitirdi.";
          } else {
            this.player.winner = "draw";
            this.player.finishReason = "Tam beraberlik!";
          }
        }
        return;
      }

      const flameNoRaw = this.N - this.iter * ((this.N - 1) / this.Tmax);
      this.lastStepSummary = {
        iter: this.iter,
        Tmax: this.Tmax,
        N: this.N,
        flameNoRaw,
        flameNo: this.flameNo,
        r: this.r,
        prevBestFit,
        newBestFit,
        elitismImproved,
        phaseType: getPhaseType(this.iter, this.Tmax),
      };

      this._prepareNextSpiralTargets();
    }

    stepIteration() {
      this.running = false;
      if (this.iter >= this.Tmax) return;
      this.phase = 0;
      this._commitIteration();
      this.running = false;
    }

    focusBestMoth() {
      let bestIdx = 0;
      let bestVal = Infinity;
      for (let i = 0; i < this.moths.length; i++) {
        if (this.moths[i].fitness < bestVal) {
          bestVal = this.moths[i].fitness;
          bestIdx = i;
        }
      }
      this.selectedMothIdx = bestIdx;
    }

    selectMothAt(wx, wy, maxRadius) {
      let bestIdx = -1;
      let bestDist = maxRadius || 0.55;
      for (let i = 0; i < this.moths.length; i++) {
        const m = this.moths[i];
        const d = Math.hypot(m.dispX - wx, m.dispY - wy);
        if (d < bestDist) {
          bestDist = d;
          bestIdx = i;
        }
      }
      if (bestIdx >= 0) {
        this.selectedMothIdx = bestIdx;
        return bestIdx;
      }
      return -1;
    }

    triggerPlayerSpiral() {
      if (this.mode !== "game" || this.player.finished) return false;
      if (this.player.spiralCooldown > 0) return false;
      const p = this.player;
      const { lb, ub } = this.bench;

      // Oyuncuya en yakın aktif alevi seç (gerçek MFO spiral sıçraması!)
      let nearest = this.flames[0];
      let minD = Infinity;
      for (let i = 0; i < Math.min(this.flameNo, this.flames.length); i++) {
        const F = this.flames[i];
        const d = Math.hypot(F.x - p.x, F.y - p.y);
        if (d < minD) {
          minD = d;
          nearest = F;
        }
      }
      const Dx = Math.abs(nearest.x - p.x);
      const Dy = Math.abs(nearest.y - p.y);
      const t = -0.35 - Math.random() * 0.6; // Aleve yaklaştıran spiral adımı
      const nx = clamp(Dx * Math.exp(this.b * t) * Math.cos(2 * Math.PI * t) + nearest.x, lb, ub);
      const ny = clamp(Dy * Math.exp(this.b * t) * Math.cos(2 * Math.PI * t) + nearest.y, lb, ub);

      p.spiralArc = { sx: p.x, sy: p.y, fx: nearest.x, fy: nearest.y, tx: nx, ty: ny, prog: 0 };
      p.spiralCooldown = 2.0;
      p.spiralFlash = 0.6;
      return true;
    }

    _updatePlayer(dt, keys, cameraYaw) {
      const p = this.player;
      const { lb, ub } = this.bench;
      if (p.spiralCooldown > 0) p.spiralCooldown = Math.max(0, p.spiralCooldown - dt);
      if (p.spiralFlash > 0) p.spiralFlash = Math.max(0, p.spiralFlash - dt);

      if (p.finished) {
        p.turnRate *= 0.88;
        return;
      }

      // Aktif spiral sıçrama animasyonu
      if (p.spiralArc) {
        const arc = p.spiralArc;
        arc.prog = Math.min(1, arc.prog + dt * 3.8);
        const s = arc.prog;
        const r0 = Math.hypot(arc.sx - arc.fx, arc.sy - arc.fy);
        const r1 = Math.hypot(arc.tx - arc.fx, arc.ty - arc.fy);
        const a0 = Math.atan2(arc.sy - arc.fy, arc.sx - arc.fx);
        const a1 = Math.atan2(arc.ty - arc.fy, arc.tx - arc.fx);
        const swirl = (1 - s) * Math.PI * 1.15;
        const rr = r0 + (r1 - r0) * s;
        const aa = lerpAngle(a0, a1, s) + swirl * s;
        const nx = clamp(arc.fx + rr * Math.cos(aa), lb, ub);
        const ny = clamp(arc.fy + rr * Math.sin(aa), lb, ub);
        const dx = nx - p.x;
        const dy = ny - p.y;
        if (Math.hypot(dx, dy) > 1e-4) {
          p.heading = lerpAngle(p.heading, Math.atan2(dy, dx), 0.45);
          p.turnRate = 0.85;
        }
        p.x = nx;
        p.y = ny;
        if (arc.prog >= 1) p.spiralArc = null;
      } else {
        // Doğrudan kuşbakışı (ekran/kamera hizalı) WASD / Ok tuşları uçuşu
        let sx = 0; // ekran sağ (+) / sol (-)
        let sy = 0; // ekran yukarı (+) / aşağı (-)
        if (keys.left) sx -= 1;
        if (keys.right) sx += 1;
        if (keys.up) sy += 1;
        if (keys.down) sy -= 1;

        const mag = Math.hypot(sx, sy);
        const boost = keys.shift ? 1.85 : 1.0;
        const maxSpd = 3.2 * boost;

        if (mag > 0.01) {
          const nsx = sx / mag;
          const nsy = sy / mag;
          let wx = nsx;
          let wy = nsy;
          if (typeof cameraYaw === "number") {
            const cy = Math.cos(cameraYaw);
            const syaw = Math.sin(cameraYaw);
            wx = nsx * cy + nsy * syaw;
            wy = -nsx * syaw + nsy * cy;
          }
          p.speed = p.speed + (maxSpd - p.speed) * Math.min(1, dt * 10);
          p.x = clamp(p.x + wx * p.speed * dt, lb, ub);
          p.y = clamp(p.y + wy * p.speed * dt, lb, ub);
          const desiredHeading = Math.atan2(wy, wx);
          const diff = wrapAngle(desiredHeading - p.heading);
          p.heading = lerpAngle(p.heading, desiredHeading, Math.min(1, dt * 12));
          p.turnRate = p.turnRate * 0.8 + clamp(diff * 1.3, -1, 1) * 0.2;
        } else {
          p.speed *= Math.max(0, 1 - dt * 10);
          p.turnRate *= 0.85;
        }
      }

      p.fitness = this.evalFn(p.x, p.y);
      if (p.fitness < p.bestFitness) {
        p.bestFitness = p.fitness;
        p.bestX = p.x;
        p.bestY = p.y;
      }
      pushTrail(p.trail, p.x, p.y, 52);

      if (this.running) {
        this.gameElapsed += dt;
      }

      // Oyun içinde anında kazanma kontrolü
      if (p.bestFitness <= this.bench.winThreshold) {
        p.finished = true;
        p.winner = "player";
        p.finishReason = `Altın Alev'i ${this.gameElapsed.toFixed(1)} sn içinde (f = ${p.bestFitness.toFixed(4)}) yakaladın!`;
        this.running = false;
      }
    }

    updateAnimation(dt, keys, cameraYaw) {
      // İzleme modunda durdurulduğunda tüm simülasyonu (konum, yön, kanat, faz, zaman) tamamen dondur
      if (this.mode === "watch" && !this.running) {
        return;
      }

      this.time += dt;

      // Ay Modu (biyolojik ilham gösterimi: paralel ışınlar, sabit α açısıyla düz uçuş)
      if (this.bioMode === "moon" && this.mode === "watch") {
        const { lb, ub } = this.bench;
        const span = ub - lb;
        for (let i = 0; i < this.N; i++) {
          const m = this.moths[i];
          m.wingPhase += dt * 13;
          const targetAng = wrapAngle(this.moonHeadingAngle - (this.moonAlphaDeg * Math.PI) / 180);
          m.heading = lerpAngle(m.heading, targetAng, Math.min(1, dt * 6));
          m.turnRate *= 0.85;
          const spd = 1.45;
          m.dispX += Math.cos(m.heading) * spd * dt;
          m.dispY += Math.sin(m.heading) * spd * dt;
          // Sınırdan sarmala (sonsuz düz uçuş hissi)
          if (m.dispX > ub) { m.dispX -= span; m.trail = []; }
          if (m.dispX < lb) { m.dispX += span; m.trail = []; }
          if (m.dispY > ub) { m.dispY -= span; m.trail = []; }
          if (m.dispY < lb) { m.dispY += span; m.trail = []; }
          m.fitness = this.evalFn(m.dispX, m.dispY);
          const maxTrail = i === this.selectedMothIdx ? 34 : 10;
          pushTrail(m.trail, m.dispX, m.dispY, maxTrail);
        }
        return;
      }

      // Oyun modunda oyuncu her zaman hareket edebilir (MFO durmuşsa bile başlatma için hazır)
      if (this.mode === "game") {
        this._updatePlayer(dt, keys, cameraYaw);
      }

      // Oyun/izleme duraklatılmışsa AI güve hareketini dondur
      if (!this.running) {
        return;
      }

      // MFO spiral animasyonu
      if (this.iter < this.Tmax) {
        const gameFactor = this.mode === "game" ? 0.62 : 1.0; // Yarışta adil tempo
        const stepDur = this.iterDuration / (this.speed * gameFactor);
        this.phase += dt / stepDur;
        while (this.phase >= 1.0 && this.running && this.iter < this.Tmax) {
          this.phase -= 1.0;
          this._commitIteration();
        }
      }

      // Yumuşak logaritmik spiral interpolasyonu (güveler ışınlanmasın, süzülsün)
      const s = clamp(this.phase, 0, 1);
      const ease = s < 0.5 ? 2 * s * s : 1 - Math.pow(-2 * s + 2, 2) / 2;
      const { lb, ub } = this.bench;

      for (let i = 0; i < this.N; i++) {
        const m = this.moths[i];
        m.wingPhase += dt * (11 + (i % 5) * 1.4);

        const F = this.flames[m.targetFlameIdx] || this.flames[0];
        const r0 = Math.hypot(m.prevX - F.x, m.prevY - F.y);
        const r1 = Math.hypot(m.x - F.x, m.y - F.y);
        const a0 = Math.atan2(m.prevY - F.y, m.prevX - F.x);
        const a1 = Math.atan2(m.y - F.y, m.x - F.x);
        const swirl = (1 - ease) * Math.sin(ease * Math.PI) * 1.25;
        const rr = r0 + (r1 - r0) * ease;
        const aa = lerpAngle(a0, a1, ease) + swirl;

        const targetX = clamp(F.x + rr * Math.cos(aa), lb, ub);
        const targetY = clamp(F.y + rr * Math.sin(aa), lb, ub);

        const oldX = m.dispX;
        const oldY = m.dispY;
        const dx = targetX - oldX;
        const dy = targetY - oldY;
        const moveLen = Math.hypot(dx, dy);

        m.dispX = targetX;
        m.dispY = targetY;

        if (moveLen > 0.002) {
          const desired = Math.atan2(dy, dx);
          const diff = wrapAngle(desired - m.heading);
          m.heading = wrapAngle(m.heading + diff * Math.min(1, dt * 7.5));
          m.turnRate = m.turnRate * 0.85 + clamp(diff * 1.4, -1, 1) * 0.15;
          const maxTrail = i === this.selectedMothIdx ? 34 : 10;
          pushTrail(m.trail, m.dispX, m.dispY, maxTrail);
        } else {
          // Duraklatılmışken yavaşça hedef aleve dönük dursun
          const look = Math.atan2(F.y - m.dispY, F.x - m.dispX);
          m.heading = lerpAngle(m.heading, look, Math.min(1, dt * 2.5));
          m.turnRate *= 0.9;
        }
      }
    }

    getPOVActor() {
      if (this.mode === "game") {
        const p = this.player;
        // En yakın aktif alev
        let nearestIdx = 0;
        let minD = Infinity;
        for (let i = 0; i < Math.min(this.flameNo, this.flames.length); i++) {
          const d = Math.hypot(this.flames[i].x - p.x, this.flames[i].y - p.y);
          if (d < minD) { minD = d; nearestIdx = i; }
        }
        return {
          isPlayer: true,
          label: "SEN (Oyuncu Güvesi)",
          x: p.x,
          y: p.y,
          heading: p.heading,
          turnRate: p.turnRate,
          fitness: p.fitness,
          targetFlameIdx: nearestIdx,
          lastD: minD,
          lastT: 0,
          lastS: p.fitness,
        };
      }
      const m = this.moths[this.selectedMothIdx] || this.moths[0];
      return {
        isPlayer: false,
        label: `Güve #${m.id + 1}`,
        x: m.dispX,
        y: m.dispY,
        heading: m.heading,
        turnRate: m.turnRate,
        fitness: this.evalFn(m.dispX, m.dispY),
        targetFlameIdx: m.targetFlameIdx,
        lastD: m.lastD,
        lastT: m.lastT,
        lastS: m.lastS,
      };
    }
  }

  MFO.BENCHMARKS = BENCHMARKS;
  MFO.MFOEngine = MFOEngine;
  MFO.clamp = clamp;
  MFO.wrapAngle = wrapAngle;
})();
