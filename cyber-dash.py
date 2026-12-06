import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cyber Dash",
    page_icon="🎮",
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

GAME_HTML = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  html, body {
    margin: 0; padding: 0; width: 100%; height: 100%;
    background: #0d071f; display: flex; align-items: center; justify-content: center;
    overflow: hidden; font-family: 'Segoe UI', Roboto, Arial, sans-serif; color: #fff;
  }
  #gameWrapper {
    position: relative; width: 100vw; height: 100vh; max-width: 1100px; max-height: 620px;
    border: 2px solid #8c33ff; border-radius: 10px; overflow: hidden; background: #0d071f;
  }
  canvas { display: block; width: 100%; height: 100%; cursor: pointer; }
  .topControls {
    position: absolute; top: 8px; right: 8px; display: flex; gap: 6px; z-index: 10;
  }
  .hudBtn {
    background: rgba(31, 20, 71, 0.92); color: #00f2ff; border: 1.5px solid #00f2ff;
    border-radius: 7px; padding: 5px 9px; font-size: 11px; font-weight: bold; cursor: pointer;
  }
  .hudBtn:hover { background: #00f2ff; color: #0d071f; }
</style>
</head>
<body>
<div id="gameWrapper">
  <div class="topControls">
    <button id="stageBtn" class="hudBtn">ÉTAPE 1</button>
    <button id="soundBtn" class="hudBtn">🔊</button>
  </div>
  <canvas id="gameCanvas" width="960" height="540"></canvas>
</div>

<script>
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const stageBtn = document.getElementById('stageBtn');
const soundBtn = document.getElementById('soundBtn');

const FLOOR_Y = canvas.height - 65;
const CEIL_Y = 65;
const GRAVITY = 0.72;
const JUMP_FORCE = -13.5;

const STAGES = [
  { name: 'ÉTAPE 1', speed: 6.5, gap: 250, goal: 300 },
  { name: 'ÉTAPE 2', speed: 7.2, gap: 230, goal: 450 },
  { name: 'ÉTAPE 3', speed: 7.9, gap: 215, goal: 600 },
  { name: 'INFINI',  speed: 8.2, gap: 210, goal: null }
];

let stageIdx = 0;
let soundOn = true;
let state = 'MENU';
let score = 0;
let distance = 0;
let spawnDist = 0;
let holding = false;
let gridOffset = 0;
let obstacles = [];

const player = {
  x: 140,
  y: FLOOR_Y - 40,
  size: 40,
  vy: 0,
  onGround: true,
  angle: 0
};

let audioCtx = null;
function beep(f1, f2, dur) {
  if (!soundOn) return;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.frequency.setValueAtTime(f1, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(Math.max(50, f2), audioCtx.currentTime + dur);
    gain.gain.setValueAtTime(0.12, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + dur);
    osc.connect(gain); gain.connect(audioCtx.destination);
    osc.start(); osc.stop(audioCtx.currentTime + dur);
  } catch (e) {}
}

function triggerJump() {
  if (player.onGround) {
    player.vy = JUMP_FORCE;
    player.onGround = false;
    beep(360, 720, 0.1);
  }
}

function startRun() {
  state = 'PLAY';
  score = 0;
  distance = 0;
  spawnDist = 0;
  obstacles = [
    { kind: 'SPIKE', x: canvas.width - 180, y: FLOOR_Y - 44, w: 42, h: 44 },
    { kind: 'BLOCK', x: canvas.width + 60,  y: FLOOR_Y - 46, w: 54, h: 46 }
  ];
  player.y = FLOOR_Y - player.size;
  player.vy = 0;
  player.onGround = true;
  player.angle = 0;
  beep(280, 620, 0.14);
}

function spawnObstacle() {
  const x = canvas.width + 40;
  const r = Math.random();
  if (r < 0.65) {
    obstacles.push({ kind: 'SPIKE', x, y: FLOOR_Y - 44, w: 42, h: 44 });
  } else {
    obstacles.push({ kind: 'BLOCK', x, y: FLOOR_Y - 46, w: 54, h: 46 });
  }
}

function onPress() {
  if (state === 'MENU' || state === 'DEAD' || state === 'WIN') {
    startRun();
    holding = true;
    return;
  }
  holding = true;
  triggerJump();
}

function onRelease() {
  holding = false;
}

canvas.addEventListener('pointerdown', (e) => { e.preventDefault(); onPress(); });
window.addEventListener('pointerup', onRelease);
window.addEventListener('keydown', (e) => {
  if (e.code === 'Space') { e.preventDefault(); if (!e.repeat) onPress(); holding = true; }
});
window.addEventListener('keyup', (e) => {
  if (e.code === 'Space') { e.preventDefault(); onRelease(); }
});

stageBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  stageIdx = (stageIdx + 1) % STAGES.length;
  stageBtn.textContent = STAGES[stageIdx].name;
  if (state === 'PLAY') startRun();
});

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊' : '🔇';
});

function hitBox(ax, ay, aw, ah, bx, by, bw, bh) {
  return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by;
}

