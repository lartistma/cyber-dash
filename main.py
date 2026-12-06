import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. CONFIGURATION DE LA PAGE STREAMLIT
# ==============================================================================
st.set_page_config(
    page_title="Cyber Dash - Geometry Spikes",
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
    top: 14px;
    right: 18px;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    z-index: 10;
  }
  .hudBtn {
    background: rgba(31, 20, 71, 0.9);
    color: #00f2ff;
    border: 1.5px solid #00f2ff;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 13px;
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
    <button id="diffBtn" class="hudBtn">🟢 NIVEAU : FACILE</button>
    <button id="shapeBtn" class="hudBtn">🔷 FORME : CARRÉ GD</button>
    <button id="soundBtn" class="hudBtn">🔊 SON : ON</button>
  </div>
  <canvas id="gameCanvas" width="960" height="540"></canvas>
</div>

<script>
// =============================================================================
// A. PARAMÈTRES GLOBAUX & NIVEAUX
// =============================================================================
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const diffBtn = document.getElementById('diffBtn');
const shapeBtn = document.getElementById('shapeBtn');
const soundBtn = document.getElementById('soundBtn');

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

const DIFFICULTIES = [
  { name: 'FACILE',    icon: '🟢', color: '#00ff88', baseSpeed: 6.2,  accel: 0.0014, spawnGap: 410, maxSpikes: 1, shieldRate: 0.18, mult: 1.0 },
  { name: 'MOYEN',     icon: '🟡', color: '#ffd900', baseSpeed: 8.0,  accel: 0.0024, spawnGap: 350, maxSpikes: 2, shieldRate: 0.12, mult: 1.5 },
  { name: 'DIFFICILE', icon: '🔴', color: '#ff2666', baseSpeed: 10.0, accel: 0.0036, spawnGap: 310, maxSpikes: 3, shieldRate: 0.08, mult: 2.0 },
  { name: 'EXTRÊME',   icon: '💀', color: '#ff00ff', baseSpeed: 12.2, accel: 0.0048, spawnGap: 285, maxSpikes: 3, shieldRate: 0.05, mult: 3.0 }
];

const PLAYER_SHAPES = ['CARRÉ GD', 'CERCLE', 'TRIANGLE', 'LOSANGE'];

const THEMES = [
  { bg: '#0d071f', wall: '#1f1447', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.18)' },
  { bg: '#1a0612', wall: '#3b0d26', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.18)' },
  { bg: '#041a14', wall: '#0a382b', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.18)' },
  { bg: '#1a1204', wall: '#3b280a', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.18)' }
];

let diffIndex = 0;
let shapeIndex = 0;
let soundOn = true;
let state = 'MENU';
let records = JSON.parse(localStorage.getItem('cyber_dash_gd_v1') || '{"FACILE":0,"MOYEN":0,"DIFFICILE":0,"EXTRÊME":0}');

let scoreBonus = 0;
let distance = 0;
let speed = 6.2;
let gridX = 0;
let shakeTime = 0;
let isNewRecord = false;
let globalAngle = 0;
let spawnTimer = 0;

const player = {
  x: 135,
  y: FLOOR_Y - 38,
  size: 38,
  inverted: false,
  jumpSpeed: 29,
  hasShield: false,
  trail: []
};

let obstacles = []; // { type: 'SPIKE' | 'BLOCK', x, y, w, h, onTop }
let crystals = [];
let shields = [];
let particles = [];

// =============================================================================
// B. AUDIO SYNTHÉTIQUE
// =============================================================================
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

function playTone(freqStart, freqEnd, duration, type = 'sine', vol = 0.15) {
  if (!soundOn) return;
  if (audioCtx.state === 'suspended') audioCtx.resume();
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freqStart, audioCtx.currentTime);
  osc.frequency.exponentialRampToValueAtTime(freqEnd, audioCtx.currentTime + duration);
  gain.gain.setValueAtTime(vol, audioCtx.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + duration);
  osc.connect(gain);
  gain.connect(audioCtx.destination);
  osc.start();
  osc.stop(audioCtx.currentTime + duration);
}

// =============================================================================
// C. CONTRÔLES BOUTONS & CLAVIER / TACTILE
// =============================================================================
diffBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  diffIndex = (diffIndex + 1) % DIFFICULTIES.length;
  const d = DIFFICULTIES[diffIndex];
  diffBtn.textContent = `${d.icon} NIVEAU : ${d.name}`;
  diffBtn.style.borderColor = d.color;
  diffBtn.style.color = d.color;
  playTone(400 + diffIndex * 140, 600 + diffIndex * 160, 0.1, 'triangle', 0.12);
  if (state === 'JEU') startGame();
});

shapeBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  shapeIndex = (shapeIndex + 1) % PLAYER_SHAPES.length;
  shapeBtn.textContent = `🔷 FORME : ${PLAYER_SHAPES[shapeIndex]}`;
  playTone(520, 780, 0.08, 'sine', 0.1);
});

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊 SON : ON' : '🔇 SON : OFF';
});

