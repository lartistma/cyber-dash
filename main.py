import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. CONFIGURATION DE LA PAGE STREAMLIT
# ==============================================================================
st.set_page_config(
    page_title="Cyber Dash - XP & Skins Edition",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {
            padding: 0.75rem 1rem 0rem 1rem;
            max-width: 100%;
        }
        body {
            background-color: #0d071f;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# 2. CODE DU JEU (HTML5 / CSS / JAVASCRIPT)
# ==============================================================================
GAME_HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
  }
  body {
    margin: 0;
    background: #0d071f;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 92vh;
    overflow: hidden;
    font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    color: #ffffff;
  }
  #gameWrapper {
    position: relative;
    width: 100%;
    max-width: 960px;
    aspect-ratio: 16 / 9;
    max-height: 85vh;
    border: 2px solid #8c33ff;
    border-radius: 12px;
    box-shadow: 0 0 28px rgba(140, 51, 255, 0.5);
    overflow: hidden;
    background: #0d071f;
  }
  canvas {
    display: block;
    width: 100%;
    height: 100%;
    cursor: pointer;
  }
  .topControls {
    position: absolute;
    top: 12px;
    right: 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    z-index: 10;
  }
  .hudBtn {
    background: rgba(31, 20, 71, 0.92);
    color: #00f2ff;
    border: 1.5px solid #00f2ff;
    border-radius: 8px;
    padding: 5px 10px;
    font-size: 12.5px;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.15s ease;
  }
  .hudBtn:hover {
    background: #00f2ff;
    color: #0d071f;
  }
</style>
</head>
<body>

<div id="gameWrapper">
  <div class="topControls">
    <button id="diffBtn" class="hudBtn">🟢 NIVEAU 1 : FACILE</button>
    <button id="skinBtn" class="hudBtn">🎨 SKIN : CARRÉ CYBER</button>
    <button id="soundBtn" class="hudBtn">🔊 SON : ON</button>
  </div>
  <canvas id="gameCanvas" width="960" height="540"></canvas>
</div>

<script>
// =============================================================================
// A. PARAMÈTRES GLOBAUX, NIVEAUX & CATALOGUE DE SKINS XP
// =============================================================================
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const diffBtn = document.getElementById('diffBtn');
const skinBtn = document.getElementById('skinBtn');
const soundBtn = document.getElementById('soundBtn');

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

const DIFFICULTIES = [
  { id: 'FACILE',    label: 'NIVEAU 1 : FACILE',    icon: '🟢', color: '#00ff88', baseSpeed: 6.2,  accel: 0.0012, spawnGap: 410, maxSpikes: 1, shieldRate: 0.18, mult: 1.0, goalDist: 400 },
  { id: 'MOYEN',     label: 'NIVEAU 2 : MOYEN',     icon: '🟡', color: '#ffd900', baseSpeed: 8.0,  accel: 0.0020, spawnGap: 350, maxSpikes: 2, shieldRate: 0.12, mult: 1.5, goalDist: 700 },
  { id: 'DIFFICILE', label: 'NIVEAU 3 : DIFFICILE', icon: '🔴', color: '#ff2666', baseSpeed: 10.0, accel: 0.0030, spawnGap: 310, maxSpikes: 3, shieldRate: 0.08, mult: 2.0, goalDist: 1000 },
  { id: 'EXTRÊME',   label: 'NIVEAU 4 : EXTRÊME',   icon: '💀', color: '#ff00ff', baseSpeed: 12.0, accel: 0.0040, spawnGap: 285, maxSpikes: 3, shieldRate: 0.05, mult: 3.0, goalDist: 1400 },
  { id: 'INFINI',    label: 'MODE INFINI',          icon: '♾️', color: '#00f2ff', baseSpeed: 8.5,  accel: 0.0025, spawnGap: 330, maxSpikes: 3, shieldRate: 0.10, mult: 1.5, goalDist: null }
];

// Catalogue des 6 skins débloquables avec l'XP
const SKINS = [
  { id: 'CARRE_CYBER', name: 'CARRÉ CYBER',       xpReq: 0,    color: '#00f2ff', accent: '#ffffff', trail: 'rgba(0, 242, 255, 0.32)' },
  { id: 'ORBE_PLASMA', name: 'ORBE PLASMA',       xpReq: 250,  color: '#00ff88', accent: '#ccffea', trail: 'rgba(0, 255, 136, 0.32)' },
  { id: 'FLECHE_SUP',  name: 'FLÈCHE SUPERSONIC', xpReq: 600,  color: '#ff2666', accent: '#ffd6e2', trail: 'rgba(255, 38, 102, 0.32)' },
  { id: 'SHURIKEN',    name: 'ÉTOILE NINJA',      xpReq: 1200, color: '#b366ff', accent: '#f0e0ff', trail: 'rgba(179, 102, 255, 0.35)' },
  { id: 'COURONNE',    name: 'COURONNE ROYALE',   xpReq: 2200, color: '#ffd900', accent: '#ffffff', trail: 'rgba(255, 217, 0, 0.35)' },
  { id: 'PHENIX',      name: 'PHÉNIX OMEGA',      xpReq: 3500, color: '#ff7700', accent: '#00f2ff', trail: 'rgba(255, 119, 0, 0.38)' }
];

