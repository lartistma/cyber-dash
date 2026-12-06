import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cyber Dash",
    page_icon="🚀",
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
    overflow: hidden; font-family: 'Segoe UI', Arial, sans-serif; color: #fff;
  }
  #wrap {
    position: relative; width: 100vw; height: 100vh; max-width: 1060px; max-height: 600px;
    border: 2px solid #8c33ff; border-radius: 10px; overflow: hidden; background: #0d071f;
  }
  canvas { display: block; width: 100%; height: 100%; cursor: pointer; touch-action: none; }
  .hud {
    position: absolute; top: 8px; right: 8px; display: flex; flex-wrap: wrap;
    justify-content: flex-end; gap: 4px; z-index: 10; max-width: 96%;
  }
  .btn {
    background: rgba(25, 16, 58, 0.92); color: #00f2ff; border: 1.5px solid #00f2ff;
    border-radius: 6px; padding: 4px 8px; font-size: 11px; font-weight: bold; cursor: pointer;
  }
  .btn:hover { background: #00f2ff; color: #0d071f; }
  .btn-vip { color: #ffd900; border-color: #ffd900; }
  .btn-vip:hover { background: #ffd900; color: #0d071f; }
  .btn-comp { color: #ff44cc; border-color: #ff44cc; }
  .btn-comp:hover { background: #ff44cc; color: #0d071f; }

  .modal {
    display: none; position: absolute; inset: 0; background: rgba(9, 4, 24, 0.97);
    z-index: 20; padding: 14px; flex-direction: column; justify-content: space-between; overflow-y: auto;
  }
  .modal.open { display: flex; }
  .m-head { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #8c33ff; padding-bottom: 6px; }
  .m-close { background: #ff2666; color: #fff; border: none; border-radius: 6px; padding: 5px 10px; font-weight: bold; cursor: pointer; }
  .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin: 8px 0; }
  .card { background: #1a0f3d; border: 1px solid #8c33ff; border-radius: 8px; padding: 8px; display: flex; flex-direction: column; justify-content: space-between; }
  .buy { margin-top: 6px; width: 100%; padding: 5px; border: none; border-radius: 6px; font-weight: bold; cursor: pointer; background: #00ff88; color: #090418; }
  .bar { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; justify-content: space-between; background: #140b30; padding: 8px; border-radius: 8px; border: 1px solid #00f2ff; }
  input { background: #0d071f; color: #fff; border: 1px solid #8c33ff; border-radius: 5px; padding: 5px 8px; font-weight: bold; text-transform: uppercase; user-select: text; }
  @media (max-width: 768px) {
    #wrap { max-width: 100vw; max-height: 100vh; border-radius: 0; border-left: none; border-right: none; }
    .grid { grid-template-columns: 1fr; }
    .btn { padding: 4px 6px; font-size: 10px; }
  }
</style>
</head>
<body>
<div id="wrap">
  <div class="hud">
    <button id="compBtn" class="btn btn-comp">🏆 DUO & 1v1</button>
    <button id="shopBtn" class="btn btn-vip">🛒 BOUTIQUE</button>
    <button id="stageBtn" class="btn">🟢 ÉTAPE 1</button>
    <button id="skinBtn" class="btn">🎨 SKIN 1/12</button>
    <button id="soundBtn" class="btn">🔊</button>
  </div>

  <!-- MODALE COMPÉTITION & INVITATION DUO -->
  <div id="compModal" class="modal">
    <div class="m-head">
      <strong style="color:#ff44cc;">🏆 COMPÉTITION 1v1 & INVITATION DUO</strong>
      <button id="closeComp" class="m-close">✕ FERMER</button>
    </div>
    <div class="bar" style="border-color:#00ff88; margin: 8px 0;">
      <div>
        <span style="color:#00ff88; font-weight:bold; font-size:12px;">Code Salon :</span>
        <strong id="duoCodeTxt" style="color:#ffd900; margin:0 6px;">DUO-1000</strong>
        <button id="copyInviteBtn" class="buy" style="width:auto; display:inline-block; padding:4px 10px; font-size:11px;">📋 COPIER INVITATION</button>
      </div>
      <span id="inviteInfo" style="font-size:11px; color:#00f2ff;">J1 = Souris/Écran • J2 (Ami) = ESPACE</span>
    </div>
    <div style="display:flex; flex-wrap:wrap; gap:8px; justify-content:space-between; align-items:center;">
      <div>
        <input id="pseudoInput" type="text" maxlength="12" placeholder="TON PSEUDO" style="width:120px;">
        <input id="friendInput" type="text" maxlength="12" placeholder="NOM AMI" style="width:120px;">
        <button id="saveDuoBtn" class="buy" style="width:auto; display:inline-block; padding:5px 10px; background:#ffd900;">OK</button>
      </div>
      <div style="display:flex; gap:6px;">
        <button id="startDuoBtn" class="buy" style="width:auto; padding:6px 12px;">🤝 JOUER DUO</button>
        <button id="start1v1Btn" class="buy" style="width:auto; padding:6px 12px; background:#ff44cc; color:#fff;">⚔️ DUEL 1v1</button>
      </div>
    </div>
    <div id="leaderList" style="margin-top:8px; font-size:12px; line-height:1.5;"></div>
  </div>

  <!-- MODALE BOUTIQUE -->
  <div id="shopModal" class="modal">
    <div class="m-head">
      <strong style="color:#ffd900;">🛒 BOUTIQUE VIP & SKINS</strong>
      <button id="closeShop" class="m-close">✕ FERMER</button>
    </div>
    <div id="shopGrid" class="grid"></div>
    <div class="bar">
      <div>
        <span style="font-size:11px; color:#00f2ff; font-weight:bold;">Code :</span>
        <input id="codeInput" type="text" placeholder="VIP-OMEGA-2026" style="width:150px;">
        <button id="redeemBtn" class="buy" style="width:auto; display:inline-block; padding:5px 10px; background:#00f2ff;">ACTIVER</button>
      </div>
      <span id="codeStatus" style="font-size:11px; color:#ffd900;">Entre ton code après achat</span>
    </div>
  </div>

  <canvas id="c" width="960" height="540"></canvas>
</div>

<script>
const c = document.getElementById('c');
const ctx = c.getContext('2d');
const TOP_Y = 60, BOT_Y = c.height - 60;

const STAGES = [
  { name: 'ÉTAPE 1', icon: '🟢', color: '#00ff88', spd: 7.0, acc: 0.0008, gap: 380, spikes: 1, mult: 1.0, goal: 350,  fly: false, comp: false, duo: false },
  { name: 'ÉTAPE 2', icon: '🟡', color: '#ffd900', spd: 7.5, acc: 0.0010, gap: 365, spikes: 2, mult: 1.2, goal: 500,  fly: false, comp: false, duo: false },
  { name: 'ÉTAPE 3', icon: '🟠', color: '#ff9900', spd: 8.0, acc: 0.0011, gap: 350, spikes: 2, mult: 1.5, goal: 650,  fly: false, comp: false, duo: false },
  { name: 'ÉTAPE 4', icon: '🔴', color: '#ff2666', spd: 8.5, acc: 0.0012, gap: 340, spikes: 3, mult: 1.8, goal: 800,  fly: false, comp: false, duo: false },
  { name: 'ÉTAPE 5 🚀', icon: '🟣', color: '#b366ff', spd: 8.8, acc: 0.0013, gap: 335, spikes: 2, mult: 2.1, goal: 950,  fly: true,  comp: false, duo: false },
  { name: 'ÉTAPE 6 🚀', icon: '🔵', color: '#00f2ff', spd: 9.2, acc: 0.0014, gap: 330, spikes: 3, mult: 2.5, goal: 1150, fly: true,  comp: false, duo: false },
  { name: 'ÉTAPE 7 🚀', icon: '🌪️', color: '#ff5588', spd: 9.5, acc: 0.0015, gap: 320, spikes: 3, mult: 2.9, goal: 1350, fly: true,  comp: false, duo: false },
  { name: 'ÉTAPE 8 🚀', icon: '⚡', color: '#ff00ff', spd: 9.9, acc: 0.0016, gap: 315, spikes: 3, mult: 3.3, goal: 1550, fly: true,  comp: false, duo: false },
  { name: 'ÉTAPE 9 🚀', icon: '💎', color: '#00ffcc', spd: 10.3, acc: 0.0018, gap: 310, spikes: 3, mult: 3.8, goal: 1800, fly: true,  comp: false, duo: false },
  { name: 'ÉTAPE 10 🚀', icon: '👑', color: '#ffd900', spd: 10.8, acc: 0.0020, gap: 300, spikes: 3, mult: 4.5, goal: 2100, fly: true,  comp: false, duo: false },
  { name: 'INFINI 🚀', icon: '♾️', color: '#00ff88', spd: 8.6, acc: 0.0015, gap: 325, spikes: 3, mult: 2.0, goal: null, fly: true,  comp: false, duo: false },
  { name: 'DUEL 1v1', icon: '⚔️', color: '#ff44cc', spd: 9.0, acc: 0.0018, gap: 320, spikes: 3, mult: 3.5, goal: null, fly: true,  comp: true,  duo: false },
  { name: 'DUO AMI', icon: '🤝', color: '#00ff88', spd: 8.5, acc: 0.0015, gap: 335, spikes: 2, mult: 3.0, goal: null, fly: true,  comp: true,  duo: true }
];

const SKINS = [
  { name: 'CYBER', xp: 0, color: '#00f2ff' },
  { name: 'PLASMA', xp: 500, color: '#00ff88' },
  { name: 'SUPERSONIC', xp: 1200, color: '#ff2666' },
  { name: 'PRISME', xp: 2200, color: '#38b6ff' },
  { name: 'NINJA', xp: 3500, color: '#b366ff' },
  { name: 'NÉON', xp: 5000, color: '#ff00aa' },
  { name: 'TITAN', xp: 7000, color: '#ffaa00' },
  { name: 'ROYALE', xp: 9500, color: '#ffd900' },
  { name: 'ÉCLIPSE', xp: 12500, color: '#ff5500' },
  { name: 'DRAGON', xp: 16000, color: '#00ff66' },
  { name: 'PHÉNIX', xp: 20000, color: '#ff7700' },
  { name: 'VIP OR 👑', xp: 999999, color: '#ffd900', vipOnly: true }
];

const SHOP = [
  { title: '👑 PASS VIP', desc: 'XP x2 + Skin VIP OR', price: '4,99 €', code: 'VIP-OMEGA-2026', url: 'https://gumroad.com', vip: true },
  { title: '⚡ +5 000 XP', desc: 'Débloque plusieurs skins', price: '1,99 €', code: 'XP5000-BOOST', url: 'https://gumroad.com', addXp: 5000 },
  { title: '🔥 +15 000 XP', desc: 'Monte vers les skins max', price: '4,49 €', code: 'XP15000-MAX', url: 'https://gumroad.com', addXp: 15000 }
];

let xp = parseInt(localStorage.getItem('cd_xp') || '0', 10);
let isVip = localStorage.getItem('cd_vip') === '1';
let stageIdx = 0, skinIdx = 0, soundOn = true;
let mode = 'MENU'; // MENU, PLAY, OVER, WIN
let spd = 7.0, dist = 0, bonus = 0, spawnGapAcc = 0, gridOff = 0, earnedXp = 0;
let holdMouse = false, holdSpace = false, isFlyMode = false;
let pseudo = localStorage.getItem('cd_pseudo') || 'YAHYA';
let friendName = localStorage.getItem('cd_friend') || 'AMI';
let duoCode = localStorage.getItem('cd_duo_code') || ('DUO-' + Math.floor(1000 + Math.random() * 9000));
localStorage.setItem('cd_duo_code', duoCode);

const p1 = { x: 140, y: BOT_Y - 38, vy: 0, s: 38, inv: false, alive: true };
const p2 = { x: 195, y: BOT_Y - 36, vy: 0, s: 36, inv: false, alive: false };
const bot = { active: false, name: 'NEO_BOT', x: 170, y: BOT_Y - 36, s: 36, score: 0, alive: false };
let obs = [];

const actx = new (window.AudioContext || window.webkitAudioContext)();
function beep(f1, f2, d, t = 'sine') {
  if (!soundOn) return;
  if (actx.state === 'suspended') actx.resume();
  const o = actx.createOscillator(), g = actx.createGain();
  o.type = t;
  o.frequency.setValueAtTime(f1, actx.currentTime);
  o.frequency.exponentialRampToValueAtTime(Math.max(40, f2), actx.currentTime + d);
  g.gain.setValueAtTime(0.12, actx.currentTime);
  g.gain.exponentialRampToValueAtTime(0.001, actx.currentTime + d);
  o.connect(g); g.connect(actx.destination);
  o.start(); o.stop(actx.currentTime + d);
}

function skinUnlocked(s) { return s.vipOnly ? isVip : xp >= s.xp; }
function activeSkin() { return skinUnlocked(SKINS[skinIdx]) ? SKINS[skinIdx] : SKINS[0]; }

function refreshButtons() {
  const st = STAGES[stageIdx];
  document.getElementById('stageBtn').textContent = `${st.icon} ${st.name}`;
  const sk = SKINS[skinIdx];
  document.getElementById('skinBtn').textContent = skinUnlocked(sk)
    ? `🎨 ${sk.name}` : `🔒 ${sk.name} (${sk.xp}XP)`;
}
refreshButtons();

document.getElementById('stageBtn').onclick = () => {
  stageIdx = (stageIdx + 1) % STAGES.length;
  refreshButtons();
  if (mode === 'PLAY') startRun();
};
document.getElementById('skinBtn').onclick = () => {
  skinIdx = (skinIdx + 1) % SKINS.length;
  if (skinUnlocked(SKINS[skinIdx])) localStorage.setItem('cd_skin', skinIdx);
  refreshButtons();
};
document.getElementById('soundBtn').onclick = (e) => {
  soundOn = !soundOn;
  e.target.textContent = soundOn ? '🔊' : '🔇';
};

// Boutique
const shopModal = document.getElementById('shopModal');
document.getElementById('shopBtn').onclick = () => {
  holdMouse = holdSpace = false;
  const g = document.getElementById('shopGrid');
  g.innerHTML = '';
  SHOP.forEach(item => {
    const d = document.createElement('div');
    d.className = 'card';
    d.innerHTML = `<div><strong style="color:#ffd900;">${item.title}</strong><div style="font-size:11px;color:#cfc6f5;">${item.desc}</div></div>
      <button class="buy">💳 ${item.price}</button>`;
    d.querySelector('button').onclick = () => window.open(item.url, '_blank');
    g.appendChild(d);
  });
  shopModal.classList.add('open');
};
document.getElementById('closeShop').onclick = () => shopModal.classList.remove('open');

document.getElementById('redeemBtn').onclick = () => {
  const val = document.getElementById('codeInput').value.trim().toUpperCase();
  const found = SHOP.find(x => x.code === val);
  const st = document.getElementById('codeStatus');
  if (!found) { st.style.color = '#ff2666'; st.textContent = 'Code invalide'; return; }
  if (found.vip) { isVip = true; localStorage.setItem('cd_vip', '1'); skinIdx = SKINS.length - 1; }
  if (found.addXp) { xp += found.addXp; localStorage.setItem('cd_xp', xp); }
  refreshButtons();
  st.style.color = '#00ff88'; st.textContent = 'Activé !';
  beep(500, 950, 0.2, 'triangle');
};

// Compétition & Invitation Duo
const compModal = document.getElementById('compModal');
function renderComp() {
  document.getElementById('duoCodeTxt').textContent = duoCode;
  document.getElementById('pseudoInput').value = pseudo;
  document.getElementById('friendInput').value = friendName;
  const myBest = parseInt(localStorage.getItem('cd_best_comp') || '0', 10);
  const rows = [
    { n: 'NEO_BOT', s: 3200 },
    { n: `${pseudo} & ${friendName} (DUO)`, s: myBest },
    { n: 'CYBER_PRO', s: 1800 },
    { n: 'ROOKIE', s: 700 }
  ].sort((a, b) => b.s - a.s);
  document.getElementById('leaderList').innerHTML = rows.map((r, i) =>
    `<div>#${i + 1} — <strong>${r.n}</strong> : ${r.s} pts</div>`
  ).join('');
}
document.getElementById('compBtn').onclick = () => {
  holdMouse = holdSpace = false;
  renderComp();
  compModal.classList.add('open');
};
document.getElementById('closeComp').onclick = () => compModal.classList.remove('open');
document.getElementById('copyInviteBtn').onclick = () => {
  const txt = `Rejoins-moi en DUO sur Cyber Dash ! Code : ${duoCode} — https://cyber-dash.streamlit.app/?duo=${duoCode}`;
  navigator.clipboard?.writeText(txt).catch(() => {});
  document.getElementById('inviteInfo').textContent = 'Invitation copiée !';
};
document.getElementById('saveDuoBtn').onclick = () => {
  pseudo = (document.getElementById('pseudoInput').value.trim() || 'YAHYA').toUpperCase();
  friendName = (document.getElementById('friendInput').value.trim() || 'AMI').toUpperCase();
  localStorage.setItem('cd_pseudo', pseudo);
  localStorage.setItem('cd_friend', friendName);
  renderComp();
};
document.getElementById('startDuoBtn').onclick = () => {
  compModal.classList.remove('open');
  stageIdx = STAGES.findIndex(s => s.duo);
  refreshButtons();
  startRun();
};
document.getElementById('start1v1Btn').onclick = () => {
  compModal.classList.remove('open');
  stageIdx = STAGES.findIndex(s => s.comp && !s.duo);
  refreshButtons();
  startRun();
};

function startRun() {
  const st = STAGES[stageIdx];
  mode = 'PLAY';
  spd = st.spd; dist = 0; bonus = 0; spawnGapAcc = 0; earnedXp = 0;
  isFlyMode = st.fly && stageIdx >= 4;
  p1.inv = false; p1.vy = 0; p1.alive = true;
  p1.y = isFlyMode ? (TOP_Y + BOT_Y) / 2 - p1.s / 2 : BOT_Y - p1.s;
  p2.inv = false; p2.vy = 0; p2.alive = st.duo;
  p2.y = BOT_Y - p2.s;
  bot.active = st.comp && !st.duo;
  bot.alive = bot.active;
  bot.score = 0;
  bot.y = BOT_Y - bot.s;
  obs = [];
  beep(320, 680, 0.15, 'triangle');
}

function scoreNow() {
  const st = STAGES[stageIdx];
  return Math.floor((dist + bonus) * st.mult);
}

function endRun(win) {
  mode = win ? 'WIN' : 'OVER';
  const sc = scoreNow();
  const gain = Math.max(20, Math.floor(sc * 0.7) + (win ? 200 : 0)) * (isVip ? 2 : 1);
  earnedXp = gain;
  xp += gain;
  localStorage.setItem('cd_xp', xp);
  if (STAGES[stageIdx].comp && sc > parseInt(localStorage.getItem('cd_best_comp') || '0', 10)) {
    localStorage.setItem('cd_best_comp', sc);
  }
  refreshButtons();
  beep(win ? 600 : 220, win ? 1050 : 60, 0.3, win ? 'triangle' : 'sawtooth');
}

function downAction(isSpace) {
  if (shopModal.classList.contains('open') || compModal.classList.contains('open')) return;
  try { window.focus(); c.focus(); } catch (e) {}
  if (isSpace) holdSpace = true; else holdMouse = true;

  if (mode !== 'PLAY') { startRun(); return; }
  const st = STAGES[stageIdx];
  if (!isFlyMode) {
    if (st.duo) {
      if (!isSpace && p1.alive) { p1.inv = !p1.inv; beep(400, 700, 0.09); }
      if (isSpace && p2.alive) { p2.inv = !p2.inv; beep(520, 820, 0.09); }
    } else if (p1.alive) {
      p1.inv = !p1.inv;
      beep(420, 720, 0.09);
    }
  }
}

c.addEventListener('pointerdown', (e) => { e.preventDefault(); downAction(false); });
window.addEventListener('pointerup', () => { holdMouse = false; });
window.addEventListener('keydown', (e) => {
  if (e.code === 'Space' || e.key === ' ') {
    e.preventDefault();
    if (!e.repeat) downAction(true);
    holdSpace = true;
  }
});
window.addEventListener('keyup', (e) => {
  if (e.code === 'Space' || e.key === ' ') holdSpace = false;
});

function hit(a, b) {
  return a.x < b.x + b.w && a.x + a.s > b.x && a.y < b.y + b.h && a.y + a.s > b.y;
}

function update() {
  gridOff = (gridOff - (mode === 'PLAY' ? spd : 2)) % 60;
  if (mode !== 'PLAY') return;
  const st = STAGES[stageIdx];
  spd += st.acc;
  dist += spd * 0.05;
  if (st.goal && dist >= st.goal) { endRun(true); return; }

  spawnGapAcc += spd;
  if (spawnGapAcc > st.gap) {
    spawnGapAcc = 0;
    const top = Math.random() < 0.5;
    const count = Math.floor(Math.random() * st.spikes) + 1;
    for (let i = 0; i < count; i++) {
      obs.push({ x: c.width + 40 + i * 38, y: top ? TOP_Y : BOT_Y - 42, w: 34, h: 42, top });
    }
    bonus += 15;
  }

  const p1Up = st.duo ? holdMouse : (holdMouse || holdSpace);
  if (isFlyMode) {
    if (p1.alive) { p1.vy += p1Up ? -0.62 : 0.54; p1.vy = Math.max(-7.5, Math.min(7.5, p1.vy)); p1.y = Math.max(TOP_Y, Math.min(BOT_Y - p1.s, p1.y + p1.vy)); }
    if (st.duo && p2.alive) { p2.vy += holdSpace ? -0.62 : 0.54; p2.vy = Math.max(-7.5, Math.min(7.5, p2.vy)); p2.y = Math.max(TOP_Y, Math.min(BOT_Y - p2.s, p2.y + p2.vy)); }
  } else {
    if (p1.alive) { const ty = p1.inv ? TOP_Y : BOT_Y - p1.s; p1.y += (ty - p1.y) * 0.45; }
    if (st.duo && p2.alive) { const ty2 = p2.inv ? TOP_Y : BOT_Y - p2.s; p2.y += (ty2 - p2.y) * 0.45; }
  }

  if (bot.active && bot.alive) {
    bot.score = Math.floor(scoreNow() * 0.92);
    const near = obs.find(o => o.x > bot.x && o.x < bot.x + 150);
    if (near) bot.y = near.top ? BOT_Y - bot.s : TOP_Y;
  }

  for (let i = obs.length - 1; i >= 0; i--) {
    obs[i].x -= spd;
    if (p1.alive && hit(p1, obs[i])) p1.alive = false;
    if (st.duo && p2.alive && hit(p2, obs[i])) p2.alive = false;
    if (!p1.alive && (!st.duo || !p2.alive)) { endRun(false); return; }
    if (obs[i].x < -60) obs.splice(i, 1);
  }
}

function draw() {
  const st = STAGES[stageIdx];
  const sk = activeSkin();
  ctx.fillStyle = '#0d071f';
  ctx.fillRect(0, 0, c.width, c.height);

  ctx.strokeStyle = 'rgba(140, 51, 255, 0.18)';
  for (let x = gridOff; x < c.width; x += 60) {
    ctx.beginPath(); ctx.moveTo(x, TOP_Y); ctx.lineTo(x, BOT_Y); ctx.stroke();
  }
  ctx.fillStyle = '#1f1447';
  ctx.fillRect(0, 0, c.width, TOP_Y);
  ctx.fillRect(0, BOT_Y, c.width, c.height - BOT_Y);
  ctx.strokeStyle = '#8c33ff'; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(0, TOP_Y); ctx.lineTo(c.width, TOP_Y); ctx.moveTo(0, BOT_Y); ctx.lineTo(c.width, BOT_Y); ctx.stroke();

  obs.forEach(o => {
    ctx.fillStyle = '#ff2666';
    ctx.beginPath();
    if (o.top) { ctx.moveTo(o.x, o.y); ctx.lineTo(o.x + o.w, o.y); ctx.lineTo(o.x + o.w / 2, o.y + o.h); }
    else { ctx.moveTo(o.x, o.y + o.h); ctx.lineTo(o.x + o.w, o.y + o.h); ctx.lineTo(o.x + o.w / 2, o.y); }
    ctx.closePath(); ctx.fill();
  });

  if (bot.active && bot.alive) {
    ctx.fillStyle = 'rgba(255, 68, 204, 0.5)';
    ctx.fillRect(bot.x, bot.y, bot.s, bot.s);
  }
  if (p1.alive) {
    ctx.fillStyle = sk.color;
    ctx.fillRect(p1.x, p1.y, p1.s, p1.s);
    if (st.duo) { ctx.font = 'bold 11px Arial'; ctx.fillText(pseudo, p1.x, p1.y - 6); }
  }
  if (st.duo && p2.alive) {
    ctx.fillStyle = '#00ff88';
    ctx.fillRect(p2.x, p2.y, p2.s, p2.s);
    ctx.font = 'bold 11px Arial'; ctx.fillText(friendName, p2.x, p2.y - 6);
  }

  ctx.textAlign = 'left'; ctx.font = 'bold 15px Arial'; ctx.fillStyle = '#fff';
  ctx.fillText(`SCORE: ${scoreNow()}   ⚡ ${xp} XP${isVip ? ' 👑' : ''}`, 14, 36);

  if (mode !== 'PLAY') {
    ctx.textAlign = 'center';
    ctx.fillStyle = 'rgba(10, 5, 25, 0.72)';
    ctx.fillRect(0, TOP_Y, c.width, BOT_Y - TOP_Y);
    ctx.fillStyle = mode === 'OVER' ? '#ff2666' : (mode === 'WIN' ? '#00ff88' : '#00f2ff');
    ctx.font = 'bold 38px Arial';
    const title = mode === 'MENU' ? 'CYBER DASH' : (mode === 'WIN' ? 'ÉTAPE TERMINÉE !' : 'CRASH !');
    ctx.fillText(title, c.width / 2, 220);
    ctx.fillStyle = '#ffd900'; ctx.font = 'bold 18px Arial';
    ctx.fillText(`${st.icon} ${st.name}  •  +${earnedXp} XP`, c.width / 2, 265);
    ctx.fillStyle = '#00ff88'; ctx.font = 'bold 20px Arial';
    ctx.fillText('CLIQUE OU APPUIE SUR ESPACE POUR JOUER', c.width / 2, 325);
  }
}

function tick() { update(); draw(); requestAnimationFrame(tick); }
tick();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=700, scrolling=False)
