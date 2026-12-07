import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cyber Dash - Compétition & Joueurs",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        .stApp, body, html {
            background-color: #0d071f !important;
            margin: 0 !important;
            padding: 0 !important;
            overflow: hidden !important;
            height: 100dvh !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            height: 100dvh !important;
        }
        iframe {
            width: 100vw !important;
            height: 100dvh !important;
            border: none !important;
            display: block !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<style>
  *, *::before, *::after {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
    -webkit-touch-callout: none;
    touch-action: manipulation;
  }
  html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    background: #0d071f;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #ffffff;
  }
  #gameWrapper {
    position: relative;
    width: 100vw;
    height: 100vh;
    max-width: 1100px;
    max-height: 620px;
    border: 2px solid #8c33ff;
    border-radius: 10px;
    box-shadow: 0 0 24px rgba(140, 51, 255, 0.45);
    overflow: hidden;
    background: #0d071f;
    outline: none;
  }
  canvas {
    display: block;
    width: 100%;
    height: 100%;
    cursor: pointer;
    outline: none;
    touch-action: none;
  }
  .topControls {
    position: absolute;
    top: 8px;
    right: 8px;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: 5px;
    z-index: 10;
    max-width: 75%;
  }
  .hudBtn {
    background: rgba(31, 20, 71, 0.92);
    color: #00f2ff;
    border: 1.5px solid #00f2ff;
    border-radius: 7px;
    padding: 5px 8px;
    font-size: 11px;
    font-weight: bold;
    cursor: pointer;
    white-space: nowrap;
  }
  .hudBtn:active, .hudBtn:hover {
    background: #00f2ff;
    color: #0d071f;
  }
  .compBtnStyle {
    background: linear-gradient(135deg, #2b091c, #591138);
    color: #ff44cc;
    border-color: #ff44cc;
  }
  .compBtnStyle:active, .compBtnStyle:hover {
    background: #ff44cc;
    color: #0d071f;
  }
  .modalOverlay {
    display: none;
    position: absolute;
    inset: 0;
    background: rgba(9, 4, 24, 0.97);
    z-index: 25;
    padding: 12px 16px;
    flex-direction: column;
    justify-content: space-between;
    overflow-y: auto;
  }
  .modalOverlay.open {
    display: flex;
  }
  .modalHeader {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid rgba(255, 68, 204, 0.4);
    padding-bottom: 6px;
    gap: 8px;
  }
  .modalTitle {
    font-size: 15px;
    font-weight: 800;
    color: #ff44cc;
  }
  .closeModalBtn {
    background: #ff2666;
    color: #ffffff;
    border: none;
    border-radius: 7px;
    padding: 6px 12px;
    font-weight: bold;
    cursor: pointer;
    font-size: 12px;
    flex-shrink: 0;
  }
  .actionBar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    background: rgba(20, 12, 48, 0.95);
    border: 1.5px solid #ff44cc;
    border-radius: 8px;
    padding: 6px 10px;
  }
  .textInput {
    background: #0d071f;
    border: 1px solid #8c33ff;
    border-radius: 6px;
    color: #ffffff;
    padding: 5px 8px;
    font-size: 12px;
    font-weight: bold;
    width: 150px;
    text-transform: uppercase;
    user-select: text;
    -webkit-user-select: text;
  }
  .actionBtn {
    background: #ff44cc;
    color: #ffffff;
    border: none;
    border-radius: 6px;
    padding: 6px 10px;
    font-weight: 800;
    font-size: 11.5px;
    cursor: pointer;
  }
  .lbTable {
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0;
    font-size: 12.5px;
  }
  .lbTable th {
    text-align: left;
    padding: 6px 10px;
    color: #00f2ff;
    border-bottom: 1.5px solid #8c33ff;
    font-size: 11.5px;
  }
  .lbTable td {
    padding: 5px 10px;
    border-bottom: 1px solid rgba(140, 51, 255, 0.25);
  }
  .lbRowMe {
    background: rgba(0, 255, 136, 0.16);
    color: #00ff88;
    font-weight: 800;
  }
  .playCompBtn {
    background: linear-gradient(90deg, #ff44cc, #ff2666);
    color: #ffffff;
    border: none;
    border-radius: 7px;
    padding: 7px 14px;
    font-weight: 800;
    font-size: 12.5px;
    cursor: pointer;
  }
</style>
</head>
<body tabindex="0">

<div id="gameWrapper" tabindex="0">
  <div class="topControls">
    <button id="compBtn" class="hudBtn compBtnStyle" tabindex="-1">🏆 COMPÉTITION</button>
    <button id="diffBtn" class="hudBtn" tabindex="-1">🟢 ÉTAPE 1</button>
    <button id="soundBtn" class="hudBtn" tabindex="-1">🔊</button>
  </div>

  <div id="compOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle">🏆 ARÈNE COMPÉTITION — TOP 10</div>
      <button id="closeCompBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div style="overflow-y:auto; flex:1;">
      <table class="lbTable">
        <thead>
          <tr>
            <th>RANG</th>
            <th>JOUEUR</th>
            <th>LIGUE</th>
            <th>SCORE</th>
          </tr>
        </thead>
        <tbody id="lbBody"></tbody>
      </table>
    </div>

    <div class="actionBar">
      <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
        <span style="font-size:11.5px; color:#ff44cc; font-weight:bold;">👤 Pseudo :</span>
        <input id="playerNameInput" class="textInput" type="text" maxlength="14" placeholder="TON PSEUDO" />
        <button id="saveNameBtn" class="actionBtn">ENREGISTRER</button>
      </div>
      <span id="playerStatsSummary" style="font-size:11px; color:#cfc6f5;"></span>
      <button id="launchCompBtn" class="playCompBtn">⚔️ LANCER COMPÉTITION</button>
    </div>
  </div>

  <canvas id="gameCanvas" width="960" height="540" tabindex="0"></canvas>
</div>

<script>
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const compBtn = document.getElementById('compBtn');
const compOverlay = document.getElementById('compOverlay');
const closeCompBtn = document.getElementById('closeCompBtn');
const lbBody = document.getElementById('lbBody');
const playerNameInput = document.getElementById('playerNameInput');
const saveNameBtn = document.getElementById('saveNameBtn');
const playerStatsSummary = document.getElementById('playerStatsSummary');
const launchCompBtn = document.getElementById('launchCompBtn');

const diffBtn = document.getElementById('diffBtn');
const soundBtn = document.getElementById('soundBtn');

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

function ensureGameFocus() {
  try {
    window.focus();
    canvas.focus({ preventScroll: true });
  } catch (err) {}
}
window.addEventListener('load', ensureGameFocus);

let totalRunsPlayed = parseInt(localStorage.getItem('cyber_dash_runs_v1') || '0', 10);
let sessionCount = parseInt(localStorage.getItem('cyber_dash_sessions_v1') || '0', 10) + 1;
localStorage.setItem('cyber_dash_sessions_v1', String(sessionCount));

function getEstimatedOnlinePlayers() {
  const minuteBucket = Math.floor(Date.now() / 60000);
  const wave = Math.sin(minuteBucket * 0.7) * 3 + Math.cos(minuteBucket * 0.3) * 2;
  return Math.max(1, Math.round(11 + wave));
}

const COMP_RIVALS = [
  { name: 'NEO_ATLAS',    score: 4850, isBot: true },
  { name: 'SHADOW_RABAT', score: 3920, isBot: true },
  { name: 'VALKYRIE_X',   score: 3150, isBot: true },
  { name: 'CYBER_WOLF',   score: 2480, isBot: true },
  { name: 'NOVA_STRIKE',  score: 1920, isBot: true },
  { name: 'KIRA_PULSE',   score: 1450, isBot: true },
  { name: 'ZENITH_PRO',   score: 1050, isBot: true },
  { name: 'APEX_RUNNER',  score: 720,  isBot: true },
  { name: 'PIXEL_GHOST',  score: 450,  isBot: true }
];

let playerPseudo = localStorage.getItem('cyber_dash_pseudo_v1') || 'TOI (JOUEUR)';
let bestCompScore = parseInt(localStorage.getItem('cyber_dash_comp_best_v1') || '0', 10);

function getLeagueRank(score) {
  if (score >= 4500) return '👑 GRAND MAÎTRE';
  if (score >= 3000) return '💎 DIAMANT';
  if (score >= 1800) return '🥇 OR';
  if (score >= 900)  return '🥈 ARGENT';
  return '🥉 BRONZE';
}

function getCompetitionLeaderboard() {
  const list = COMP_RIVALS.map(r => ({ ...r }));
  list.push({ name: playerPseudo, score: bestCompScore, isBot: false });
  list.sort((a, b) => b.score - a.score);
  return list.slice(0, 10);
}

function renderCompetitionModal() {
  playerNameInput.value = playerPseudo;
  playerStatsSummary.textContent = `Parties : ${totalRunsPlayed} • Sessions : ${sessionCount} • ~${getEstimatedOnlinePlayers()} en ligne (estim.)`;
  const board = getCompetitionLeaderboard();
  lbBody.innerHTML = '';

  board.forEach((entry, idx) => {
    const rankNum = idx + 1;
    const medal = rankNum === 1 ? '🥇 #1' : rankNum === 2 ? '🥈 #2' : rankNum === 3 ? '🥉 #3' : `#${rankNum}`;
    const tr = document.createElement('tr');
    if (!entry.isBot) tr.className = 'lbRowMe';
    tr.innerHTML = `
      <td>${medal}</td>
      <td>${entry.name}${!entry.isBot ? ' ★' : ''}</td>
      <td>${getLeagueRank(entry.score)}</td>
      <td><strong>${entry.score} pts</strong></td>
    `;
    lbBody.appendChild(tr);
  });
}

const STAGES = [
  { id: 'ETAPE_1',     label: 'ÉTAPE 1',     icon: '🟢', color: '#00ff88', baseSpeed: 6.8, accel: 0.0008, spawnGap: 370, maxSpikes: 1, mult: 1.0, goalDist: 400,  isComp: false },
  { id: 'ETAPE_2',     label: 'ÉTAPE 2',     icon: '🟡', color: '#ffd900', baseSpeed: 7.5, accel: 0.0010, spawnGap: 350, maxSpikes: 2, mult: 1.3, goalDist: 600,  isComp: false },
  { id: 'ETAPE_3',     label: 'ÉTAPE 3',     icon: '🟠', color: '#ff9900', baseSpeed: 8.2, accel: 0.0012, spawnGap: 330, maxSpikes: 3, mult: 1.6, goalDist: 800,  isComp: false },
  { id: 'INFINI',      label: 'INFINI',      icon: '♾️', color: '#00f2ff', baseSpeed: 8.5, accel: 0.0015, spawnGap: 320, maxSpikes: 3, mult: 2.0, goalDist: null, isComp: false },
  { id: 'COMPETITION', label: 'COMPÉTITION', icon: '🏆', color: '#ff44cc', baseSpeed: 9.0, accel: 0.0019, spawnGap: 310, maxSpikes: 3, mult: 3.5, goalDist: null, isComp: true  }
];

const COMP_STAGE_INDEX = STAGES.findIndex(s => s.id === 'COMPETITION');

let stageIndex = 0;
let soundOn = true;
let state = 'MENU';
let distance = 0;
let speed = 6.8;
let gridX = 0;
let spawnTimer = 0;
let obstacles = [];

const player = {
  x: 135,
  y: FLOOR_Y - 40,
  size: 40,
  inverted: false,
  jumpSpeed: 30
};

let audioCtx = null;
function playTone(freqStart, freqEnd, duration, type = 'sine', vol = 0.14) {
  if (!soundOn) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freqStart, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(Math.max(40, freqEnd), audioCtx.currentTime + duration);
    gain.gain.setValueAtTime(vol, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + duration);
  } catch (err) {}
}

