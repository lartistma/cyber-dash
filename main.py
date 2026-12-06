import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cyber Dash - Gravity Flip",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {
            padding-top: 1rem;
            padding-bottom: 0rem;
            padding-left: 1rem;
            padding-right: 1rem;
            max-width: 100%;
        }
        body { background-color: #0d071f; }
    </style>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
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
    color: white;
  }
  #gameWrapper {
    position: relative;
    width: 100%;
    max-width: 960px;
    aspect-ratio: 16 / 9;
    max-height: 85vh;
    border: 2px solid #8c33ff;
    border-radius: 12px;
    box-shadow: 0 0 25px rgba(140, 51, 255, 0.45);
    overflow: hidden;
    background: #0d071f;
  }
  canvas {
    display: block;
    width: 100%;
    height: 100%;
    cursor: pointer;
  }
  #soundBtn {
    position: absolute;
    top: 14px;
    right: 18px;
    background: rgba(31, 20, 71, 0.85);
    color: #00f2ff;
    border: 1.5px solid #00f2ff;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 14px;
    font-weight: bold;
    cursor: pointer;
    z-index: 10;
  }
  #soundBtn:hover { background: #00f2ff; color: #0d071f; }
</style>
</head>
<body>

<div id="gameWrapper">
  <button id="soundBtn">🔊 SON : ON</button>
  <canvas id="gameCanvas" width="960" height="540"></canvas>
</div>

<script>
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const soundBtn = document.getElementById('soundBtn');

let soundOn = true;
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊 SON : ON' : '🔇 SON : OFF';
});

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

const THEMES = [
  { bg: '#0d071f', wall: '#1f1447', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.18)' },
  { bg: '#1a0612', wall: '#3b0d26', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.18)' },
  { bg: '#041a14', wall: '#0a382b', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.18)' },
  { bg: '#1a1204', wall: '#3b280a', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.18)' }
];

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

let state = 'MENU';
let record = parseInt(localStorage.getItem('cyber_dash_record') || '0', 10);
let scoreBonus = 0;
let distance = 0;
let speed = 7.5;
let gridX = 0;
let shakeTime = 0;
let isNewRecord = false;

const player = {
  x: 130,
  y: FLOOR_Y - 36,
  size: 36,
  inverted: false,
  jumpSpeed: 26,
  hasShield: false,
  trail: []
};

let obstacles = [];
let crystals = [];
let shields = [];
let particles = [];
let spawnTimer = 0;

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
  state = 'JEU';
  scoreBonus = 0;
  distance = 0;
  speed = 7.5;
  isNewRecord = false;
  player.inverted = false;
  player.y = FLOOR_Y - player.size;
  player.hasShield = false;
  player.trail = [];
  obstacles = [];
  crystals = [];
  shields = [];
  particles = [];
  spawnTimer = 0;
  playTone(300, 700, 0.18, 'triangle', 0.15);
}

function flipGravity() {
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }
  if (state === 'JEU') {
    player.inverted = !player.inverted;
    spawnParticles(player.x + 18, player.y + 18, '#00f2ff', 10);
    playTone(player.inverted ? 350 : 600, player.inverted ? 750 : 280, 0.12, 'sine', 0.12);
  }
}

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

function spawnWave() {
  const onTop = Math.random() < 0.5;
  const w = Math.floor(Math.random() * 35) + 38;
  const h = Math.floor(Math.random() * 55) + 48;
  const y = onTop ? CEIL_Y : (FLOOR_Y - h);
  obstacles.push({ x: canvas.width + 50, y, w, h });

  const itemX = canvas.width + 50 + w / 2;
  const itemY = onTop ? (FLOOR_Y - 45) : (CEIL_Y + 22);

  if (!player.hasShield && Math.random() < 0.12) {
    shields.push({ x: itemX, y: itemY, r: 14 });
  } else if (Math.random() < 0.8) {
    crystals.push({ x: itemX, y: itemY, r: 12 });
  }
}