const THEMES = [
  { bg: '#0d071f', wall: '#1f1447', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.18)' },
  { bg: '#1a0612', wall: '#3b0d26', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.18)' },
  { bg: '#041a14', wall: '#0a382b', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.18)' },
  { bg: '#1a1204', wall: '#3b280a', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.18)' }
];

// Sauvegardes locales (XP, Skins, Records, Niveaux gagnés)
let totalXP = parseInt(localStorage.getItem('cyber_dash_xp_v1') || '0', 10);
let skinIndex = parseInt(localStorage.getItem('cyber_dash_selected_skin') || '0', 10);
if (skinIndex >= SKINS.length || totalXP < SKINS[skinIndex].xpReq) skinIndex = 0;

let records = JSON.parse(localStorage.getItem('cyber_dash_gd_v2') || '{}');
let completedLevels = JSON.parse(localStorage.getItem('cyber_dash_wins_v2') || '{}');

let diffIndex = 0;
let soundOn = true;
let state = 'MENU'; // 'MENU' | 'JEU' | 'GAMEOVER' | 'VICTORY'

let scoreBonus = 0;
let distance = 0;
let speed = 6.2;
let gridX = 0;
let shakeTime = 0;
let isNewRecord = false;
let globalAngle = 0;
let spawnTimer = 0;
let lastEarnedXP = 0;
let unlockBannerTimer = 0;
let lastUnlockedSkinName = '';
let finishPortal = null;

const player = {
  x: 135,
  y: FLOOR_Y - 40,
  size: 40,
  inverted: false,
  jumpSpeed: 29,
  hasShield: false,
  trail: []
};

let obstacles = [];
let crystals = [];
let shields = [];
let particles = [];

// =============================================================================
// B. AUDIO SYNTHÉTIQUE
// =============================================================================
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

function playTone(freqStart, freqEnd, duration, type = 'sine', vol = 0.15, delay = 0) {
  if (!soundOn) return;
  if (audioCtx.state === 'suspended') audioCtx.resume();
  const startTime = audioCtx.currentTime + delay;
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freqStart, startTime);
  osc.frequency.exponentialRampToValueAtTime(freqEnd, startTime + duration);
  gain.gain.setValueAtTime(vol, startTime);
  gain.gain.exponentialRampToValueAtTime(0.001, startTime + duration);
  osc.connect(gain);
  gain.connect(audioCtx.destination);
  osc.start(startTime);
  osc.stop(startTime + duration);
}

function playVictoryFanfare() {
  playTone(523.25, 523.25, 0.14, 'triangle', 0.18, 0.00);
  playTone(659.25, 659.25, 0.14, 'triangle', 0.18, 0.12);
  playTone(783.99, 783.99, 0.14, 'triangle', 0.18, 0.24);
  playTone(1046.5, 1046.5, 0.45, 'triangle', 0.22, 0.36);
}

function playUnlockSound() {
  playTone(587.33, 880, 0.15, 'sine', 0.2, 0.0);
  playTone(880, 1174.66, 0.25, 'triangle', 0.22, 0.12);
}

// =============================================================================
// C. GESTION DES XP & BOUTONS HUD
// =============================================================================
function addXP(amount) {
  if (amount <= 0) return;
  const oldXP = totalXP;
  totalXP += amount;
  localStorage.setItem('cyber_dash_xp_v1', totalXP);

  // Vérifie si un nouveau skin vient d'être débloqué
  for (let i = 0; i < SKINS.length; i++) {
    if (oldXP < SKINS[i].xpReq && totalXP >= SKINS[i].xpReq) {
      lastUnlockedSkinName = SKINS[i].name;
      unlockBannerTimer = 210; // ~3.5 secondes
      skinIndex = i; // Équipe automatiquement le nouveau skin
      localStorage.setItem('cyber_dash_selected_skin', skinIndex);
      updateSkinButtonUI();
      playUnlockSound();
    }
  }
}

function getNextLockedSkin() {
  for (let i = 0; i < SKINS.length; i++) {
    if (totalXP < SKINS[i].xpReq) return SKINS[i];
  }
  return null;
}

function updateDiffButtonUI() {
  const d = DIFFICULTIES[diffIndex];
  const star = completedLevels[d.id] ? ' ⭐' : '';
  diffBtn.textContent = `${d.icon} ${d.label}${star}`;
  diffBtn.style.borderColor = d.color;
  diffBtn.style.color = d.color;
}

function updateSkinButtonUI() {
  const s = SKINS[skinIndex];
  const unlocked = totalXP >= s.xpReq;
  if (unlocked) {
    skinBtn.textContent = `🎨 SKIN : ${s.name}`;
    skinBtn.style.borderColor = s.color;
    skinBtn.style.color = s.color;
  } else {
    skinBtn.textContent = `🔒 ${s.name} (${s.xpReq} XP)`;
    skinBtn.style.borderColor = '#888888';
    skinBtn.style.color = '#aaaaaa';
  }
}