function updateDiffButtonUI() {
  const s = STAGES[stageIndex];
  diffBtn.textContent = `${s.icon} ${s.label}`;
  diffBtn.style.borderColor = s.color;
  diffBtn.style.color = s.color;
}
updateDiffButtonUI();

compBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  renderCompetitionModal();
  compOverlay.classList.add('open');
  playTone(520, 780, 0.12, 'triangle');
});

closeCompBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  compOverlay.classList.remove('open');
  ensureGameFocus();
});

saveNameBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const clean = playerNameInput.value.trim().toUpperCase();
  if (clean.length >= 2) {
    playerPseudo = clean;
    localStorage.setItem('cyber_dash_pseudo_v1', playerPseudo);
    renderCompetitionModal();
    playTone(600, 900, 0.1, 'sine');
  }
});

launchCompBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  compOverlay.classList.remove('open');
  stageIndex = COMP_STAGE_INDEX;
  updateDiffButtonUI();
  startGame();
  ensureGameFocus();
});

diffBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  stageIndex = (stageIndex + 1) % STAGES.length;
  updateDiffButtonUI();
  if (state === 'JEU') startGame();
  ensureGameFocus();
});

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊' : '🔇';
  ensureGameFocus();
});

function pressInput() {
  if (compOverlay.classList.contains('open')) return;
  ensureGameFocus();
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }
  if (state === 'JEU') {
    player.inverted = !player.inverted;
    playTone(player.inverted ? 350 : 600, player.inverted ? 750 : 280, 0.12, 'sine');
  }
}

