<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>M.E.W. // Psychic-Neural Desktop AI System</title>
  <style>
    :root {
      --bg-void: #05070d;
      --bg-panel: rgba(12, 18, 34, 0.72);
      --mew-pink: #ff6ec7;
      --mew-glow: rgba(255, 110, 199, 0.45);
      --jarvis-cyan: #00f0ff;
      --jarvis-glow: rgba(0, 240, 255, 0.4);
      --arc-gold: #ffd166;
      --text-main: #eaf4ff;
      --text-muted: #8fa3bf;
      --border-hud: rgba(0, 240, 255, 0.28);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background: radial-gradient(circle at 20% 20%, #160c28 0%, #060913 55%, #03050a 100%);
      color: var(--text-main);
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
      line-height: 1.5;
    }

    /* Subtle HUD Grid Overlay */
    body::before {
      content: "";
      position: fixed;
      inset: 0;
      background-image:
        linear-gradient(rgba(0, 240, 255, 0.04) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 110, 199, 0.04) 1px, transparent 1px);
      background-size: 44px 44px;
      pointer-events: none;
      z-index: 0;
    }

    .container {
      position: relative;
      z-index: 1;
      max-width: 1200px;
      margin: 0 auto;
      padding: 28px 20px 60px;
    }

    /* Top HUD Bar */
    .hud-header {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      padding: 16px 24px;
      background: var(--bg-panel);
      border: 1px solid var(--border-hud);
      border-radius: 14px;
      backdrop-filter: blur(12px);
      box-shadow: 0 0 30px rgba(0, 240, 255, 0.08);
      margin-bottom: 32px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 14px;
    }

    .dex-badge {
      padding: 4px 10px;
      border-radius: 6px;
      background: linear-gradient(135deg, rgba(255, 110, 199, 0.25), rgba(0, 240, 255, 0.25));
      border: 1px solid var(--mew-pink);
      color: var(--mew-pink);
      font-family: monospace;
      font-weight: 700;
      font-size: 0.85rem;
      letter-spacing: 1px;
    }

    .brand h1 {
      font-size: 1.5rem;
      letter-spacing: 2px;
      background: linear-gradient(90deg, var(--mew-pink), #ffffff, var(--jarvis-cyan));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .status-pill {
      display: flex;
      align-items: center;
      gap: 10px;
      font-family: monospace;
      font-size: 0.85rem;
      color: var(--jarvis-cyan);
      background: rgba(0, 240, 255, 0.08);
      padding: 8px 14px;
      border-radius: 999px;
      border: 1px solid rgba(0, 240, 255, 0.35);
    }

    .pulse-dot {
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--jarvis-cyan);
      box-shadow: 0 0 10px var(--jarvis-cyan);
      animation: pulse 1.6s infinite ease-in-out;
    }

    @keyframes pulse {
      0%, 100% { transform: scale(1); opacity: 1; }
      50% { transform: scale(1.45); opacity: 0.5; }
    }

    /* Hero Core Section */
    .hero-grid {
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 28px;
      align-items: center;
      margin-bottom: 36px;
    }

    @media (max-width: 880px) {
      .hero-grid {
        grid-template-columns: 1fr;
      }
    }

    .hero-copy {
      background: var(--bg-panel);
      border: 1px solid var(--border-hud);
      border-radius: 18px;
      padding: 32px;
      backdrop-filter: blur(12px);
    }

    .eyebrow {
      font-family: monospace;
      color: var(--mew-pink);
      text-transform: uppercase;
      letter-spacing: 2px;
      font-size: 0.82rem;
      margin-bottom: 10px;
    }

    .hero-copy h2 {
      font-size: 2.35rem;
      line-height: 1.18;
      margin-bottom: 16px;
    }

    .hero-copy p {
      color: var(--text-muted);
      font-size: 1.02rem;
      margin-bottom: 24px;
    }

    .dna-tags {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 26px;
    }

    .dna-tag {
      padding: 6px 12px;
      border-radius: 8px;
      font-size: 0.82rem;
      font-family: monospace;
      background: rgba(255, 255, 255, 0.04);
      border: 1px solid rgba(255, 255, 255, 0.14);
    }

    .dna-tag.pink { border-color: rgba(255, 110, 199, 0.5); color: #ffb3e2; }
    .dna-tag.cyan { border-color: rgba(0, 240, 255, 0.5); color: #99f7ff; }

    /* Interactive Arc-Psychic Reactor Visual */
    .reactor-stage {
      position: relative;
      height: 360px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      background: radial-gradient(circle, rgba(255, 110, 199, 0.12) 0%, rgba(0, 240, 255, 0.06) 45%, transparent 72%);
      border: 1px solid var(--border-hud);
      border-radius: 18px;
      overflow: hidden;
    }

    .ring {
      position: absolute;
      border-radius: 50%;
      pointer-events: none;
    }

    .ring-outer {
      width: 260px;
      height: 260px;
      border: 2px dashed rgba(0, 240, 255, 0.45);
      animation: spinCW 22s linear infinite;
    }

    .ring-mid {
      width: 205px;
      height: 205px;
      border: 2px solid transparent;
      border-top-color: var(--mew-pink);
      border-bottom-color: var(--jarvis-cyan);
      animation: spinCCW 11s linear infinite;
    }

    .ring-inner {
      width: 150px;
      height: 150px;
      border: 1px dotted rgba(255, 209, 102, 0.6);
      animation: spinCW 8s linear infinite;
    }

    .mew-core {
      position: relative;
      z-index: 2;
      width: 96px;
      height: 96px;
      border-radius: 50%;
      background: radial-gradient(circle at 35% 35%, #ffffff 0%, var(--mew-pink) 48%, #4a1259 100%);
      box-shadow:
        0 0 30px var(--mew-glow),
        0 0 65px var(--jarvis-glow),
        inset 0 0 18px #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: monospace;
      font-weight: 800;
      font-size: 1.05rem;
      color: #090b14;
      cursor: pointer;
      transition: transform 0.25s ease;
    }

    .mew-core:hover {
      transform: scale(1.08);
    }

    .reactor-caption {
      position: absolute;
      bottom: 16px;
      font-family: monospace;
      font-size: 0.78rem;
      color: var(--text-muted);
      letter-spacing: 1px;
    }

    @keyframes spinCW {
      from { transform: rotate(0deg); }
      to { transform: rotate(360deg); }
    }

    @keyframes spinCCW {
      from { transform: rotate(360deg); }
      to { transform: rotate(0deg); }
    }

    /* Section Headings */
    .section-title {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin: 38px 0 18px;
      padding-bottom: 10px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }

    .section-title h3 {
      font-size: 1.25rem;
      letter-spacing: 1px;
      text-transform: uppercase;
    }

    .section-title span {
      font-family: monospace;
      font-size: 0.82rem;
      color: var(--text-muted);
    }

    /* Dual Matrix: Mew Properties x J.A.R.V.I.S. Features */
    .matrix-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(270px, 1fr));
      gap: 20px;
    }

    .card {
      background: var(--bg-panel);
      border: 1px solid rgba(255, 255, 255, 0.1);
      border-radius: 16px;
      padding: 22px;
      transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }

    .card:hover {
      transform: translateY(-4px);
      border-color: var(--jarvis-cyan);
      box-shadow: 0 10px 26px rgba(0, 240, 255, 0.12);
    }

    .card.psychic:hover {
      border-color: var(--mew-pink);
      box-shadow: 0 10px 26px rgba(255, 110, 199, 0.14);
    }

    .card-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
    }

    .badge-mini {
      font-family: monospace;
      font-size: 0.72rem;
      padding: 3px 8px;
      border-radius: 4px;
      text-transform: uppercase;
    }

    .badge-mew {
      background: rgba(255, 110, 199, 0.18);
      color: var(--mew-pink);
      border: 1px solid rgba(255, 110, 199, 0.4);
    }

    .badge-jarvis {
      background: rgba(0, 240, 255, 0.15);
      color: var(--jarvis-cyan);
      border: 1px solid rgba(0, 240, 255, 0.4);
    }

    .card h4 {
      font-size: 1.1rem;
      margin-bottom: 8px;
      color: #ffffff;
    }

    .card p {
      font-size: 0.92rem;
      color: var(--text-muted);
      margin-bottom: 14px;
    }

    .stat-bar-wrap {
      background: rgba(255, 255, 255, 0.07);
      height: 6px;
      border-radius: 999px;
      overflow: hidden;
    }

    .stat-bar {
      height: 100%;
      border-radius: 999px;
      background: linear-gradient(90deg, var(--mew-pink), var(--jarvis-cyan));
    }

    /* Interactive Command Terminal */
    .terminal-box {
      margin-top: 38px;
      background: rgba(7, 11, 22, 0.9);
      border: 1px solid var(--jarvis-cyan);
      border-radius: 16px;
      padding: 24px;
      box-shadow: 0 0 32px rgba(0, 240, 255, 0.1);
    }

    .terminal-controls {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 18px;
    }

    .cmd-btn {
      background: rgba(0, 240, 255, 0.1);
      color: var(--jarvis-cyan);
      border: 1px solid rgba(0, 240, 255, 0.35);
      padding: 8px 14px;
      border-radius: 8px;
      font-family: monospace;
      font-size: 0.84rem;
      cursor: pointer;
      transition: all 0.2s ease;
    }

    .cmd-btn:hover {
      background: var(--jarvis-cyan);
      color: #05070d;
      font-weight: 700;
    }

    .cmd-btn.mew-btn {
      background: rgba(255, 110, 199, 0.12);
      color: var(--mew-pink);
      border-color: rgba(255, 110, 199, 0.4);
    }

    .cmd-btn.mew-btn:hover {
      background: var(--mew-pink);
      color: #05070d;
    }

    .console-screen {
      background: #03050a;
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 10px;
      padding: 16px;
      font-family: "Consolas", "Courier New", monospace;
      font-size: 0.9rem;
      min-height: 135px;
      color: #cfe8ff;
    }

    .console-line {
      margin-bottom: 8px;
    }

    .prompt-tag {
      color: var(--mew-pink);
      font-weight: 700;
    }

    .sys-tag {
      color: var(--jarvis-cyan);
      font-weight: 700;
    }

    footer {
      margin-top: 44px;
      text-align: center;
      font-family: monospace;
      font-size: 0.82rem;
      color: var(--text-muted);
    }
  </style>