updateDiffButtonUI();
updateSkinButtonUI();

diffBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  diffIndex = (diffIndex + 1) % DIFFICULTIES.length;
  updateDiffButtonUI();
  playTone(400 + diffIndex * 120, 600 + diffIndex * 140, 0.1, 'triangle', 0.12);
  if (state === 'JEU' || state === 'VICTORY') startGame();
});

skinBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  skinIndex = (skinIndex + 1) % SKINS.length;
  updateSkinButtonUI();
  if (totalXP >= SKINS[skinIndex].xpReq) {
    localStorage.setItem('cyber_dash_selected_skin', skinIndex);
    playTone(540, 820, 0.08, 'sine', 0.12);
  } else {
    playTone(220, 160, 0.1, 'sawtooth', 0.1);
  }
});

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊 SON : ON' : '🔇 SON : OFF';
});

function getActiveSkin() {
  // Si le joueur prévisualise un skin verrouillé dans le menu, on joue avec le dernier débloqué
  if (totalXP >= SKINS[skinIndex].xpReq) return SKINS[skinIndex];
  for (let i = SKINS.length - 1; i >= 0; i--) {
    if (totalXP >= SKINS[i].xpReq) return SKINS[i];
  }
  return SKINS[0];
}

function handleAction() {
  // Si un skin verrouillé est affiché sur le menu, on revient sur le skin actif au démarrage
  if (totalXP < SKINS[skinIndex].xpReq) {
    for (let i = SKINS.length - 1; i >= 0; i--) {
      if (totalXP >= SKINS[i].xpReq) {
        skinIndex = i;
        updateSkinButtonUI();
        break;
      }
    }
  }

  if (state === 'VICTORY') {
    if (diffIndex < DIFFICULTIES.length - 1) {
      diffIndex++;
      updateDiffButtonUI();
    }
    startGame();
    return;
  }
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }
  if (state === 'JEU') {
    const activeSkin = getActiveSkin();
    player.inverted = !player.inverted;
    spawnParticles(player.x + player.size / 2, player.y + player.size / 2, activeSkin.color, 10);
    playTone(player.inverted ? 350 : 600, player.inverted ? 750 : 280, 0.12, 'sine', 0.12);
  }
}

canvas.addEventListener('pointerdown', (e) => {
  e.preventDefault();
  handleAction();
});

window.addEventListener('keydown', (e) => {
  if (e.code === 'Space' || e.code === 'ArrowUp' || e.code === 'ArrowDown') {
    e.preventDefault();
    handleAction();
  }
});

// =============================================================================
// D. LOGIQUE DE JEU & PORTAIL DE FIN
// =============================================================================
function getCurrentScore() {
  const diff = DIFFICULTIES[diffIndex];
  return Math.floor((distance + scoreBonus) * diff.mult);
}

function getProgressPercent() {
  const diff = DIFFICULTIES[diffIndex];
  if (!diff.goalDist) return null;
  return Math.min(100, Math.floor((distance / diff.goalDist) * 100));
}

function spawnParticles(x, y, color, count = 14) {
  for (let i = 0; i < count; i++) {
    particles.push({
      x, y,
      vx: (Math.random() - 0.5) * 11,
      vy: (Math.random() - 0.5) * 11,
      life: 1.0,
      color,
      size: Math.random() * 6 + 3
    });
  }
}

function startGame() {
  const diff = DIFFICULTIES[diffIndex];
  state = 'JEU';
  scoreBonus = 0;
  distance = 0;
  speed = diff.baseSpeed;
  isNewRecord = false;
  spawnTimer = 0;
  finishPortal = null;
  lastEarnedXP = 0;

  player.inverted = false;
  player.y = FLOOR_Y - player.size;
  player.hasShield = false;
  player.trail = [];

  obstacles = [];
  crystals = [];
  shields = [];
  particles = [];

  playTone(300, 700, 0.18, 'triangle', 0.15);
}