function update() {
  const stg = STAGES[stageIdx];
  gridOffset = (gridOffset - stg.speed) % 60;

  if (state !== 'PLAY') return;

  const prevY = player.y;
  if (holding && player.onGround) {
    triggerJump();
  }

  player.vy += GRAVITY;
  player.y += player.vy;

  if (!player.onGround) {
    player.angle += 0.14;
  } else {
    player.angle = Math.round(player.angle / (Math.PI / 2)) * (Math.PI / 2);
  }

  if (player.y >= FLOOR_Y - player.size) {
    player.y = FLOOR_Y - player.size;
    player.vy = 0;
    player.onGround = true;
    player.angle = Math.round(player.angle / (Math.PI / 2)) * (Math.PI / 2);
  }

  distance += stg.speed * 0.05;
  score = Math.floor(distance * 10);
  spawnDist += stg.speed;

  if (spawnDist >= stg.gap) {
    spawnDist = 0;
    if (!stg.goal || distance < stg.goal - 35) spawnObstacle();
  }

  if (stg.goal && distance >= stg.goal) {
    state = 'WIN';
    beep(523, 1046, 0.25);
    return;
  }

  let supported = player.y >= FLOOR_Y - player.size - 0.5;

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const o = obstacles[i];
    o.x -= stg.speed;

    if (o.kind === 'BLOCK') {
      const horiz = (player.x + player.size - 5 > o.x) && (player.x + 5 < o.x + o.w);
      if (horiz && player.vy >= 0 && prevY + player.size <= o.y + 12 && player.y + player.size >= o.y) {
        player.y = o.y - player.size;
        player.vy = 0;
        player.onGround = true;
        supported = true;
        player.angle = Math.round(player.angle / (Math.PI / 2)) * (Math.PI / 2);
      } else if (hitBox(player.x + 4, player.y + 4, player.size - 8, player.size - 8, o.x + 2, o.y + 4, o.w - 4, o.h - 4)) {
        state = 'DEAD';
        beep(220, 60, 0.35);
        return;
      }
    } else if (o.kind === 'SPIKE') {
      if (hitBox(player.x + 6, player.y + 6, player.size - 12, player.size - 8, o.x + 10, o.y + 10, o.w - 20, o.h - 10)) {
        state = 'DEAD';
        beep(220, 60, 0.35);
        return;
      }
    }

    if (o.x + o.w < -20) obstacles.splice(i, 1);
  }

  if (!supported && player.y < FLOOR_Y - player.size) {
    player.onGround = false;
  }
}

function draw() {
  const stg = STAGES[stageIdx];
  ctx.fillStyle = '#0d071f';
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  ctx.strokeStyle = 'rgba(140, 51, 255, 0.16)';
  ctx.lineWidth = 1;
  for (let gx = gridOffset; gx < canvas.width; gx += 60) {
    ctx.beginPath(); ctx.moveTo(gx, CEIL_Y); ctx.lineTo(gx, FLOOR_Y); ctx.stroke();
  }

  ctx.fillStyle = '#1f1447';
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, canvas.height - FLOOR_Y);

  ctx.strokeStyle = '#8c33ff';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  obstacles.forEach(o => {
    if (o.kind === 'SPIKE') {
      ctx.fillStyle = '#ff2666';
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.moveTo(o.x + o.w / 2, o.y);
      ctx.lineTo(o.x + o.w, o.y + o.h);
      ctx.lineTo(o.x, o.y + o.h);
      ctx.closePath();
      ctx.fill();
      ctx.stroke();
    } else {
      ctx.fillStyle = '#1b0e36';
      ctx.strokeStyle = '#00f2ff';
      ctx.lineWidth = 2.5;
      ctx.fillRect(o.x, o.y, o.w, o.h);
      ctx.strokeRect(o.x, o.y, o.w, o.h);
    }
  });

  ctx.save();
  ctx.translate(player.x + player.size / 2, player.y + player.size / 2);
  ctx.rotate(player.angle);
  ctx.fillStyle = '#00f2ff';
  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2;
  ctx.fillRect(-player.size / 2, -player.size / 2, player.size, player.size);
  ctx.strokeRect(-player.size / 2, -player.size / 2, player.size, player.size);
  ctx.fillStyle = '#0d071f';
  ctx.fillRect(-10, -8, 6, 6);
  ctx.fillRect(4, -8, 6, 6);
  ctx.restore();

  ctx.textAlign = 'left';
  ctx.font = 'bold 16px Arial';
  ctx.fillStyle = '#ffffff';
  ctx.fillText(`SCORE : ${score}`, 16, 38);

  if (stg.goal) {
    const pct = Math.min(100, Math.floor((distance / stg.goal) * 100));
    ctx.fillStyle = '#00ff88';
    ctx.fillText(`${stg.name} — ${pct}%`, 180, 38);
  } else {
    ctx.fillStyle = '#00ff88';
    ctx.fillText(stg.name, 180, 38);
  }

  if (state !== 'PLAY') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.72)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);
    ctx.textAlign = 'center';
    ctx.font = 'bold 38px Arial';
    ctx.fillStyle = state === 'DEAD' ? '#ff2666' : (state === 'WIN' ? '#00ff88' : '#00f2ff');
    const title = state === 'DEAD' ? 'CRASH !' : (state === 'WIN' ? 'ÉTAPE RÉUSSIE !' : 'CYBER DASH');
    ctx.fillText(title, canvas.width / 2, 220);

    ctx.font = 'bold 20px Arial';
    ctx.fillStyle = '#ffffff';
    ctx.fillText('Clique ou appuie sur Espace pour sauter / rejouer', canvas.width / 2, 275);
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
