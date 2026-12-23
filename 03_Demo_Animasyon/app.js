/* ============================================================================
 * BIL4123 — "MFO: Alev Avı"
 * Uygulama Bağlayıcısı: 3-Sütunlu 2D Harita + Canlı Matematik Paneli + Oyun
 * ============================================================================ */
(function () {
  "use strict";

  const MFO = window.MFO;
  const engine = new MFO.MFOEngine();

  const workspace = document.getElementById("workspace");
  const resizerLeft = document.getElementById("resizerLeft");
  const resizerRight = document.getElementById("resizerRight");
  const canvasOverview = document.getElementById("canvasOverview");
  const canvasConv = document.getElementById("canvasConv");
  const mathPanelEl = document.getElementById("mathPanel");

  // Sürüklenebilir panel ayırıcıları (Sol: 210–440px, Sağ: 320–680px)
  const DEFAULT_LEFT = 265;
  const DEFAULT_RIGHT = 460;
  function initResizer(handle, side) {
    let dragging = false;
    handle.addEventListener("pointerdown", (ev) => {
      ev.preventDefault();
      dragging = true;
      handle.classList.add("active");
      document.body.classList.add("resizing");
      handle.setPointerCapture?.(ev.pointerId);
    });
    handle.addEventListener("pointermove", (ev) => {
      if (!dragging) return;
      const rect = workspace.getBoundingClientRect();
      if (side === "left") {
        const curRight = parseFloat(getComputedStyle(workspace).getPropertyValue("--right-w")) || DEFAULT_RIGHT;
        const maxLeft = Math.max(210, Math.min(440, rect.width - curRight - 300));
        const next = Math.max(210, Math.min(maxLeft, ev.clientX - rect.left));
        workspace.style.setProperty("--left-w", `${Math.round(next)}px`);
      } else {
        const curLeft = parseFloat(getComputedStyle(workspace).getPropertyValue("--left-w")) || DEFAULT_LEFT;
        const maxRight = Math.max(320, Math.min(680, rect.width - curLeft - 300));
        const next = Math.max(320, Math.min(maxRight, rect.right - ev.clientX));
        workspace.style.setProperty("--right-w", `${Math.round(next)}px`);
      }
    });
    const stopDrag = () => {
      if (!dragging) return;
      dragging = false;
      handle.classList.remove("active");
      document.body.classList.remove("resizing");
    };
    handle.addEventListener("pointerup", stopDrag);
    handle.addEventListener("pointercancel", stopDrag);
    handle.addEventListener("dblclick", () => {
      workspace.style.setProperty(
        side === "left" ? "--left-w" : "--right-w",
        `${side === "left" ? DEFAULT_LEFT : DEFAULT_RIGHT}px`
      );
    });
  }
  initResizer(resizerLeft, "left");
  initResizer(resizerRight, "right");

  const overview = new MFO.OverviewRenderer(canvasOverview, engine);
  const conv = new MFO.ConvergenceRenderer(canvasConv, engine);
  const mathPanel = new MFO.MathPanelRenderer(mathPanelEl, engine, () => syncUI());

  // DOM Elemanları
  const btnModeWatch = document.getElementById("btnModeWatch");
  const btnModeGame = document.getElementById("btnModeGame");
  const btnBioMode = document.getElementById("btnBioMode");
  const btnFullscreen = document.getElementById("btnFullscreen");

  const statusBadge = document.getElementById("statusBadge");
  const selFunction = document.getElementById("selFunction");
  const btnStart = document.getElementById("btnStart");
  const btnPause = document.getElementById("btnPause");
  const btnStep = document.getElementById("btnStep");
  const btnReset = document.getElementById("btnReset");

  const rngN = document.getElementById("rngN");
  const rngTmax = document.getElementById("rngTmax");
  const rngB = document.getElementById("rngB");
  const rngSpeed = document.getElementById("rngSpeed");
  const valN = document.getElementById("valN");
  const valTmax = document.getElementById("valTmax");
  const valB = document.getElementById("valB");
  const valSpeed = document.getElementById("valSpeed");

  const kpiIter = document.getElementById("kpiIter");
  const kpiFlames = document.getElementById("kpiFlames");
  const kpiR = document.getElementById("kpiR");
  const kpiBest = document.getElementById("kpiBest");
  const kpiBestLabel = document.getElementById("kpiBestLabel");

  const resultOverlay = document.getElementById("resultOverlay");
  const resTitle = document.getElementById("resTitle");
  const resReason = document.getElementById("resReason");
  const resPlayerScore = document.getElementById("resPlayerScore");
  const resMfoScore = document.getElementById("resMfoScore");
  const btnPlayAgain = document.getElementById("btnPlayAgain");
  const btnBackToWatch = document.getElementById("btnBackToWatch");

  const keys = { up: false, down: false, left: false, right: false, shift: false };

  function syncUI() {
    const isGame = engine.mode === "game";
    const isDone = isGame ? engine.player.finished : engine.iter >= engine.Tmax && !engine.running;

    btnModeWatch.classList.toggle("active", !isGame);
    btnModeGame.classList.toggle("active", isGame);

    btnBioMode.classList.toggle("hidden", isGame);
    if (engine.bioMode === "moon") {
      btnBioMode.textContent = "🔥 Alev: Spiral";
      btnBioMode.classList.add("moon");
    } else {
      btnBioMode.textContent = "🌙 Ay: Düz Uçuş";
      btnBioMode.classList.remove("moon");
    }

    // Durum rozeti
    if (engine.running) {
      statusBadge.textContent = "● ÇALIŞIYOR";
      statusBadge.className = "status-badge running";
    } else if (isDone) {
      statusBadge.textContent = "✓ TAMAMLANDI";
      statusBadge.className = "status-badge done";
    } else {
      statusBadge.textContent = "⏸ DURDURULDU";
      statusBadge.className = "status-badge paused";
    }

    // Ayrı Başlat ve Durdur butonları
    btnStart.disabled = engine.running;
    btnPause.disabled = !engine.running;
    btnStep.disabled = isGame || (engine.iter >= engine.Tmax && engine.bioMode !== "moon");

    kpiBestLabel.textContent = isGame ? "Sen / MFO" : "En İyi (OF₁)";

    if (isGame && engine.player.finished) {
      resultOverlay.classList.remove("hidden");
      if (engine.player.winner === "player") {
        resTitle.textContent = "🏆 Tebrikler, Kazandın!";
        resTitle.style.color = "#34D399";
      } else if (engine.player.winner === "mfo") {
        resTitle.textContent = "🔥 MFO Sürüsü Kazandı!";
        resTitle.style.color = "#F97316";
      } else {
        resTitle.textContent = "⚡ Beraberlik!";
        resTitle.style.color = "#FBBF24";
      }
      resReason.textContent = engine.player.finishReason;
      resPlayerScore.textContent = engine.player.bestFitness.toFixed(4);
      resMfoScore.textContent = engine.flames[0] ? engine.flames[0].fitness.toFixed(4) : "0.0000";
    } else {
      resultOverlay.classList.add("hidden");
    }

    mathPanel.render(true);
  }

  function updateKPIs() {
    kpiIter.textContent = `${engine.iter} / ${engine.Tmax}`;
    kpiFlames.textContent =
      engine.bioMode === "moon" && engine.mode === "watch" ? "Ay (∞)" : String(engine.flameNo);
    const rFormatted = engine.r < 0 ? engine.r.toFixed(2).replace("-", "−") : engine.r.toFixed(2);
    kpiR.textContent = rFormatted;
    const bestVal = engine.flames[0] ? engine.flames[0].fitness : 0;
    if (engine.mode === "game") {
      kpiBest.textContent = `${engine.player.bestFitness.toFixed(2)}/${bestVal.toFixed(2)}`;
    } else {
      kpiBest.textContent = bestVal < 0.001 ? bestVal.toExponential(2) : bestVal.toFixed(4);
    }
  }

  // ── Olay Dinleyicileri (Space tuşu butonu tetiklemesin diye blur!) ─────────
  btnModeWatch.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    if (engine.mode !== "watch") {
      engine.running = false;
      engine.setMode("watch");
      syncUI();
    }
  });

  btnModeGame.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    if (engine.mode !== "game") {
      engine.setMode("game");
      engine.running = true;
      syncUI();
    }
  });

  btnBioMode.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.setBioMode(engine.bioMode === "moon" ? "flame" : "moon");
    engine.running = true;
    syncUI();
  });

  btnFullscreen.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.().catch(() => {});
    } else {
      document.exitFullscreen?.().catch(() => {});
    }
  });

  selFunction.addEventListener("change", (ev) => {
    ev.currentTarget.blur();
    engine.running = false;
    engine.setFunction(selFunction.value);
    mathPanel.resetStream(true);
    syncUI();
  });

  btnStart.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    if (engine.mode === "watch" && engine.iter >= engine.Tmax) {
      engine.reset();
      mathPanel.resetStream(true);
    }
    if (engine.mode === "game" && engine.player.finished) {
      engine.reset();
      mathPanel.resetStream(true);
    }
    engine.running = true;
    syncUI();
  });

  btnPause.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.running = false;
    syncUI();
  });

  btnStep.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.running = false;
    if (engine.bioMode === "moon") engine.setBioMode("flame");
    engine.stepIteration();
    syncUI();
  });

  btnReset.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.running = false;
    engine.reset();
    mathPanel.resetStream(true);
    syncUI();
  });

  btnPlayAgain.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.setMode("game");
    engine.running = true;
    mathPanel.resetStream(true);
    syncUI();
  });

  btnBackToWatch.addEventListener("click", (ev) => {
    ev.currentTarget.blur();
    engine.running = false;
    engine.setMode("watch");
    mathPanel.resetStream(true);
    syncUI();
  });

  // 4 Slider (N veya T değiştiğinde duraklatıp temiz sıfırla)
  rngN.addEventListener("input", () => {
    engine.running = false;
    engine.N = Number(rngN.value);
    valN.textContent = String(engine.N);
    engine.reset();
    mathPanel.resetStream(true);
    syncUI();
  });
  rngTmax.addEventListener("input", () => {
    engine.running = false;
    engine.Tmax = Number(rngTmax.value);
    valTmax.textContent = String(engine.Tmax);
    engine.reset();
    mathPanel.resetStream(true);
    syncUI();
  });
  rngB.addEventListener("input", () => {
    engine.b = Number(rngB.value);
    valB.textContent = engine.b.toFixed(1);
    mathPanel.render(true);
  });
  rngSpeed.addEventListener("input", () => {
    engine.speed = Number(rngSpeed.value);
    valSpeed.textContent = `${engine.speed.toFixed(2).replace(/\.00$/, ".0")}x`;
  });

  // 2D haritada güve tıklama → Sağ matematik panelini anında güncelle
  canvasOverview.addEventListener("click", (ev) => {
    if (engine.mode !== "watch") return;
    const rect = canvasOverview.getBoundingClientRect();
    const { wx, wy } = overview.screenToWorld(ev.clientX - rect.left, ev.clientY - rect.top);
    if (engine.selectMothAt(wx, wy, 0.72) >= 0) syncUI();
  });

  // Klavye (Oyun Modu: 2D eksenlerle hizalı WASD / Ok tuşları + Shift + Space)
  window.addEventListener("keydown", (ev) => {
    const code = ev.code;
    if (
      ["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"].includes(code) &&
      engine.mode === "game"
    ) {
      ev.preventDefault();
    }
    if (code === "KeyW" || code === "ArrowUp") keys.up = true;
    if (code === "KeyS" || code === "ArrowDown") keys.down = true;
    if (code === "KeyA" || code === "ArrowLeft") keys.left = true;
    if (code === "KeyD" || code === "ArrowRight") keys.right = true;
    if (code === "ShiftLeft" || code === "ShiftRight") keys.shift = true;
    if (code === "Space" && engine.mode === "game" && !ev.repeat) {
      engine.triggerPlayerSpiral();
    }
  });
  window.addEventListener("keyup", (ev) => {
    const code = ev.code;
    if (code === "KeyW" || code === "ArrowUp") keys.up = false;
    if (code === "KeyS" || code === "ArrowDown") keys.down = false;
    if (code === "KeyA" || code === "ArrowLeft") keys.left = false;
    if (code === "KeyD" || code === "ArrowRight") keys.right = false;
    if (code === "ShiftLeft" || code === "ShiftRight") keys.shift = false;
  });

  // URL parametre desteği (sunum kısayolları ve test için)
  const params = new URLSearchParams(window.location.search);
  const qMap = params.get("map");
  const qMode = params.get("mode");
  const qBio = params.get("bio");
  const qSteps = Number(params.get("steps") || 0);
  if (qMap && MFO.BENCHMARKS[qMap]) {
    selFunction.value = qMap;
    engine.setFunction(qMap);
  }
  if (qMode === "game") engine.setMode("game");
  if (qBio === "moon") engine.setBioMode("moon");
  if (qSteps > 0 && engine.mode === "watch") {
    mathPanel.resetStream(true);
    for (let s = 0; s < Math.min(qSteps, engine.Tmax - 1); s++) {
      engine.stepIteration();
      mathPanel.recordCurrentStep();
    }
  }
  if (params.get("autoplay") === "1") engine.running = true;

  // ── 60 FPS Ana Döngü ────────────────────────────────────────────────────────
  let lastTs = performance.now();
  let wasFinished = engine.player.finished;
  let wasRunning = engine.running;
  let wasIter = engine.iter;

  function frame(ts) {
    const dt = Math.min(0.05, Math.max(0.001, (ts - lastTs) / 1000));
    lastTs = ts;

    // 2D harita her zaman dünya eksenleriyle hizalı (cameraYaw = null)
    engine.updateAnimation(dt, keys, null);

    overview.render();
    conv.render();
    mathPanel.render(false);
    updateKPIs();

    if (
      engine.player.finished !== wasFinished ||
      engine.running !== wasRunning ||
      engine.iter !== wasIter
    ) {
      wasFinished = engine.player.finished;
      wasRunning = engine.running;
      wasIter = engine.iter;
      syncUI();
    }

    requestAnimationFrame(frame);
  }

  window.MFO_APP = { engine, syncUI, mathPanel, overview, conv };
  syncUI();
  updateKPIs();
  requestAnimationFrame(frame);
})();