canvas.addEventListener('pointerdown', (e) => {
  e.preventDefault();
  pressInput();
});

document.addEventListener('keydown', (e) => {
  if (compOverlay.classList.contains('open')) return;
  if (e.code === 'Space' || e.key === ' ') {
    e.preventDefault();
    if (!e.repeat) pressInput();
  }
});

function getCurrentScore() {
  return Math.floor(distance * STAGES[stageIndex].mult);
}

function startGame() {
  const stg = STAGES[stageIndex];
  totalRunsPlayed += 1;
  localStorage.setItem('cyber_dash_runs_v1', String(totalRunsPlayed));

  state = 'JEU';
  distance = 0;
  speed = stg.baseSpeed;
  spawnTimer = 0;
  obstacles = [];
  player.inverted = false;
  player.y = FLOOR_Y - player.size;
  playTone(300, 700, 0.16, 'triangle');
}

function spawnWave() {
  const stg = STAGES[stageIndex];
  const onTop = Math.random() < 0.5;
  const spikeW = 42;
  const spikeH = 48;
  const count = Math.floor(Math.random() * stg.maxSpikes) + 1;
  const startX = canvas.width + 50;

  for (let i = 0; i < count; i++) {
    const sx = startX + i * spikeW;
    const sy = onTop ? CEIL_Y : (FLOOR_Y - spikeH);
    obstacles.push({ x: sx, y: sy, w: spikeW, h: spikeH, onTop });
  }
}