canvas.addEventListener('pointerdown', (e) => {
  e.preventDefault();
  flipGravity();
});

window.addEventListener('keydown', (e) => {
  if (e.code === 'Space' || e.code === 'ArrowUp' || e.code === 'ArrowDown') {
    e.preventDefault();
    flipGravity();
  }
});

// =============================================================================
// D. LOGIQUE DE JEU & GÉNÉRATION DES PICS GEOMETRY DASH
// =============================================================================
function getCurrentScore() {
  const diff = DIFFICULTIES[diffIndex];
  return Math.floor((distance + scoreBonus) * diff.mult);
}

function spawnParticles(x, y, color, count = 14) {
  for (let i = 0; i < count; i++) {
    particles.push({
      x, y,
      vx: (Math.random() - 0.65) * 9,
      vy: (Math.random() - 0.5) * 9,
      life: 1.0,
      color,
      size: Math.random() * 5 + 3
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

function flipGravity() {
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }
  if (state === 'JEU') {
    player.inverted = !player.inverted;
    spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#00f2ff', 10);
    playTone(player.inverted ? 350 : 600, player.inverted ? 750 : 280, 0.12, 'sine', 0.12);
  }
}

function spawnWave() {
  const diff = DIFFICULTIES[diffIndex];
  const onTop = Math.random() < 0.5;
  const startX = canvas.width + 50;
  const spikeW = 42;
  const spikeH = 48;

  // Motif aléatoire style Geometry Dash :
  // 0 = Série de pics (1, 2 ou 3 pics côte à côte)
  // 1 = Bloc néon + Pic pointu posé dessus
  // 2 = Double pic décalé (un en bas, puis un en haut juste après)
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
    // Bloc plateforme + pic au bout
    const blockW = 46;
    const blockH = 46;
    const by = onTop ? CEIL_Y : (FLOOR_Y - blockH);
    obstacles.push({ type: 'BLOCK', x: startX, y: by, w: blockW, h: blockH, onTop });

    const sy = onTop ? (CEIL_Y + blockH) : (FLOOR_Y - blockH - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX + 2, y: sy, w: spikeW, h: spikeH, onTop });
    totalWidth = blockW;
  } else {
    // Pic sur un côté puis pic opposé légèrement plus loin
    const sy1 = onTop ? CEIL_Y : (FLOOR_Y - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX, y: sy1, w: spikeW, h: spikeH, onTop });

    if (diffIndex >= 1) {
      const sy2 = !onTop ? CEIL_Y : (FLOOR_Y - spikeH);
      obstacles.push({ type: 'SPIKE', x: startX + 145, y: sy2, w: spikeW, h: spikeH, onTop: !onTop });
      totalWidth = 145 + spikeW;
    }
  }

  // Placement des récompenses à l'opposé du premier pic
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

// Collision précise adaptée à la forme pointue d'un pic Geometry Dash
function hitSpike(px, py, pw, ph, obs) {
  // Zone centrale du pic (beaucoup plus juste qu'un grand rectangle)
  const hitX = obs.x + obs.w * 0.24;
  const hitW = obs.w * 0.52;
  const hitY = obs.onTop ? obs.y : (obs.y + obs.h * 0.22);
  const hitH = obs.h * 0.78;
  return rectsCollide(px + 4, py + 4, pw - 8, ph - 8, hitX, hitY, hitW, hitH);
}

function triggerGameOver(finalScore) {
  const diffName = DIFFICULTIES[diffIndex].name;
  state = 'GAMEOVER';
  shakeTime = 16;
  spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#ff2666', 45);
  playTone(220, 55, 0.45, 'sawtooth', 0.22);

  if (finalScore > (records[diffName] || 0)) {
    records[diffName] = finalScore;
    localStorage.setItem('cyber_dash_gd_v1', JSON.stringify(records));
    isNewRecord = true;
  }
}

function update() {
  const diff = DIFFICULTIES[diffIndex];
  const scrollSpeed = (state === 'JEU') ? speed : 2.8;

  gridX = (gridX - scrollSpeed) % 60;
  globalAngle += 0.08;
  if (shakeTime > 0) shakeTime--;

  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.04;
    if (p.life <= 0) particles.splice(i, 1);
  }

  if (state !== 'JEU') return;

  speed += diff.accel;
  distance += speed * 0.05;
  const totalScore = getCurrentScore();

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
// E. DESSIN DES PICS GEOMETRY DASH & DU JOUEUR
// =============================================================================
function drawGeometrySpike(obs) {
  const cx = obs.x + obs.w / 2;
  const topY = obs.onTop ? (obs.y + obs.h) : obs.y;
  const baseY = obs.onTop ? obs.y : (obs.y + obs.h);

  ctx.save();

  // 1. Corps principal du pic (dégradé noir/rouge néon style GD)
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

  // 2. Facette gauche lumineuse (effet 3D biseauté Geometry Dash)
  ctx.fillStyle = 'rgba(255, 130, 170, 0.25)';
  ctx.beginPath();
  ctx.moveTo(cx, topY);
  ctx.lineTo(cx, baseY);
  ctx.lineTo(obs.