function spawnWave() {
  const diff = DIFFICULTIES[diffIndex];
  if (diff.goalDist && distance >= diff.goalDist - 45) return;

  const onTop = Math.random() < 0.5;
  const startX = canvas.width + 50;
  const spikeW = 42;
  const spikeH = 48;

  const pattern = Math.floor(Math.random() * 3);
  let totalWidth = spikeW;

  if (pattern === 0) {
    const count = Math.floor(Math.random() * diff.maxSpikes) + 1;
    for (let i = 0; i < count; i++) {
      const sx = startX + i * spikeW;
      const sy = onTop ? CEIL_Y : (FLOOR_Y - spikeH);
      obstacles.push({ type: 'SPIKE', x: sx, y: sy, w: spikeW, h: spikeH, onTop });
    }
    totalWidth = count * spikeW;
  } else if (pattern === 1) {
    const blockW = 46;
    const blockH = 46;
    const by = onTop ? CEIL_Y : (FLOOR_Y - blockH);
    obstacles.push({ type: 'BLOCK', x: startX, y: by, w: blockW, h: blockH, onTop });

    const sy = onTop ? (CEIL_Y + blockH) : (FLOOR_Y - blockH - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX + 2, y: sy, w: spikeW, h: spikeH, onTop });
    totalWidth = blockW;
  } else {
    const sy1 = onTop ? CEIL_Y : (FLOOR_Y - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX, y: sy1, w: spikeW, h: spikeH, onTop });

    if (diffIndex >= 1) {
      const sy2 = !onTop ? CEIL_Y : (FLOOR_Y - spikeH);
      obstacles.push({ type: 'SPIKE', x: startX + 145, y: sy2, w: spikeW, h: spikeH, onTop: !onTop });
      totalWidth = 145 + spikeW;
    }
  }

  const itemX = startX + Math.min(totalWidth, 80) / 2;
  const itemY = onTop ? (FLOOR_Y - 42) : (CEIL_Y + 24);

  if (!player.hasShield && Math.random() < diff.shieldRate) {
    shields.push({ x: itemX, y: itemY, r: 15 });
  } else if (Math.random() < 0.8) {
    crystals.push({ x: itemX, y: itemY, r: 13 });
  }
}

function rectsCollide(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function hitSpike(px, py, pw, ph, obs) {
  const hitX = obs.x + obs.w * 0.24;
  const hitW = obs.w * 0.52;
  const hitY = obs.onTop ? obs.y : (obs.y + obs.h * 0.22);
  const hitH = obs.h * 0.78;
  return rectsCollide(px + 4, py + 4, pw - 8, ph - 8, hitX, hitY, hitW, hitH);
}

function saveRecordIfBest(finalScore) {
  const diffId = DIFFICULTIES[diffIndex].id;
  if (finalScore > (records[diffId] || 0)) {
    records[diffId] = finalScore;
    localStorage.setItem('cyber_dash_gd_v2', JSON.stringify(records));
    isNewRecord = true;
  }
}

function triggerGameOver(finalScore) {
  state = 'GAMEOVER';
  shakeTime = 16;
  spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#ff2666', 45);
  playTone(220, 55, 0.45, 'sawtooth', 0.22);
  saveRecordIfBest(finalScore);

  // Attribution de l'XP (50% du score en cas de crash)
  lastEarnedXP = Math.max(10, Math.floor(finalScore * 0.5));
  addXP(lastEarnedXP);
}

function triggerVictory(finalScore) {
  const diff = DIFFICULTIES[diffIndex];
  state = 'VICTORY';
  scoreBonus += 250;
  const finalTotal = getCurrentScore();

  completedLevels[diff.id] = true;
  localStorage.setItem('cyber_dash_wins_v2', JSON.stringify(completedLevels));
  updateDiffButtonUI();

  saveRecordIfBest(finalTotal);
  playVictoryFanfare();

  // Attribution complète de l'XP + bonus victoire
  lastEarnedXP = finalTotal + 150;
  addXP(lastEarnedXP);

  for (let k = 0; k < 5; k++) {
    const colors = ['#00ff88', '#00f2ff', '#ffd900', '#ff2666', '#b366ff'];
    spawnParticles(
      200 + Math.random() * 560,
      120 + Math.random() * 260,
      colors[k % colors.length],
      28
    );
  }
}

function update() {
  const diff = DIFFICULTIES[diffIndex];
  const scrollSpeed = (state === 'JEU') ? speed : 2.5;

  gridX = (gridX - scrollSpeed) % 60;
  globalAngle += 0.09;
  if (shakeTime > 0) shakeTime--;
  if (unlockBannerTimer > 0) unlockBannerTimer--;

  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.03;
    if (p.life <= 0) particles.splice(i, 1);
  }

  if (state !== 'JEU') return;

  speed += diff.accel;
  distance += speed * 0.05;
  const totalScore = getCurrentScore();

  if (diff.goalDist && !finishPortal && distance >= diff.goalDist - 35) {
    finishPortal = { x: canvas.width + 60, w: 64 };
  }

  if (finishPortal) {
    finishPortal.x -= speed;
    if (player.x + player.size >= finishPortal.x + 15) {
      triggerVictory(totalScore);
      return;
    }
  }

  const targetY = player.inverted ? CEIL_Y : (FLOOR_Y - player.size);
  if (player.y < targetY) player.y = Math.min(targetY, player.y + player.jumpSpeed);
  else if (player.y > targetY) player.y = Math.max(targetY, player.y - player.jumpSpeed);

  player.trail.push({ x: player.x, y: player.y });
  if (player.trail.length > 10) player.trail.shift();
  player.trail.forEach(t => t.x -= speed * 0.8);

  spawnTimer += speed;
  if (spawnTimer > diff.spawnGap) {
    spawnWave();
    spawnTimer = 0;
  }

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i];
    obs.x -= speed;

    const collided = (obs.type === 'SPIKE')
      ? hitSpike(player.x, player.y, player.size, player.size, obs)
      : rectsCollide(player.x + 4, player.y + 4, player.size - 8, player.size - 8, obs.x + 3, obs.y + 3, obs.w - 6, obs.h - 6);

    if (collided) {
      if (player.hasShield) {
        player.hasShield = false;
        shakeTime = 8;
        spawnParticles(obs.x + obs.w / 2, obs.y + obs.h / 2, '#00f2ff', 25);
        playTone(500, 150, 0.25, 'square', 0.18);
        obstacles.splice(i, 1);
        continue;
      } else {
        triggerGameOver(totalScore);
        break;
      }
    }
    if (obs.x + obs.w < 0) obstacles.splice(i, 1);
  }

  for (let i = crystals.length - 1; i >= 0; i--) {
    const c = crystals[i];
    c.x -= speed;
    if (rectsCollide(player.x, player.y, player.size, player.size, c.x - c.r, c.y - c.r, c.r * 2, c.r * 2)) {
      scoreBonus += 25;
      spawnParticles(c.x, c.y, '#ffd900', 16);
      playTone(650, 1200, 0.12, 'sine', 0.14);
      crystals.splice(i, 1);
    } else if (c.x + c.r < 0) {
      crystals.splice(i, 1);
    }
  }

  for (let i = shields.length - 1; i >= 0; i--) {
    const s = shields[i];
    s.x -= speed;
    if (rectsCollide(player.x, player.y, player.size, player.size, s.x - s.r, s.y - s.r, s.r * 2, s.r * 2)) {
      player.hasShield = true;
      spawnParticles(s.x, s.y, '#00f2ff', 20);
      playTone(400, 950, 0.22, 'triangle', 0.16);
      shields.splice(i, 1);
    } else if (s.x + s.r < 0) {
      shields.splice(i, 1);
    }
  }
}

