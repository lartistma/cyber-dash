import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. CONFIGURATION DE LA PAGE STREAMLIT
# ==============================================================================
st.set_page_config(
    page_title="Cyber Dash - Gravity Flip",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Masquage des menus par défaut de Streamlit pour un affichage plein écran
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
    <button id="shapeBtn" class="hudBtn">🔷 FORME : CERCLE</button>
    <button id="soundBtn" class="hudBtn">🔊 SON : ON</button>
  </div>
  <canvas id="gameCanvas" width="960" height="540"></canvas>
</div>

<script>
// =============================================================================
// A. INITIALISATION & PARAMÈTRES GLOBAUX
// =============================================================================
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const diffBtn = document.getElementById('diffBtn');
const shapeBtn = document.getElementById('shapeBtn');
const soundBtn = document.getElementById('soundBtn');

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

// Niveaux de difficulté (vitesse, accélération, espacement, multiplicateur)
const DIFFICULTIES = [
  { name: 'FACILE',    icon: '🟢', color: '#00ff88', baseSpeed: 6.0,  accel: 0.0015, spawnGap: 390, shieldRate: 0.18, doubleChance: 0.00, mult: 1.0 },
  { name: 'MOYEN',     icon: '🟡', color: '#ffd900', baseSpeed: 7.8,  accel: 0.0025, spawnGap: 325, shieldRate: 0.12, doubleChance: 0.15, mult: 1.5 },
  { name: 'DIFFICILE', icon: '🔴', color: '#ff2666', baseSpeed: 9.8,  accel: 0.0038, spawnGap: 275, shieldRate: 0.08, doubleChance: 0.35, mult: 2.0 },
  { name: 'EXTRÊME',   icon: '💀', color: '#ff00ff', baseSpeed: 12.0, accel: 0.0050, spawnGap: 245, shieldRate: 0.05, doubleChance: 0.55, mult: 3.0 }
];

// Formes disponibles pour le joueur
const PLAYER_SHAPES = ['CERCLE', 'TRIANGLE', 'LOSANGE', 'CARRÉ'];

// Palettes visuelles qui changent tous les 500 mètres
const THEMES = [
  { bg: '#0d071f', wall: '#1f1447', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.18)' },
  { bg: '#1a0612', wall: '#3b0d26', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.18)' },
  { bg: '#041a14', wall: '#0a382b', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.18)' },
  { bg: '#1a1204', wall: '#3b280a', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.18)' }
];

// État du jeu
let diffIndex = 0;
let shapeIndex = 0;
let soundOn = true;
let state = 'MENU'; // 'MENU' | 'JEU' | 'GAMEOVER'
let records = JSON.parse(localStorage.getItem('cyber_dash_records_v2') || '{"FACILE":0,"MOYEN":0,"DIFFICILE":0,"EXTRÊME":0}');

let scoreBonus = 0;
let distance = 0;
let speed = 6.0;
let gridX = 0;
let shakeTime = 0;
let isNewRecord = false;
let globalAngle = 0;
let spawnTimer = 0;

const player = {
  x: 130,
  y: FLOOR_Y - 38,
  size: 38,
  inverted: false,
  jumpSpeed: 28,
  hasShield: false,
  trail: []
};

let obstacles = [];
let crystals = [];
let shields = [];
let particles = [];

// =============================================================================
// B. SYSTÈME AUDIO SYNTHÉTIQUE (WEB AUDIO API)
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
// C. CONTRÔLES INTERFACE & CLAVIER / TACTILE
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
// D. LOGIQUE DE JEU & GÉNÉRATION D'OBJETS
// =============================================================================
function getCurrentScore() {
  const diff = DIFFICULTIES[diffIndex];
  return Math.floor((distance + scoreBonus) * diff.mult);
}

function spawnParticles(x, y, color, count = 14) {
  for (let i = 0; i < count; i++) {
    particles.push({
      x,
      y,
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

function createObstacle(xPos, onTop) {
  const shapes = ['TRIANGLE', 'SCIE_CERCLE', 'LOSANGE', 'RECTANGLE'];
  const obsType = shapes[Math.floor(Math.random() * shapes.length)];

  let w, h;
  if (obsType === 'SCIE_CERCLE' || obsType === 'LOSANGE') {
    w = Math.floor(Math.random() * 20) + 46;
    h = w;
  } else if (obsType === 'TRIANGLE') {
    w = Math.floor(Math.random() * 24) + 44;
    h = Math.floor(Math.random() * 32) + 52;
  } else {
    w = Math.floor(Math.random() * 28) + 36;
    h = Math.floor(Math.random() * 48) + 48;
  }

  const y = onTop ? CEIL_Y : (FLOOR_Y - h);
  obstacles.push({ x: xPos, y, w, h, type: obsType, onTop });
  return w;
}

function spawnWave() {
  const diff = DIFFICULTIES[diffIndex];
  const onTop = Math.random() < 0.5;
  const startX = canvas.width + 50;
  const w = createObstacle(startX, onTop);

  if (Math.random() < diff.doubleChance) {
    createObstacle(startX + 145, !onTop);
  } else {
    const itemX = startX + w / 2;
    const itemY = onTop ? (FLOOR_Y - 45) : (CEIL_Y + 25);

    if (!player.hasShield && Math.random() < diff.shieldRate) {
      shields.push({ x: itemX, y: itemY, r: 15 });
    } else if (Math.random() < 0.82) {
      crystals.push({ x: itemX, y: itemY, r: 13 });
    }
  }
}

function rectsCollide(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function triggerGameOver(finalScore) {
  const diffName = DIFFICULTIES[diffIndex].name;
  state = 'GAMEOVER';
  shakeTime = 15;
  spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#ff2666', 40);
  playTone(220, 55, 0.45, 'sawtooth', 0.22);

  if (finalScore > (records[diffName] || 0)) {
    records[diffName] = finalScore;
    localStorage.setItem('cyber_dash_records_v2', JSON.stringify(records));
    isNewRecord = true;
  }
}

function update() {
  const diff = DIFFICULTIES[diffIndex];
  const scrollSpeed = (state === 'JEU') ? speed : 2.8;

  gridX = (gridX - scrollSpeed) % 60;
  globalAngle += 0.08;
  if (shakeTime > 0) shakeTime--;

  // Particules
  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.04;
    if (p.life <= 0) particles.splice(i, 1);
  }

  if (state !== 'JEU') return;

  // Progression vitesse & score
  speed += diff.accel;
  distance += speed * 0.05;
  const totalScore = getCurrentScore();

  // Mouvement vertical du joueur
  const targetY = player.inverted ? CEIL_Y : (FLOOR_Y - player.size);
  if (player.y < targetY) player.y = Math.min(targetY, player.y + player.jumpSpeed);
  else if (player.y > targetY) player.y = Math.max(targetY, player.y - player.jumpSpeed);

  // Traînée lumineuse
  player.trail.push({ x: player.x, y: player.y });
  if (player.trail.length > 10) player.trail.shift();
  player.trail.forEach(t => t.x -= speed * 0.8);

  // Apparition des vagues
  spawnTimer += speed;
  if (spawnTimer > diff.spawnGap) {
    spawnWave();
    spawnTimer = 0;
  }

  // Collisions obstacles
  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i];
    obs.x -= speed;
    const pad = (obs.type === 'TRIANGLE' || obs.type === 'SCIE_CERCLE') ? 9 : 5;

    if (rectsCollide(
      player.x + 5, player.y + 5, player.size - 10, player.size - 10,
      obs.x + pad, obs.y + pad, obs.w - pad * 2, obs.h - pad * 2
    )) {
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

  // Collisions cristaux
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

  // Collisions boucliers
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
// E. FONCTIONS DE DESSIN & RENDU GRAPHIQUE
// =============================================================================
function drawShape(type, x, y, size, color, strokeColor, angle = 0, inverted = false) {
  const cx = x + size / 2;
  const cy = y + size / 2;
  const r = size / 2;

  ctx.save();
  ctx.translate(cx, cy);
  if (angle !== 0) ctx.rotate(angle);

  ctx.fillStyle = color;
  ctx.strokeStyle = strokeColor;
  ctx.lineWidth = 2;

  ctx.beginPath();
  if (type === 'CERCLE') {
    ctx.arc(0, 0, r, 0, Math.PI * 2);
  } else if (type === 'TRIANGLE') {
    const dir = inverted ? 1 : -1;
    ctx.moveTo(0, dir * r);
    ctx.lineTo(r, -dir * r);
    ctx.lineTo(-r, -dir * r);
    ctx.closePath();
  } else if (type === 'LOSANGE') {
    ctx.moveTo(0, -r);
    ctx.lineTo(r, 0);
    ctx.lineTo(0, r);
    ctx.lineTo(-r, 0);
    ctx.closePath();
  } else {
    ctx.rect(-r, -r, size, size);
  }
  ctx.fill();
  if (strokeColor) ctx.stroke();

  // Coeur lumineux
  ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
  ctx.beginPath();
  ctx.arc(0, 0, r * 0.32, 0, Math.PI * 2);
  ctx.fill();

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
  const theme = THEMES[Math.floor(distance / 500) % THEMES.length];
  const currentShape = PLAYER_SHAPES[shapeIndex];

  ctx.save();
  if (shakeTime > 0) {
    ctx.translate((Math.random() - 0.5) * 12, (Math.random() - 0.5) * 12);
  }

  // Arrière-plan & grille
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

  // Plafond & sol néon
  ctx.fillStyle = theme.wall;
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.strokeStyle = theme.neon;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  // Joueur
  if (state === 'JEU') {
    player.trail.forEach((t, idx) => {
      const alpha = (idx / player.trail.length) * 0.35;
      drawShape(currentShape, t.x, t.y, player.size, `rgba(0, 242, 255, ${alpha})`, null, 0, player.inverted);
    });

    const rot = (currentShape === 'CERCLE' || currentShape === 'CARRÉ')
      ? globalAngle * (player.inverted ? -1 : 1)
      : 0;
    drawShape(currentShape, player.x, player.y, player.size, '#00f2ff', '#ffffff', rot, player.inverted);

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
    const cx = obs.x + obs.w / 2;
    const cy = obs.y + obs.h / 2;

    if (obs.type === 'SCIE_CERCLE') {
      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(-globalAngle * 1.6);
      ctx.fillStyle = '#ff2666';
      ctx.beginPath();
      ctx.arc(0, 0, obs.w / 2, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = '#ffb3c6';
      ctx.lineWidth = 2.5;
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-obs.w / 3, 0); ctx.lineTo(obs.w / 3, 0);
      ctx.moveTo(0, -obs.h / 3); ctx.lineTo(0, obs.h / 3);
      ctx.stroke();
      ctx.restore();
    } else if (obs.type === 'TRIANGLE') {
      ctx.fillStyle = '#ff2666';
      ctx.strokeStyle = '#ffb3c6';
      ctx.lineWidth = 2;
      ctx.beginPath();
      if (obs.onTop) {
        ctx.moveTo(obs.x, obs.y);
        ctx.lineTo(obs.x + obs.w, obs.y);
        ctx.lineTo(cx, obs.y + obs.h);
      } else {
        ctx.moveTo(cx, obs.y);
        ctx.lineTo(obs.x + obs.w, obs.y + obs.h);
        ctx.lineTo(obs.x, obs.y + obs.h);
      }
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    } else if (obs.type === 'LOSANGE') {
      drawPolygon(4, cx, cy, obs.w / 2, 0, '#ff2666', '#ffb3c6');
    } else {
      ctx.fillStyle = '#ff2666';
      ctx.fillRect(obs.x, obs.y, obs.w, obs.h);
      ctx.strokeStyle = '#ffb3c6';
      ctx.lineWidth = 1.5;
      ctx.strokeRect(obs.x, obs.y, obs.w, obs.h);
    }
  });

  // Cristaux (hexagones) & Boucliers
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
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.size / 2, 0, Math.PI * 2);
    ctx.fill();
  });
  ctx.globalAlpha = 1.0;

  // HUD & Écrans d'état
  ctx.textAlign = 'center';
  if (state === 'JEU') {
    const totalScore = getCurrentScore();
    ctx.textAlign = 'left';
    ctx.font = 'bold 21px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`SCORE : ${totalScore}`, 24, 40);

    ctx.fillStyle = diff.color;
    ctx.font = 'bold 16px Segoe UI, sans-serif';
    ctx.fillText(`[${diff.name} ×${diff.mult}]`, 185, 39);

    if (player.hasShield) {
      ctx.fillStyle = '#00f2ff';
      ctx.font = 'bold 18px Segoe UI, sans-serif';
      ctx.fillText('🛡️ BOUCLIER', 325, 40);
    }
  } else if (state === 'MENU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.70)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    drawShape(currentShape, canvas.width / 2 - 26, 95, 52, '#00f2ff', '#ffffff', globalAngle, false);

    ctx.font = 'bold 50px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('CYBER DASH', canvas.width / 2, 200);

    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = diff.color;
    ctx.fillText(`MODE : ${diff.icon} ${diff.name} (Points ×${diff.mult})`, canvas.width / 2, 236);

    ctx.font = '18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText('Choisissez votre NIVEAU et votre FORME en haut à droite', canvas.width / 2, 286);
    ctx.fillText('Cliquez ou appuyez sur ESPACE pour inverser la gravité', canvas.width / 2, 316);

    const bestInMode = records[diff.name] || 0;
    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`RECORD (${diff.name}) : ${bestInMode}`, canvas.width / 2, 368);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('▶ CLIQUEZ POUR JOUER', canvas.width / 2, 422);
  } else if (state === 'GAMEOVER') {
    const finalScore = getCurrentScore();
    const bestInMode = records[diff.name] || 0;

    ctx.fillStyle = 'rgba(13, 7, 31, 0.74)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 46px Segoe UI, sans-serif';
    ctx.fillStyle = '#ff2666';
    ctx.fillText('CRASH SYSTÈME', canvas.width / 2, 190);

    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = diff.color;
    ctx.fillText(`Niveau : ${diff.name} (×${diff.mult})`, canvas.width / 2, 226);

    ctx.font = 'bold 26px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score : ${finalScore}`, canvas.width / 2, 272);
    ctx.fillText(`Record (${diff.name}) : ${bestInMode}`, canvas.width / 2, 310);

    if (isNewRecord) {
      ctx.font = 'bold 22px Segoe UI, sans-serif';
      ctx.fillStyle = '#00ff88';
      ctx.fillText('★ NOUVEAU RECORD ! ★', canvas.width / 2, 352);
    }

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('↻ CLIQUEZ POUR RECOMMENCER', canvas.width / 2, 412);
  }

  ctx.restore();
}

// =============================================================================
// F. BOUCLE PRINCIPALE (60 FPS)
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