</head>
<body>
  <div class="container">
    <!-- Top HUD Header -->
    <header class="hud-header">
      <div class="brand">
        <span class="dex-badge">NO. 0151 // PYTHON CORE</span>
        <h1>PROJECT M.E.W.</h1>
      </div>
      <div class="status-pill">
        <span class="pulse-dot"></span>
        <span>WAKE WORD: "MEW" | NEURAL HUD ONLINE</span>
      </div>
    </header>

    <!-- Hero Showcase -->
    <section class="hero-grid">
      <div class="hero-copy">
        <div class="eyebrow">Psychic Genetic Adaptability × Stark-Grade Telemetry</div>
        <h2>Your Personal Python AI Assistant With Legendary DNA</h2>
        <p>
          <strong>Mew</strong> fuses the universal adaptability and psychic intuition of Pokémon #151
          with the real-time voice command, screen vision, and system automation architecture of
          Iron Man's <strong>J.A.R.V.I.S.</strong>—built from scratch in Python.
        </p>
        <div class="dna-tags">
          <span class="dna-tag pink">Type: Psychic / Neural</span>
          <span class="dna-tag pink">Ability: Synchronize</span>
          <span class="dna-tag cyan">Sub-1s Voice Loop</span>
          <span class="dna-tag cyan">Live Screen Vision</span>
          <span class="dna-tag">Python 3.10+</span>
        </div>
      </div>

      <div class="reactor-stage">
        <div class="ring ring-outer"></div>
        <div class="ring ring-mid"></div>
        <div class="ring ring-inner"></div>
        <div class="mew-core" id="coreOrb" title="Click to pulse Psychic Arc Core">MEW</div>
        <div class="reactor-caption" id="coreStatus">PSYCHIC-ARC CORE: BALANCED (100 / 100 / 100)</div>
      </div>
    </section>

    <!-- Section 1: Pokémon Mew Properties mapped to AI Architecture -->
    <div class="section-title">
      <h3>01 // Mew Legendary Properties (AI Architecture)</h3>
      <span>POKÉDEX #151 BIOMETRIC MAPPING</span>
    </div>

    <section class="matrix-grid">
      <article class="card psychic">
        <div class="card-top">
          <span class="badge-mini badge-mew">Genetic Ancestor</span>
          <span>100%</span>
        </div>
        <h4>Universal Skill DNA</h4>
        <p>
          Just as Mew holds the genetic code of every Pokémon and learns any TM, Mew's modular Python
          plugin system dynamically loads new tools, scripts, and APIs on command.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 100%;"></div></div>
      </article>

      <article class="card psychic">
        <div class="card-top">
          <span class="badge-mini badge-mew">Ability: Synchronize</span>
          <span>100%</span>
        </div>
        <h4>Context & Intent Mirroring</h4>
        <p>
          Synchronizes directly with your active workspace, mirroring your workflow state, clipboard,
          and current window context before generating a response.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 95%;"></div></div>
      </article>

      <article class="card psychic">
        <div class="card-top">
          <span class="badge-mini badge-mew">Base Stats: All 100</span>
          <span>BALANCED</span>
        </div>
        <h4>Speed, Privacy & Reasoning</h4>
        <p>
          Balanced across local offline execution (Ollama + pyttsx3) and cloud multimodal reasoning—no
          bottlenecks between latency, intelligence, and privacy.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 92%;"></div></div>
      </article>

      <article class="card psychic">
        <div class="card-top">
          <span class="badge-mini badge-mew">Psychic Mirage</span>
          <span>STEALTH</span>
        </div>
        <h4>Zero-Bloat Background Daemon</h4>
        <p>
          Runs silently in the system tray with minimal RAM footprint until triggered by the
          <em>"Mew"</em> wake word, appearing only when summoned.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 98%;"></div></div>
      </article>
    </section>

    <!-- Section 2: J.A.R.V.I.S. Tactical Features -->
    <div class="section-title">
      <h3>02 // J.A.R.V.I.S. Tactical Suite (Python Modules)</h3>
      <span>MARK-VII DESKTOP INTEGRATION</span>
    </div>

    <section class="matrix-grid">
      <article class="card">
        <div class="card-top">
          <span class="badge-mini badge-jarvis">Voice Interface</span>
          <span>SpeechRecognition</span>
        </div>
        <h4>Hands-Free Wake-Word Comms</h4>
        <p>
          Continuous ambient-calibrated audio listening with instant speech-to-text transcription and
          natural neural voice synthesis replies.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 96%;"></div></div>
      </article>

      <article class="card">
        <div class="card-top">
          <span class="badge-mini badge-jarvis">Optical HUD</span>
          <span>mss + Vision LLM</span>
        </div>
        <h4>Real-Time Screen Diagnostics</h4>
        <p>
          Captures high-speed frame buffers of your monitor on demand to debug code, analyze charts,
          or summarize open articles aloud.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 94%;"></div></div>
      </article>

      <article class="card">
        <div class="card-top">
          <span class="badge-mini badge-jarvis">Suit Automation</span>
          <span>subprocess / OS</span>
        </div>
        <h4>Instant App & System Control</h4>
        <p>
          Launches IDEs, browsers, terminals, and custom Python workflows via voice commands without
          touching your keyboard or mouse.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 97%;"></div></div>
      </article>

      <article class="card">
        <div class="card-top">
          <span class="badge-mini badge-jarvis">Tactical Briefing</span>
          <span>APIs & Workflows</span>
        </div>
        <h4>Schedule, Mail & Research Copilot</h4>
        <p>
          Connects to local files, web search, and productivity APIs to deliver concise, Stark-style
          spoken status briefings.
        </p>
        <div class="stat-bar-wrap"><div class="stat-bar" style="width: 90%;"></div></div>
      </article>
    </section>

    <!-- Interactive Live Simulation Console -->
    <section class="terminal-box">
      <div class="section-title" style="margin-top: 0;">
        <h3>03 // Interactive M.E.W. Command Simulator</h3>
        <span>CLICK A VOICE PROMPT TO TEST</span>
      </div>
      <div class="terminal-controls">
        <button class="cmd-btn mew-btn" onclick="runCommand('Mew, scan my screen and explain this bug.', 'Optical HUD captured 1920x1080 frame via mss. Vision Core detected a missing await on line 42. Ready to patch.')">
          "Mew, scan my screen"
        </button>
        <button class="cmd-btn" onclick="runCommand('Mew, launch VS Code and start my dev server.', 'Executing subprocess: launching Visual Studio Code and initializing local environment. All systems nominal, Sir.')">
          "Mew, launch VS Code"
        </button>
        <button class="cmd-btn mew-btn" onclick="runCommand('Mew, activate Psychic Synchronize mode.', 'Synchronize active: Loaded all 151 modular Python skill bindings. Base latency: 420ms.')">
          "Activate Synchronize"
        </button>
        <button class="cmd-btn" onclick="runCommand('Mew, run full system diagnostics.', 'CPU: 14% | RAM: 38% | Ollama Local Engine: ONLINE | Wake-Word Listener: ARMED.')">
          "System diagnostics"
        </button>
      </div>
      <div class="console-screen" id="consoleOutput">
        <div class="console-line"><span class="sys-tag">[M.E.W. KERNEL]</span> Initialized Python 3.10+ audio & vision pipeline.</div>
        <div class="console-line"><span class="prompt-tag">[LISTENING]</span> Say "Mew" or select a simulated command above...</div>
      </div>
    </section>

    <footer>
      PROJECT M.E.W. // Custom Python AI Voice Assistant — Built from Scratch
    </footer>
  </div>

  <script>
    function runCommand(userPrompt, mewReply) {
      const consoleEl = document.getElementById("consoleOutput");
      const coreStatus = document.getElementById("coreStatus");

      consoleEl.innerHTML = `
        <div class="console-line"><span class="prompt-tag">[USER VOICE]</span> "${userPrompt}"</div>
        <div class="console-line"><span class="sys-tag">[M.E.W. CORE]</span> Processing intent & telemetry...</div>
      `;
      coreStatus.textContent = "PSYCHIC-ARC CORE: EXECUTING COMMAND...";

      setTimeout(() => {
        consoleEl.innerHTML += `
          <div class="console-line"><span class="sys-tag">[M.E.W. TTS]</span> ${mewReply}</div>
        `;
        coreStatus.textContent = "PSYCHIC-ARC CORE: STANDBY (READY)";
      }, 450);
    }

    document.getElementById("coreOrb").addEventListener("click", () => {
      runCommand(
        "Mew, status check!",
        "Psychic neural matrix and J.A.R.V.I.S. tactical protocols are operating at 100% efficiency."
      );
    });
  </script>
</body>
</html>