function rectsCollide(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function triggerGameOver(finalScore) {
  state = 'GAMEOVER';
  playTone(220, 55, 0.4, 'sawtooth');
  if (STAGES[stageIndex].isComp && finalScore > bestCompScore) {
    bestCompScore = finalScore;
    localStorage.setItem('cyber_dash_comp_best_v1', String(bestCompScore));
  }
}

function update() {
  const stg = STAGES[stageIndex];
  gridX = (gridX - (state === 'JEU' ? speed : 2.5)) % 60;
  if (state !== 'JEU') return;

  speed += stg.accel;
  distance += speed * 0.05;
  const totalScore = getCurrentScore();

  const targetY = player.inverted ? CEIL_Y : (FLOOR_Y - player.size);
  if (player.y < targetY) player.y = Math.min(targetY, player.y + player.jumpSpeed);
  else if (player.y > targetY) player.y = Math.max(targetY, player.y - player.jumpSpeed);

  spawnTimer += speed;
  if (spawnTimer > stg.spawnGap) {
    spawnWave();
    spawnTimer = 0;
  }

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i];
    obs.x -= speed;
    const hitX = obs.x + obs.w * 0.24;
    const hitW = obs.w * 0.52;
    const hitY = obs.onTop ? obs.y : (obs.y + obs.h * 0.22);
    const hitH = obs.h * 0.78;

    if (rectsCollide(player.x + 4, player.y + 4, player.size - 8, player.size - 8, hitX, hitY, hitW, hitH)) {
      triggerGameOver(totalScore);
      break;
    }
    if (obs.x + obs.w < 0) obstacles.splice(i, 1);
  }
}

function draw() {
  const stg = STAGES[stageIndex];
  ctx.fillStyle = '#0d071f';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  ctx.strokeStyle = 'rgba(140, 51, 255, 0.18)';
  ctx.lineWidth = 1;
  for (let gx = gridX; gx < canvas.width; gx += 60) {
    ctx.beginPath(); ctx.moveTo(gx, CEIL_Y); ctx.lineTo(gx, FLOOR_Y); ctx.stroke();
  }

  ctx.fillStyle = '#1f1447';
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.strokeStyle = stg.color;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  obstacles.forEach(obs => {
    const topY = obs.onTop ? (obs.y + obs.h) : obs.y;
    const baseY = obs.onTop ? obs.y : (obs.y + obs.h);
    ctx.fillStyle = '#ff2666';
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(obs.x + obs.w / 2, topY);
    ctx.lineTo(obs.x + obs.w, baseY);
    ctx.lineTo(obs.x, baseY);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
  });

  ctx.fillStyle = '#00f2ff';
  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2;
  ctx.fillRect(player.x, player.y, player.size, player.size);
  ctx.strokeRect(player.x, player.y, player.size, player.size);

  ctx.textAlign = 'left';
  ctx.font = 'bold 16px Segoe UI, sans-serif';
  ctx.fillStyle = '#ffffff';
  ctx.fillText(`SCORE : ${getCurrentScore()}`, 14, 38);

  ctx.fillStyle = '#00ff88';
  ctx.font = 'bold 13px Segoe UI, sans-serif';
  ctx.fillText(`👥 ${totalRunsPlayed}p • ~${getEstimatedOnlinePlayers()} en ligne (estim.)`, 155, 38);

  if (state !== 'JEU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.78)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);
    ctx.textAlign = 'center';
    ctx.font = 'bold 42px Segoe UI, sans-serif';
    ctx.fillStyle = state === 'GAMEOVER' ? '#ff2666' : '#00f2ff';
    ctx.fillText(state === 'GAMEOVER' ? 'CRASH !' : 'CYBER DASH', canvas.width / 2, 200);

    ctx.font = 'bold 18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`RECORD COMPÉTITION : ${bestCompScore}  •  PARTIES : ${totalRunsPlayed}  •  SESSIONS : ${sessionCount}`, canvas.width / 2, 255);

    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('▶ TOUCHE L’ÉCRAN / ESPACE POUR JOUER', canvas.width / 2, 320);
  }
}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}
loop();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=800, scrolling=False)