// =============================================================================
// E. RENDU GRAPHIQUE DES 6 SKINS STYLÉS & DU DÉCOR
// =============================================================================
function drawStyledSkin(skin, x, y, size, inverted = false, isLockedPreview = false) {
  const cx = x + size / 2;
  const cy = y + size / 2;
  const r = size / 2;

  ctx.save();
  ctx.translate(cx, cy);
  if (isLockedPreview) ctx.globalAlpha = 0.45;

  // Aura néon derrière le skin
  ctx.shadowBlur = 14;
  ctx.shadowColor = skin.color;

  if (skin.id === 'CARRE_CYBER') {
    // 1. Carré Cyber Geometry Dash
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.fillRect(-r, -r, size, size);
    ctx.strokeRect(-r, -r, size, size);

    ctx.shadowBlur = 0;
    ctx.fillStyle = '#0d071f';
    ctx.fillRect(-r * 0.55, -r * 0.45, r * 0.35, r * 0.35);
    ctx.fillRect(r * 0.2, -r * 0.45, r * 0.35, r * 0.35);
    ctx.fillRect(-r * 0.55, r * 0.2, r * 1.1, r * 0.28);

  } else if (skin.id === 'ORBE_PLASMA') {
    // 2. Orbe Plasma avec anneau orbital tournant
    ctx.fillStyle = skin.color;
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.72, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.32, 0, Math.PI * 2);
    ctx.fill();

    ctx.rotate(globalAngle * 1.4);
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.ellipse(0, 0, r * 1.05, r * 0.42, 0, 0, Math.PI * 2);
    ctx.stroke();

  } else if (skin.id === 'FLECHE_SUP') {
    // 3. Vaisseau Flèche Supersonique orienté vers l'avant
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(r * 1.05, 0);
    ctx.lineTo(-r * 0.9, -r * 0.85);
    ctx.lineTo(-r * 0.45, 0);
    ctx.lineTo(-r * 0.9, r * 0.85);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Cockpit lumineux
    ctx.fillStyle = '#00f2ff';
    ctx.beginPath();
    ctx.moveTo(r * 0.35, 0);
    ctx.lineTo(-r * 0.25, -r * 0.3);
    ctx.lineTo(-r * 0.25, r * 0.3);
    ctx.closePath();
    ctx.fill();

  } else if (skin.id === 'SHURIKEN') {
    // 4. Étoile Ninja 8 branches rotative
    ctx.rotate(globalAngle * (inverted ? -1.8 : 1.8));
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2;
    ctx.beginPath();
    const spikes = 8;
    for (let i = 0; i < spikes * 2; i++) {
      const rad = (i % 2 === 0) ? r * 1.05 : r * 0.45;
      const a = (i * Math.PI) / spikes;
      const px = Math.cos(a) * rad;
      const py = Math.sin(a) * rad;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#0d071f';
    ctx.beginPath();
    ctx.arc(0, 0, r * 0.24, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'COURONNE') {
    // 5. Couronne Royale Dorée avec rubis & saphirs
    if (inverted) ctx.scale(1, -1);
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(-r * 0.95, r * 0.75);
    ctx.lineTo(-r * 0.95, -r * 0.55);
    ctx.lineTo(-r * 0.45, r * 0.05);
    ctx.lineTo(0, -r * 0.85);
    ctx.lineTo(r * 0.45, r * 0.05);
    ctx.lineTo(r * 0.95, -r * 0.55);
    ctx.lineTo(r * 0.95, r * 0.75);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Gemmes sur la couronne
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#ff2666';
    ctx.beginPath(); ctx.arc(0, r * 0.32, r * 0.18, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#00f2ff';
    ctx.beginPath(); ctx.arc(-r * 0.55, r * 0.38, r * 0.13, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(r * 0.55, r * 0.38, r * 0.13, 0, Math.PI * 2); ctx.fill();

  } else if (skin.id === 'PHENIX') {
    // 6. Phénix Omega Légendaire (ailes flamboyantes + coeur cyan)
    const flap = Math.sin(globalAngle * 2.2) * 0.18;
    ctx.fillStyle = '#ff2666';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2;

    // Ailes déployées
    ctx.beginPath();
    ctx.moveTo(0, -r * 0.2);
    ctx.lineTo(-r * 1.15, -r * (0.95 + flap));
    ctx.lineTo(-r * 0.65, r * 0.25);
    ctx.lineTo(-r * 1.0, r * 0.85);
    ctx.lineTo(0, r * 0.45);
    ctx.lineTo(r * 1.0, r * 0.85);
    ctx.lineTo(r * 0.65, r * 0.25);
    ctx.lineTo(r * 1.15, -r * (0.95 + flap));
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    // Noyau énergétique cyan
    ctx.fillStyle = '#00f2ff';
    ctx.beginPath();
    ctx.moveTo(0, -r * 0.75);
    ctx.lineTo(r * 0.42, 0);
    ctx.lineTo(0, r * 0.75);
    ctx.lineTo(-r * 0.42, 0);
    ctx.closePath();
    ctx.fill();
  }

  ctx.restore();
}

function drawFinishPortal(portal) {
  const x = portal.x;
  const w = portal.w;
  const h = FLOOR_Y - CEIL_Y;

  ctx.save();
  const grad = ctx.createLinearGradient(x, CEIL_Y, x + w, CEIL_Y);
  grad.addColorStop(0, 'rgba(0, 255, 136, 0.15)');
  grad.addColorStop(0.5, 'rgba(0, 255, 136, 0.75)');
  grad.addColorStop(1, 'rgba(0, 242, 255, 0.2)');

  ctx.fillStyle = grad;
  ctx.fillRect(x, CEIL_Y, w, h);

  ctx.strokeStyle = '#00ff88';
  ctx.lineWidth = 4;
  ctx.strokeRect(x + 8, CEIL_Y + 4, w - 16, h - 8);

  const sq = 16;
  for (let row = 0; row < Math.floor(h / sq); row++) {
    ctx.fillStyle = (row % 2 === 0) ? '#ffffff' : '#00ff88';
    ctx.fillRect(x + w / 2 - 8, CEIL_Y + row * sq, 8, sq);
    ctx.fillStyle = (row % 2 === 0) ? '#00ff88' : '#ffffff';
    ctx.fillRect(x + w / 2, CEIL_Y + row * sq, 8, sq);
  }

  ctx.translate(x - 14, CEIL_Y + h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.font = 'bold 18px Segoe UI, sans-serif';
  ctx.fillStyle = '#00ff88';
  ctx.textAlign = 'center';
  ctx.fillText('ARRIVÉE 100%', 0, 0);
  ctx.restore();
}

function drawGeometrySpike(obs) {
  const cx = obs.x + obs.w / 2;
  const topY = obs.onTop ? (obs.y + obs.h) : obs.y;
  const baseY = obs.onTop ? obs.y : (obs.y + obs.h);

  ctx.save();
  const grad = ctx.createLinearGradient(obs.x, baseY, obs.x, topY);
  grad.addColorStop(0, '#14051a');
  grad.addColorStop(0.65, '#8a0e37');
  grad.addColorStop(1, '#ff2666');

  ctx.fillStyle = grad;
  ctx.beginPath();
  ctx.moveTo(cx, topY);
  ctx.lineTo(obs.x + obs.w, baseY);
  ctx.lineTo(obs.x, baseY);
  ctx.closePath();
  ctx.fill();

  ctx.fillStyle = 'rgba(255, 130, 170, 0.25)';
  ctx.beginPath();
  ctx.moveTo(cx, topY);
  ctx.lineTo(cx, baseY);
  ctx.lineTo(obs.x, baseY);
  ctx.closePath();
  ctx.fill();

  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(cx, topY);
  ctx.lineTo(obs.x + obs.w, baseY);
  ctx.lineTo(obs.x, baseY);
  ctx.closePath();
  ctx.stroke();
  ctx.restore();
}

function drawGeometryBlock(obs) {
  ctx.save();
  ctx.fillStyle = '#140826';
  ctx.fillRect(obs.x, obs.y, obs.w, obs.h);
  ctx.strokeStyle = '#ff2666';
  ctx.lineWidth = 2.5;
  ctx.strokeRect(obs.x + 1, obs.y + 1, obs.w - 2, obs.h - 2);
  ctx.strokeStyle = 'rgba(255, 38, 102, 0.45)';
  ctx.lineWidth = 1.5;
  ctx.strokeRect(obs.x + 8, obs.y + 8, obs.w - 16, obs.h - 16);
  ctx.restore();
}

function drawPolygon(sides, cx, cy, radius, rotation, fill, stroke) {
  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(rotation);
  ctx.beginPath();
  for (let i = 0; i < sides; i++) {
    const a = (i * 2 * Math.PI) / sides;
    const px = Math.cos(a) * radius;
    const py = Math.sin(a) * radius;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = 2;
    ctx.stroke();
  }
  ctx.restore();
}

function draw() {
  const diff = DIFFICULTIES[diffIndex];
  const theme = THEMES[diffIndex % THEMES.length];
  const previewSkin = SKINS[skinIndex];
  const activeSkin = getActiveSkin();

  ctx.save();
  if (shakeTime > 0) {
    ctx.translate((Math.random() - 0.5) * 12, (Math.random() - 0.5) * 12);
  }

  // Fond & Grille
  ctx.fillStyle = theme.bg;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  ctx.strokeStyle = theme.grid;
  ctx.lineWidth = 1;
  for (let gx = gridX; gx < canvas.width; gx += 60) {
    ctx.beginPath();
    ctx.moveTo(gx, CEIL_Y);
    ctx.lineTo(gx, FLOOR_Y);
    ctx.stroke();
  }

  // Sol & Plafond
  ctx.fillStyle = theme.wall;
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.strokeStyle = theme.neon;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  if (finishPortal) drawFinishPortal(finishPortal);

  // Joueur en course
  if (state === 'JEU' || state === 'VICTORY') {
    player.trail.forEach((t, idx) => {
      const alpha = (idx / player.trail.length) * 0.35;
      ctx.fillStyle = activeSkin.trail;
      ctx.globalAlpha = alpha;
      ctx.beginPath();
      ctx.arc(t.x + player.size / 2, t.y + player.size / 2, player.size * 0.42, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.globalAlpha = 1.0;

    drawStyledSkin(activeSkin, player.x, player.y, player.size, player.inverted, false);

    if (player.hasShield) {
      ctx.strokeStyle = '#00f2ff';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(player.x + player.size / 2, player.y + player.size / 2, player.size * 0.78, 0, Math.PI * 2);
      ctx.stroke();
    }
  }

  // Obstacles
  obstacles.forEach(obs => {
    if (obs.type === 'SPIKE') drawGeometrySpike(obs);
    else drawGeometryBlock(obs);
  });

  // Cristaux & Boucliers
  crystals.forEach(c => drawPolygon(6, c.x, c.y, c.r, globalAngle, '#ffd900', '#ffffff'));

  shields.forEach(s => {
    ctx.strokeStyle = '#00f2ff';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = 'rgba(0, 242, 255, 0.35)';
    ctx.fill();
  });

  // Particules
  particles.forEach(p => {
    ctx.globalAlpha = Math.max(0, p.life);
    ctx.fillStyle = p.color;
    ctx.fillRect(p.x, p.y, p.size, p.size);
  });
  ctx.globalAlpha = 1.0;

  // Bannière de déblocage de skin
  if (unlockBannerTimer > 0) {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.92)';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2.5;
    ctx.fillRect(canvas.width / 2 - 220, FLOOR_Y + 10, 440, 44);
    ctx.strokeRect(canvas.width / 2 - 220, FLOOR_Y + 10, 440, 44);

    ctx.textAlign = 'center';
    ctx.font = 'bold 18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`🔓 NOUVEAU SKIN DÉBLOQUÉ : ${lastUnlockedSkinName} !`, canvas.width / 2, FLOOR_Y + 38);
  }

  // HUD & Écrans
  ctx.textAlign = 'center';
  if (state === 'JEU') {
    const totalScore = getCurrentScore();
    const pct = getProgressPercent();

    ctx.textAlign = 'left';
    ctx.font = 'bold 19px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`SCORE : ${totalScore}`, 20, 38);

    ctx.fillStyle = '#ffd900';
    ctx.font = 'bold 15px Segoe UI, sans-serif';
    ctx.fillText(`⚡ ${totalXP} XP`, 165, 38);

    if (pct !== null) {
      const barW = 200;
      const barH = 13;
      const barX = 270;
      const barY = 26;

      ctx.fillStyle = 'rgba(0, 0, 0, 0.55)';
      ctx.fillRect(barX, barY, barW, barH);
      ctx.strokeStyle = diff.color;
      ctx.lineWidth = 1.5;
      ctx.strokeRect(barX, barY, barW, barH);

      ctx.fillStyle = diff.color;
      ctx.fillRect(barX + 2, barY + 2, (barW - 4) * (pct / 100), barH - 4);

      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 14px Segoe UI, sans-serif';
      ctx.fillText(`${pct}%`, barX + barW + 8, 37);
    }
  } else if (state === 'MENU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.74)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    // Barre XP globale en haut à gauche du menu
    ctx.textAlign = 'left';
    ctx.font = 'bold 18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`⚡ XP TOTAL : ${totalXP} XP`, 22, 38);

    const isUnlocked = totalXP >= previewSkin.xpReq;
    drawStyledSkin(previewSkin, canvas.width / 2 - 28, 92, 56, false, !isUnlocked);

    ctx.textAlign = 'center';
    ctx.font = 'bold 15px Segoe UI, sans-serif';
    ctx.fillStyle = isUnlocked ? previewSkin.color : '#ff7777';
    const skinStatus = isUnlocked
      ? `SKIN : ${previewSkin.name} (DÉBLOQUÉ)`
      : `🔒 ${previewSkin.name} — Requis : ${previewSkin.xpReq} XP (Manque ${previewSkin.xpReq - totalXP} XP)`;
    ctx.fillText(skinStatus, canvas.width / 2, 172);

    ctx.font = 'bold 48px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('CYBER DASH', canvas.width / 2, 224);

    const goalText = diff.goalDist ? `Objectif : ${diff.goalDist} m` : 'Survie illimitée';
    ctx.font = 'bold 19px Segoe UI, sans-serif';
    ctx.fillStyle = diff.color;
    ctx.fillText(`${diff.icon} ${diff.label} — ${goalText}`, canvas.width / 2, 258);

    const nextSkin = getNextLockedSkin();
    ctx.font = '16px Segoe UI, sans-serif';
    ctx.fillStyle = '#d0c4ff';
    if (nextSkin) {
      ctx.fillText(`Prochain skin à débloquer : ${nextSkin.name} à ${nextSkin.xpReq} XP`, canvas.width / 2, 296);
    } else {
      ctx.fillText('🏆 Tous les skins légendaires sont débloqués !', canvas.width / 2, 296);
    }

    const bestInMode = records[diff.id] || 0;
    const statusBadge = completedLevels[diff.id] ? '⭐ TERMINÉ' : 'NON TERMINÉ';
    ctx.font = 'bold 19px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`RECORD : ${bestInMode}  •  STATUT : ${statusBadge}`, canvas.width / 2, 344);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('▶ CLIQUEZ POUR COMMENCER', canvas.width / 2, 412);

  } else if (state === 'GAMEOVER') {
    const finalScore = getCurrentScore();
    const bestInMode = records[diff.id] || 0;
    const pct = getProgressPercent();

    ctx.fillStyle = 'rgba(13, 7, 31, 0.78)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 44px Segoe UI, sans-serif';
    ctx.fillStyle = '#ff2666';
    ctx.fillText('CRASH SUR UN PIC !', canvas.width / 2, 175);

    if (pct !== null) {
      ctx.font = 'bold 22px Segoe UI, sans-serif';
      ctx.fillStyle = diff.color;
      ctx.fillText(`Progression : ${pct}%`, canvas.width / 2, 215);
    }

    ctx.font = 'bold 24px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score : ${finalScore}   |   Record : ${bestInMode}`, canvas.width / 2, 260);

    ctx.font = 'bold 21px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`⚡ +${lastEarnedXP} XP gagnés (Total : ${totalXP} XP)`, canvas.width / 2, 302);

    if (isNewRecord) {
      ctx.font = 'bold 20px Segoe UI, sans-serif';
      ctx.fillStyle = '#00ff88';
      ctx.fillText('★ NOUVEAU RECORD ! ★', canvas.width / 2, 340);
    }

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('↻ CLIQUEZ POUR RÉESSAYER', canvas.width / 2, 408);

  } else if (state === 'VICTORY') {
    const finalScore = getCurrentScore();
    const bestInMode = records[diff.id] || 0;

    ctx.fillStyle = 'rgba(4, 26, 20, 0.80)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 46px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('🏆 NIVEAU TERMINÉ ! 100%', canvas.width / 2, 172);

    ctx.font = 'bold 21px Segoe UI, sans-serif';
    ctx.fillStyle = diff.color;
    ctx.fillText(`${diff.label} COMPLÉTÉ (+250 pts bonus)`, canvas.width / 2, 214);

    ctx.font = 'bold 24px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score Final : ${finalScore}   |   Record : ${bestInMode}`, canvas.width / 2, 260);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`⚡ +${lastEarnedXP} XP GAGNÉS ! (Total : ${totalXP} XP)`, canvas.width / 2, 304);

    const nextLabel = (diffIndex < DIFFICULTIES.length - 1)
      ? `▶ CLIQUEZ POUR PASSER AU ${DIFFICULTIES[diffIndex + 1].label}`
      : '▶ CLIQUEZ POUR JOUER EN MODE INFINI';

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText(nextLabel, canvas.width / 2, 408);
  }

  ctx.restore();
}

// =============================================================================
// F. BOUCLE PRINCIPALE
// =============================================================================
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

# ==============================================================================
# 3. AFFICHAGE DU COMPOSANT DANS STREAMLIT
# ==============================================================================
components.html(GAME_HTML, height=620, scrolling=False)