function rectsCollide(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function triggerGameOver(finalScore) {
  state = 'GAMEOVER';
  shakeTime = 15;
  spawnParticles(player.x + 18, player.y + 18, '#ff2666', 40);
  playTone(220, 55, 0.45, 'sawtooth', 0.22);
  if (finalScore > record) {
    record = finalScore;
    localStorage.setItem('cyber_dash_record', record);
    isNewRecord = true;
  }
}

function update() {
  const scrollSpeed = (state === 'JEU') ? speed : 2.8;
  gridX = (gridX - scrollSpeed) % 60;
  if (shakeTime > 0) shakeTime--;

  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.04;
    if (p.life <= 0) particles.splice(i, 1);
  }

  if (state === 'JEU') {
    speed += 0.0025;
    distance += speed * 0.05;
    const totalScore = Math.floor(distance) + scoreBonus;

    const targetY = player.inverted ? CEIL_Y : (FLOOR_Y - player.size);
    if (player.y < targetY) player.y = Math.min(targetY, player.y + player.jumpSpeed);
    else if (player.y > targetY) player.y = Math.max(targetY, player.y - player.jumpSpeed);

    player.trail.push({ x: player.x, y: player.y });
    if (player.trail.length > 12) player.trail.shift();
    player.trail.forEach(t => t.x -= speed * 0.8);

    spawnTimer += speed;
    if (spawnTimer > 330) {
      spawnWave();
      spawnTimer = 0;
    }

    for (let i = obstacles.length - 1; i >= 0; i--) {
      const obs = obstacles[i];
      obs.x -= speed;
      if (rectsCollide(player.x + 4, player.y + 4, player.size - 8, player.size - 8, obs.x, obs.y, obs.w, obs.h)) {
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
}

function draw() {
  const themeIdx = Math.floor(distance / 500) % THEMES.length;
  const theme = THEMES[themeIdx];

  ctx.save();
  if (shakeTime > 0) {
    const dx = (Math.random() - 0.5) * 12;
    const dy = (Math.random() - 0.5) * 12;
    ctx.translate(dx, dy);
  }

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

  ctx.fillStyle = theme.wall;
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.strokeStyle = theme.neon;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  if (state === 'JEU') {
    player.trail.forEach((t, idx) => {
      const alpha = (idx / player.trail.length) * 0.4;
      ctx.fillStyle = `rgba(0, 242, 255, ${alpha})`;
      ctx.fillRect(t.x, t.y, player.size, player.size);
    });

    ctx.fillStyle = '#00f2ff';
    ctx.fillRect(player.x, player.y, player.size, player.size);
    ctx.fillStyle = 'rgba(255,255,255,0.9)';
    ctx.fillRect(player.x + 10, player.y + 10, player.size - 20, player.size - 20);

    if (player.hasShield) {
      ctx.strokeStyle = '#00f2ff';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(player.x + player.size / 2, player.y + player.size / 2, player.size * 0.8, 0, Math.PI * 2);
      ctx.stroke();
    }
  }

  obstacles.forEach(obs => {
    ctx.fillStyle = '#ff2666';
    ctx.fillRect(obs.x, obs.y, obs.w, obs.h);
    ctx.strokeStyle = '#ffb3c6';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(obs.x, obs.y, obs.w, obs.h);
  });

  crystals.forEach(c => {
    ctx.fillStyle = '#ffd900';
    ctx.beginPath();
    ctx.arc(c.x, c.y, c.r, 0, Math.PI * 2);
    ctx.fill();
  });

  shields.forEach(s => {
    ctx.strokeStyle = '#00f2ff';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.stroke();
    ctx.fillStyle = 'rgba(0, 242, 255, 0.35)';
    ctx.fill();
  });

  particles.forEach(p => {
    ctx.globalAlpha = Math.max(0, p.life);
    ctx.fillStyle = p.color;
    ctx.fillRect(p.x, p.y, p.size, p.size);
  });
  ctx.globalAlpha = 1.0;

  ctx.textAlign = 'center';
  if (state === 'JEU') {
    const totalScore = Math.floor(distance) + scoreBonus;
    ctx.textAlign = 'left';
    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`SCORE : ${totalScore}`, 24, 40);
    if (player.hasShield) {
      ctx.fillStyle = '#00f2ff';
      ctx.fillText('🛡️ BOUCLIER ACTIF', 210, 40);
    }
  } else if (state === 'MENU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.65)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 52px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('CYBER DASH', canvas.width / 2, 195);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#b366ff';
    ctx.fillText('GRAVITY FLIP — WEB EDITION', canvas.width / 2, 232);

    ctx.font = '18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText('Cliquez ou appuyez sur ESPACE pour inverser la gravité', canvas.width / 2, 290);
    ctx.fillText('Évitez les lasers rouges ■ • Collectez l’énergie jaune ● et les boucliers ⭕', canvas.width / 2, 322);

    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`MEILLEUR RECORD : ${record} m`, canvas.width / 2, 375);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('▶ CLIQUEZ POUR JOUER', canvas.width / 2, 425);
  } else if (state === 'GAMEOVER') {
    const finalScore = Math.floor(distance) + scoreBonus;
    ctx.fillStyle = 'rgba(13, 7, 31, 0.72)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 48px Segoe UI, sans-serif';
    ctx.fillStyle = '#ff2666';
    ctx.fillText('CRASH SYSTÈME', canvas.width / 2, 200);

    ctx.font = 'bold 26px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score : ${finalScore}`, canvas.width / 2, 260);
    ctx.fillText(`Record : ${record}`, canvas.width / 2, 300);

    if (isNewRecord) {
      ctx.font = 'bold 22px Segoe UI, sans-serif';
      ctx.fillStyle = '#00ff88';
      ctx.fillText('★ NOUVEAU RECORD ! ★', canvas.width / 2, 345);
    }

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('↻ CLIQUEZ POUR RECOMMENCER', canvas.width / 2, 410);
  }

  ctx.restore();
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

components.html(GAME_HTML, height=620, scrolling=False)
