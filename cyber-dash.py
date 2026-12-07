import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. CONFIGURATION DE LA PAGE STREAMLIT (PLEIN ÉCRAN MOBILE & PC)
# ==============================================================================
st.set_page_config(
    page_title="Cyber Dash - Compétition, Boutique VIP & Skins",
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
            background-color: #070312 !important;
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

# ==============================================================================
# 2. CODE DU JEU (HTML5 / CSS / JAVASCRIPT — PORTAIL FLYING MODERNE + LIVE)
# ==============================================================================
GAME_HTML = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800;900&family=Rajdhani:wght@600;700&display=swap" rel="stylesheet">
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
    background: radial-gradient(circle at center, #140836 0%, #05020d 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    font-family: 'Rajdhani', 'Segoe UI', sans-serif;
    color: #ffffff;
  }
  #gameWrapper {
    position: relative;
    width: 100vw;
    height: 100vh;
    max-width: 1120px;
    max-height: 630px;
    border: 2px solid rgba(0, 242, 255, 0.55);
    border-radius: 16px;
    box-shadow: 0 0 40px rgba(140, 51, 255, 0.35), inset 0 0 20px rgba(0, 242, 255, 0.15);
    overflow: hidden;
    background: #070312;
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
    top: 10px;
    right: 12px;
    display: flex;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: 6px;
    z-index: 10;
    max-width: 76%;
  }
  .hudBtn {
    background: rgba(16, 10, 42, 0.78);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    color: #00f2ff;
    border: 1px solid rgba(0, 242, 255, 0.65);
    border-radius: 9px;
    padding: 6px 10px;
    font-family: 'Orbitron', sans-serif;
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.5px;
    cursor: pointer;
    white-space: nowrap;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    transition: transform 0.12s ease, box-shadow 0.15s ease, background 0.15s ease;
  }
  .hudBtn:hover {
    transform: translateY(-1px);
    box-shadow: 0 0 14px rgba(0, 242, 255, 0.55);
    background: rgba(0, 242, 255, 0.18);
  }
  .hudBtn:active {
    transform: scale(0.96);
  }
  .compBtnStyle {
    background: linear-gradient(135deg, rgba(64, 10, 44, 0.88), rgba(122, 16, 76, 0.88));
    color: #ff66d9;
    border-color: #ff44cc;
  }
  .compBtnStyle:hover {
    box-shadow: 0 0 15px rgba(255, 68, 204, 0.65);
    background: linear-gradient(135deg, #ff44cc, #ff2666);
    color: #ffffff;
  }
  .shopBtnStyle {
    background: linear-gradient(135deg, rgba(71, 42, 0, 0.88), rgba(133, 79, 0, 0.88));
    color: #ffd900;
    border-color: #ffd900;
  }
  .shopBtnStyle:hover {
    box-shadow: 0 0 15px rgba(255, 217, 0, 0.65);
    background: linear-gradient(135deg, #ffd900, #ff9900);
    color: #090418;
  }
  .adminBtnStyle {
    background: linear-gradient(135deg, rgba(6, 48, 36, 0.88), rgba(12, 84, 62, 0.88));
    color: #00ff88;
    border-color: #00ff88;
  }
  .adminBtnStyle:hover {
    box-shadow: 0 0 15px rgba(0, 255, 136, 0.65);
    background: #00ff88;
    color: #090418;
  }

  .modalOverlay {
    display: none;
    position: absolute;
    inset: 0;
    background: rgba(6, 3, 18, 0.92);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    z-index: 25;
    padding: 16px 20px;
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
    border-bottom: 1px solid rgba(255, 255, 255, 0.15);
    padding-bottom: 10px;
    gap: 8px;
  }
  .modalTitle {
    font-family: 'Orbitron', sans-serif;
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 0.8px;
    color: #ffd900;
    text-shadow: 0 0 12px rgba(255, 217, 0, 0.45);
  }
  .closeModalBtn {
    background: linear-gradient(135deg, #ff2666, #cc0044);
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.25);
    border-radius: 8px;
    padding: 6px 14px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 700;
    cursor: pointer;
    font-size: 11px;
    flex-shrink: 0;
  }

  .shopGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin: 10px 0;
    flex: 1;
  }
  .shopCard {
    background: linear-gradient(165deg, rgba(32, 18, 74, 0.85), rgba(16, 9, 41, 0.92));
    border: 1px solid rgba(140, 51, 255, 0.55);
    border-radius: 12px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.35);
  }
  .shopCard.vipCard {
    border: 1.5px solid #ffd900;
    background: linear-gradient(160deg, rgba(74, 45, 4, 0.9), rgba(26, 15, 61, 0.95));
    box-shadow: 0 0 20px rgba(255, 217, 0, 0.2);
  }
  .cardBadge {
    font-family: 'Orbitron', sans-serif;
    font-size: 8.5px;
    font-weight: 800;
    text-transform: uppercase;
    padding: 3px 7px;
    border-radius: 6px;
    display: inline-block;
    width: fit-content;
    margin-bottom: 5px;
  }
  .cardTitle {
    font-family: 'Orbitron', sans-serif;
    font-size: 12.5px;
    font-weight: 800;
    color: #ffffff;
    margin-bottom: 3px;
  }
  .cardDesc {
    font-size: 12px;
    color: #cfc6f5;
    line-height: 1.25;
  }
  .buyBtn {
    margin-top: 8px;
    width: 100%;
    padding: 7px 0;
    border-radius: 8px;
    border: none;
    font-family: 'Orbitron', sans-serif;
    font-weight: 800;
    font-size: 11px;
    cursor: pointer;
    background: linear-gradient(90deg, #00ff88, #00ccaa);
    color: #070312;
  }
  .buyBtn.vipBuy {
    background: linear-gradient(90deg, #ffd900, #ff9900);
    color: #070312;
  }
  .buyBtn.owned {
    background: rgba(43, 34, 74, 0.8);
    color: #00ff88;
    border: 1px solid #00ff88;
    cursor: default;
  }

  .actionBar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    background: rgba(18, 11, 46, 0.9);
    border: 1px solid rgba(0, 242, 255, 0.45);
    border-radius: 10px;
    padding: 8px 12px;
  }
  .textInput {
    background: rgba(8, 4, 22, 0.9);
    border: 1px solid #8c33ff;
    border-radius: 7px;
    color: #ffffff;
    padding: 6px 10px;
    font-family: 'Orbitron', sans-serif;
    font-size: 11.5px;
    font-weight: 700;
    width: 170px;
    text-transform: uppercase;
    user-select: text;
    -webkit-user-select: text;
  }
  .actionBtn {
    background: linear-gradient(90deg, #00f2ff, #0099ff);
    color: #070312;
    border: none;
    border-radius: 7px;
    padding: 7px 12px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 800;
    font-size: 11px;
    cursor: pointer;
  }

  .lbTable {
    width: 100%;
    border-collapse: collapse;
    margin: 8px 0;
    font-size: 13.5px;
  }
  .lbTable th {
    text-align: left;
    padding: 8px 12px;
    font-family: 'Orbitron', sans-serif;
    color: #00f2ff;
    border-bottom: 1.5px solid rgba(140, 51, 255, 0.6);
    font-size: 11px;
  }
  .lbTable td {
    padding: 8px 12px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  }
  .lbRowMe {
    background: linear-gradient(90deg, rgba(0, 255, 136, 0.18), rgba(0, 242, 255, 0.08));
    color: #00ff88;
    font-weight: 700;
  }
  .playCompBtn {
    background: linear-gradient(90deg, #ff44cc, #ff2666);
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 8px 16px;
    font-family: 'Orbitron', sans-serif;
    font-weight: 800;
    font-size: 11.5px;
    cursor: pointer;
    box-shadow: 0 0 15px rgba(255, 68, 204, 0.45);
  }
  .adminPanelGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin: 10px 0;
  }
  .adminStatBox {
    background: linear-gradient(160deg, rgba(16, 42, 48, 0.85), rgba(14, 10, 36, 0.95));
    border: 1px solid rgba(0, 255, 136, 0.55);
    border-radius: 12px;
    padding: 14px;
  }
  .adminStatLabel {
    font-size: 11.5px;
    color: #b8c4e0;
    text-transform: uppercase;
    letter-spacing: 0.6px;
  }
  .adminStatVal {
    font-family: 'Orbitron', sans-serif;
    font-size: 24px;
    font-weight: 900;
    color: #00ff88;
    margin-top: 4px;
    text-shadow: 0 0 12px rgba(0, 255, 136, 0.45);
  }
  .onlineListBox {
    background: rgba(14, 9, 36, 0.9);
    border: 1px solid rgba(0, 242, 255, 0.35);
    border-radius: 10px;
    padding: 10px 14px;
    font-size: 13px;
    color: #d8d0ff;
    max-height: 115px;
    overflow-y: auto;
  }

  @media (max-width: 900px) {
    #gameWrapper {
      width: 100vw;
      height: 100vh;
      max-width: 100vw;
      max-height: 100vh;
      border-radius: 0;
      border-left: none;
      border-right: none;
    }
    .topControls {
      top: 6px;
      right: 6px;
      gap: 4px;
      max-width: 74%;
    }
    .hudBtn {
      padding: 4px 7px;
      font-size: 9.5px;
    }
    .shopGrid, .adminPanelGrid {
      grid-template-columns: repeat(2, 1fr);
    }
    .modalTitle {
      font-size: 13px;
    }
  }

  @media (max-width: 520px) {
    .shopGrid, .adminPanelGrid {
      grid-template-columns: 1fr;
    }
  }
</style>
</head>
<body tabindex="0">

<div id="gameWrapper" tabindex="0">
  <div class="topControls">
    <button id="compBtn" class="hudBtn compBtnStyle" tabindex="-1">🏆 COMPÉTITION</button>
    <button id="shopBtn" class="hudBtn shopBtnStyle" tabindex="-1">🛒 BOUTIQUE</button>
    <button id="adminBtn" class="hudBtn adminBtnStyle" tabindex="-1">📊 ADMIN</button>
    <button id="diffBtn" class="hudBtn" tabindex="-1">🟢 ÉTAPE 1</button>
    <button id="skinBtn" class="hudBtn" tabindex="-1">🎨 SKIN 1/16</button>
    <button id="soundBtn" class="hudBtn" tabindex="-1">🔊</button>
  </div>

  <!-- MODALE ADMIN (JOUEURS EN LIGNE RÉELS VIA FIREBASE) -->
  <div id="adminOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle" style="color:#00ff88;">📊 TABLEAU ADMIN — JOUEURS EN LIGNE EN DIRECT</div>
      <button id="closeAdminBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div class="adminPanelGrid">
      <div class="adminStatBox">
        <div class="adminStatLabel">Joueurs en ligne (temps réel)</div>
        <div id="adminOnlineVal" class="adminStatVal">1</div>
      </div>
      <div class="adminStatBox">
        <div class="adminStatLabel">Parties lancées (ce navigateur)</div>
        <div id="adminRunsVal" class="adminStatVal">0</div>
      </div>
      <div class="adminStatBox">
        <div class="adminStatLabel">Sessions ouvertes (ce navigateur)</div>
        <div id="adminSessionsVal" class="adminStatVal">1</div>
      </div>
    </div>

    <div id="adminPlayersList" class="onlineListBox">Chargement des joueurs actifs...</div>

    <div class="actionBar" style="border-color:#00ff88;">
      <span id="adminSyncStatus" style="font-size:12px; color:#cfc6f5;">Base : cyber-dash-live (actifs &lt; 30s)</span>
      <button id="refreshAdminBtn" class="actionBtn" style="background:#00ff88; color:#090418;">↻ ACTUALISER</button>
    </div>
  </div>

  <!-- MODALE COMPÉTITION -->
  <div id="compOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle" style="color:#ff44cc;">🏆 ARÈNE COMPÉTITION (RÈGLES STRICTES)</div>
      <button id="closeCompBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div style="overflow-y:auto; flex:1;">
      <table class="lbTable">
        <thead>
          <tr>
            <th>RANG</th>
            <th>JOUEUR</th>
            <th>RANG LIGUE</th>
            <th>RECORD</th>
          </tr>
        </thead>
        <tbody id="lbBody"></tbody>
      </table>
    </div>

    <div class="actionBar" style="border-color:#ff44cc;">
      <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
        <span style="font-size:12.5px; color:#ff44cc; font-weight:bold;">👤 Ton Pseudo :</span>
        <input id="playerNameInput" class="textInput" style="width:155px;" type="text" maxlength="14" placeholder="TON PSEUDO" />
        <button id="saveNameBtn" class="actionBtn" style="background:linear-gradient(90deg, #ff44cc, #ff2666); color:#fff;">ENREGISTRER</button>
      </div>
      <button id="launchCompBtn" class="playCompBtn">⚔️ LANCER COMPÉTITION</button>
    </div>
  </div>

  <!-- MODALE BOUTIQUE PREMIUM -->
  <div id="shopOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle">🛒 BOUTIQUE VIP &amp; SKINS EXCLUSIFS</div>
      <button id="closeShopBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div id="shopGrid" class="shopGrid"></div>

    <div class="actionBar">
      <div style="display:flex; align-items:center; gap:6px;">
        <span style="font-size:12px; color:#00f2ff; font-weight:bold;">🔑 Code :</span>
        <input id="redeemInput" class="textInput" type="text" placeholder="VIP-OMEGA-2026" />
        <button id="redeemBtn" class="actionBtn">OK</button>
      </div>
      <span id="redeemMsg" style="font-size:12px; font-weight:bold; color:#ffd900;">Entrez le code reçu après paiement</span>
    </div>
  </div>

  <canvas id="gameCanvas" width="960" height="540" tabindex="0"></canvas>
</div>

<script>
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const gameWrapper = document.getElementById('gameWrapper');

const compBtn = document.getElementById('compBtn');
const compOverlay = document.getElementById('compOverlay');
const closeCompBtn = document.getElementById('closeCompBtn');
const lbBody = document.getElementById('lbBody');
const playerNameInput = document.getElementById('playerNameInput');
const saveNameBtn = document.getElementById('saveNameBtn');
const launchCompBtn = document.getElementById('launchCompBtn');

const shopBtn = document.getElementById('shopBtn');
const shopOverlay = document.getElementById('shopOverlay');
const closeShopBtn = document.getElementById('closeShopBtn');
const shopGrid = document.getElementById('shopGrid');
const redeemInput = document.getElementById('redeemInput');
const redeemBtn = document.getElementById('redeemBtn');
const redeemMsg = document.getElementById('redeemMsg');

const adminBtn = document.getElementById('adminBtn');
const adminOverlay = document.getElementById('adminOverlay');
const closeAdminBtn = document.getElementById('closeAdminBtn');
const refreshAdminBtn = document.getElementById('refreshAdminBtn');
const adminOnlineVal = document.getElementById('adminOnlineVal');
const adminRunsVal = document.getElementById('adminRunsVal');
const adminSessionsVal = document.getElementById('adminSessionsVal');
const adminPlayersList = document.getElementById('adminPlayersList');
const adminSyncStatus = document.getElementById('adminSyncStatus');

const diffBtn = document.getElementById('diffBtn');
const skinBtn = document.getElementById('skinBtn');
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
setTimeout(ensureGameFocus, 150);

const STARS = Array.from({ length: 48 }, () => ({
  x: Math.random() * canvas.width,
  y: CEIL_Y + 10 + Math.random() * (FLOOR_Y - CEIL_Y - 20),
  r: Math.random() * 1.8 + 0.6,
  phase: Math.random() * Math.PI * 2,
  speedMult: 0.12 + Math.random() * 0.25
}));

const SKYLINE = Array.from({ length: 18 }, (_, i) => ({
  x: i * 68,
  w: 44 + (i % 3) * 14,
  h: 55 + ((i * 37) % 95)
}));

let totalRunsPlayed = parseInt(localStorage.getItem('cyber_dash_runs_v1') || '0', 10);
let sessionCount = parseInt(localStorage.getItem('cyber_dash_sessions_v1') || '0', 10) + 1;
localStorage.setItem('cyber_dash_sessions_v1', String(sessionCount));

let playerPseudo = localStorage.getItem('cyber_dash_pseudo_v1') || 'TOI (JOUEUR)';
let bestCompScore = parseInt(localStorage.getItem('cyber_dash_comp_best_v1') || '0', 10);

const FIREBASE_DB_URL = 'https://cyber-dash-live-default-rtdb.firebaseio.com';
let realOnlineCount = 1;
let activePlayersList = [];
let onlineSyncOk = false;

const myPresenceId = sessionStorage.getItem('cyber_dash_pid') || ('p_' + Math.random().toString(36).slice(2, 10));
sessionStorage.setItem('cyber_dash_pid', myPresenceId);

function renderAdminModal() {
  adminOnlineVal.textContent = String(realOnlineCount);
  adminRunsVal.textContent = String(totalRunsPlayed);
  adminSessionsVal.textContent = String(sessionCount);

  if (activePlayersList.length > 0) {
    adminPlayersList.innerHTML = activePlayersList
      .map(p => `• <strong>${p.pseudo}</strong> <span style="color:#00f2ff;">(${p.id === myPresenceId ? 'toi' : 'en ligne'})</span>`)
      .join('<br>');
  } else {
    adminPlayersList.textContent = '1 joueur actif (toi)';
  }

  adminSyncStatus.textContent = onlineSyncOk
    ? 'Connecté à Firebase Realtime Database (actifs < 30s)'
    : 'Synchronisation Firebase en cours...';
}

async function syncRealOnlinePlayers() {
  const now = Date.now();
  const activeWindowMs = 30000;

  try {
    await fetch(`${FIREBASE_DB_URL}/online/${myPresenceId}.json`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ pseudo: playerPseudo, lastSeen: now })
    });

    const res = await fetch(`${FIREBASE_DB_URL}/online.json`);
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const data = await res.json();

    const alive = [];
    if (data && typeof data === 'object') {
      for (const [id, info] of Object.entries(data)) {
        if (info && typeof info.lastSeen === 'number' && (now - info.lastSeen) <= activeWindowMs) {
          alive.push({
            id,
            pseudo: (info.pseudo || 'JOUEUR').toString().slice(0, 16)
          });
        } else {
          fetch(`${FIREBASE_DB_URL}/online/${id}.json`, { method: 'DELETE' }).catch(() => {});
        }
      }
    }

    activePlayersList = alive;
    realOnlineCount = Math.max(1, alive.length);
    onlineSyncOk = true;
  } catch (err) {
    onlineSyncOk = false;
    realOnlineCount = Math.max(1, realOnlineCount);
  }

  if (adminOverlay.classList.contains('open')) {
    renderAdminModal();
  }
}

syncRealOnlinePlayers();
setInterval(syncRealOnlinePlayers, 10000);

window.addEventListener('pagehide', () => {
  try {
    navigator.sendBeacon?.(`${FIREBASE_DB_URL}/online/${myPresenceId}.json?x-http-method-override=DELETE`, '');
  } catch (e) {}
});

function getLeagueRank(score) {
  if (score >= 4500) return '👑 GRAND MAÎTRE';
  if (score >= 3000) return '💎 DIAMANT';
  if (score >= 1800) return '🥇 OR';
  if (score >= 900)  return '🥈 ARGENT';
  return '🥉 BRONZE';
}

function renderCompetitionModal() {
  playerNameInput.value = playerPseudo;
  lbBody.innerHTML = `
    <tr class="lbRowMe">
      <td>#1</td>
      <td>${playerPseudo}</td>
      <td>${getLeagueRank(bestCompScore)}</td>
      <td><strong>${bestCompScore} pts</strong></td>
    </tr>
  `;
}

const SHOP_ITEMS = [
  {
    id: 'VIP_PASS',
    type: 'VIP',
    badge: '👑 OFFRE POPULAIRE',
    badgeBg: '#ffd900',
    badgeColor: '#090418',
    title: 'PASS VIP ÉTERNEL',
    desc: 'XP ×2 à vie + Bouclier au départ + Skin EMPÉREUR VIP exclusif !',
    priceLabel: '4,99 €',
    secretCode: 'VIP-OMEGA-2026',
    paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_TROU_NOIR',
    type: 'EXCLUSIVE_SKIN',
    skinId: 'TROU_NOIR',
    badge: '🌌 SKIN EXCLUSIF',
    badgeBg: '#b366ff',
    badgeColor: '#ffffff',
    title: 'TROU NOIR SUPRÊME',
    desc: 'Skin collector exclusif avec vortex gravitationnel animé.',
    priceLabel: '2,99 €',
    secretCode: 'BLACKHOLE-99',
    paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_ZEUS',
    type: 'EXCLUSIVE_SKIN',
    skinId: 'ZEUS_FOUDRE',
    badge: '⚡ SKIN EXCLUSIF',
    badgeBg: '#00f2ff',
    badgeColor: '#090418',
    title: 'ZEUS FOUDRE DIVINE',
    desc: 'Skin collector exclusif avec éclairs haute tension permanents.',
    priceLabel: '3,49 €',
    secretCode: 'ZEUS-BOLT-77',
    paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_LEVIATHAN',
    type: 'EXCLUSIVE_SKIN',
    skinId: 'LEVIATHAN_OR',
    badge: '🐲 ÉDITION LIMITÉE',
    badgeBg: '#ff9900',
    badgeColor: '#090418',
    title: 'LÉVIATHAN D’OR PUR',
    desc: 'Dragon impérial forgé en or massif avec aura royale dorée.',
    priceLabel: '3,99 €',
    secretCode: 'DRAGON-GOLD-88',
    paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'XP_PACK_5000',
    type: 'XP_PACK',
    xpAmount: 5000,
    badge: '⚡ PACK DÉMARRAGE',
    badgeBg: '#00ff88',
    badgeColor: '#090418',
    title: '+5 000 XP INSTANTANÉS',
    desc: 'Débloque immédiatement plusieurs skins de la collection XP !',
    priceLabel: '1,99 €',
    secretCode: 'XP5000-BOOST',
    paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'XP_PACK_15000',
    type: 'XP_PACK',
    xpAmount: 15000,
    badge: '🔥 MÉGA PACK XP',
    badgeBg: '#ff2666',
    badgeColor: '#ffffff',
    title: '+15 000 XP INSTANTANÉS',
    desc: 'Propulse ton compte vers les skins légendaires en un clic !',
    priceLabel: '4,49 €',
    secretCode: 'XP15000-MAX',
    paymentUrl: 'https://gumroad.com'
  }
];

const STAGES = [
  { id: 'ETAPE_1',     label: 'ÉTAPE 1 : INITIATION',         shortLabel: 'ÉTAPE 1',     icon: '🟢', color: '#00ff88', baseSpeed: 6.8,  accel: 0.0008, spawnGap: 390, maxSpikes: 1, shieldRate: 0.20, turboRate: 0.00, laserRate: 0.00, magnetRate: 0.00, mult: 1.0, goalDist: 350,  flightMode: 'NONE',  isComp: false, desc: 'Pics simples — Touche l’écran ou ESPACE pour inverser la gravité !' },
  { id: 'ETAPE_2',     label: 'ÉTAPE 2 : DOUBLE PICS',        shortLabel: 'ÉTAPE 2',     icon: '🟡', color: '#ffd900', baseSpeed: 7.4,  accel: 0.0010, spawnGap: 370, maxSpikes: 2, shieldRate: 0.18, turboRate: 0.00, laserRate: 0.00, magnetRate: 0.00, mult: 1.2, goalDist: 500,  flightMode: 'NONE',  isComp: false, desc: 'Paires de pics collés et blocs néon.' },
  { id: 'ETAPE_3',     label: 'ÉTAPE 3 : TURBO BOOST',        shortLabel: 'ÉTAPE 3',     icon: '🟠', color: '#ff9900', baseSpeed: 7.8,  accel: 0.0011, spawnGap: 355, maxSpikes: 2, shieldRate: 0.16, turboRate: 0.35, laserRate: 0.00, magnetRate: 0.00, mult: 1.5, goalDist: 650,  flightMode: 'NONE',  isComp: false, desc: 'Passe sur les PADS TURBO ⚡ pour accélérer !' },
  { id: 'ETAPE_4',     label: 'ÉTAPE 4 : TRIPLE PICS',        shortLabel: 'ÉTAPE 4',     icon: '🔴', color: '#ff2666', baseSpeed: 8.3,  accel: 0.0012, spawnGap: 345, maxSpikes: 3, shieldRate: 0.14, turboRate: 0.25, laserRate: 0.00, magnetRate: 0.00, mult: 1.8, goalDist: 800,  flightMode: 'NONE',  isComp: false, desc: 'Séries de 3 pics Geometry Dash — Réflexes requis !' },
  { id: 'ETAPE_5',     label: 'ÉTAPE 5 : ENVOL LASER 🚀',     shortLabel: 'ÉTAPE 5',     icon: '🟣', color: '#b366ff', baseSpeed: 8.7,  accel: 0.0013, spawnGap: 340, maxSpikes: 2, shieldRate: 0.14, turboRate: 0.22, laserRate: 0.34, magnetRate: 0.00, mult: 2.1, goalDist: 950,  flightMode: 'MIXED', isComp: false, desc: 'Lasers + Portail FLYING 🚀 (Maintiens le doigt / ESPACE pour voler) !' },
  { id: 'ETAPE_6',     label: 'ÉTAPE 6 : ESCADRILLE 🚀',      shortLabel: 'ÉTAPE 6',     icon: '🔵', color: '#00f2ff', baseSpeed: 9.0,  accel: 0.0014, spawnGap: 335, maxSpikes: 3, shieldRate: 0.14, turboRate: 0.20, laserRate: 0.00, magnetRate: 0.24, mult: 2.5, goalDist: 1150, flightMode: 'FULL',  isComp: false, desc: '100% MODE FLYING 🚀 + AIMANT 🧲 — Slalome entre les piliers !' },
  { id: 'ETAPE_7',     label: 'ÉTAPE 7 : PLUIE DE PICS 🚀',   shortLabel: 'ÉTAPE 7',     icon: '🌪️', color: '#ff5588', baseSpeed: 9.4,  accel: 0.0015, spawnGap: 325, maxSpikes: 3, shieldRate: 0.12, turboRate: 0.35, laserRate: 0.20, magnetRate: 0.22, mult: 2.9, goalDist: 1350, flightMode: 'MIXED', isComp: false, desc: 'Alternance rapide Gravité & Flying 🚀 avec turbos !' },
  { id: 'ETAPE_8',     label: 'ÉTAPE 8 : TEMPÊTE VOLANTE 🚀', shortLabel: 'ÉTAPE 8',     icon: '⚡', color: '#ff00ff', baseSpeed: 9.8,  accel: 0.0016, spawnGap: 315, maxSpikes: 3, shieldRate: 0.12, turboRate: 0.30, laserRate: 0.36, magnetRate: 0.24, mult: 3.3, goalDist: 1550, flightMode: 'MIXED', isComp: false, desc: 'Lasers fréquents, triples pics et mines spatiales 🚀 !' },
  { id: 'ETAPE_9',     label: 'ÉTAPE 9 : CITADELLE CYBER 🚀', shortLabel: 'ÉTAPE 9',     icon: '💎', color: '#00ffcc', baseSpeed: 10.3, accel: 0.0018, spawnGap: 310, maxSpikes: 3, shieldRate: 0.11, turboRate: 0.35, laserRate: 0.00, magnetRate: 0.26, mult: 3.8, goalDist: 1800, flightMode: 'FULL',  isComp: false, desc: '100% FLYING 🚀 (×3.8 pts) — Jackpot XP à l’arrivée !' },
  { id: 'ETAPE_10',    label: 'ÉTAPE 10 : LÉGENDE OMEGA 🚀',  shortLabel: 'ÉTAPE 10',    icon: '👑', color: '#ffd900', baseSpeed: 10.8, accel: 0.0020, spawnGap: 300, maxSpikes: 3, shieldRate: 0.10, turboRate: 0.40, laserRate: 0.36, magnetRate: 0.28, mult: 4.5, goalDist: 2100, flightMode: 'MIXED', isComp: false, desc: 'L’ÉPREUVE FINALE (×4.5 pts) — Gravité + Envol final 🚀 !' },
  { id: 'INFINI',      label: 'MODE INFINI 🚀',               shortLabel: 'INFINI',      icon: '♾️', color: '#00ff88', baseSpeed: 8.5,  accel: 0.0015, spawnGap: 325, maxSpikes: 3, shieldRate: 0.13, turboRate: 0.28, laserRate: 0.25, magnetRate: 0.24, mult: 2.0, goalDist: null, flightMode: 'MIXED', isComp: false, desc: 'Survie infinie — Alterne entre Gravité et Flying 🚀 !' },
  { id: 'COMPETITION', label: 'ARÈNE COMPÉTITION 🏆',         shortLabel: 'COMPÉTITION', icon: '🏆', color: '#ff44cc', baseSpeed: 9.0,  accel: 0.0019, spawnGap: 315, maxSpikes: 3, shieldRate: 0.00, turboRate: 0.25, laserRate: 0.30, magnetRate: 0.00, mult: 3.5, goalDist: null, flightMode: 'MIXED', isComp: true,  desc: 'RÈGLES STRICTES (Sans bouclier au départ) — Bat ton record !' }
];

const COMP_STAGE_INDEX = STAGES.findIndex(s => s.id === 'COMPETITION');

const SKINS = [
  { id: 'CARRE_CYBER',   name: 'CARRÉ CYBER',       xpReq: 0,     exclusive: false, color: '#00f2ff', accent: '#ffffff', trail: 'rgba(0, 242, 255, 0.35)' },
  { id: 'ORBE_PLASMA',   name: 'ORBE PLASMA',       xpReq: 500,   exclusive: false, color: '#00ff88', accent: '#ccffea', trail: 'rgba(0, 255, 136, 0.35)' },
  { id: 'FLECHE_SUP',    name: 'FLÈCHE SUPERSONIC', xpReq: 1200,  exclusive: false, color: '#ff2666', accent: '#ffd6e2', trail: 'rgba(255, 38, 102, 0.35)' },
  { id: 'CRISTAL_PRISM', name: 'CRISTAL PRISME',    xpReq: 2200,  exclusive: false, color: '#38b6ff', accent: '#ffffff', trail: 'rgba(56, 182, 255, 0.36)' },
  { id: 'SHURIKEN',      name: 'ÉTOILE NINJA',      xpReq: 3500,  exclusive: false, color: '#b366ff', accent: '#f0e0ff', trail: 'rgba(179, 102, 255, 0.38)' },
  { id: 'TRIDENT',       name: 'TRIDENT NÉON',      xpReq: 5000,  exclusive: false, color: '#ff00aa', accent: '#ffe6f7', trail: 'rgba(255, 0, 170, 0.38)' },
  { id: 'TITAN_HEX',     name: 'BOUCLIER TITAN',    xpReq: 7000,  exclusive: false, color: '#ffaa00', accent: '#ffffff', trail: 'rgba(255, 170, 0, 0.38)' },
  { id: 'COURONNE',      name: 'COURONNE ROYALE',   xpReq: 9500,  exclusive: false, color: '#ffd900', accent: '#ffffff', trail: 'rgba(255, 217, 0, 0.40)' },
  { id: 'ECLIPSE',       name: 'ÉCLIPSE SOLAIRE',   xpReq: 12500, exclusive: false, color: '#ff5500', accent: '#ffd900', trail: 'rgba(255, 85, 0, 0.40)' },
  { id: 'DRAGON_CYBER',  name: 'DRAGON CYBER',      xpReq: 16000, exclusive: false, color: '#00ff66', accent: '#ff2666', trail: 'rgba(0, 255, 102, 0.40)' },
  { id: 'PHENIX',        name: 'PHÉNIX OMEGA',      xpReq: 20000, exclusive: false, color: '#ff7700', accent: '#00f2ff', trail: 'rgba(255, 119, 0, 0.42)' },
  { id: 'DIEU_COSMIQUE', name: 'DIEU COSMIQUE',     xpReq: 25000, exclusive: false, color: '#ffffff', accent: '#00f2ff', trail: 'rgba(255, 255, 255, 0.44)' },
  { id: 'EMPEREUR_VIP',  name: 'EMPÉREUR VIP 👑',   xpReq: 0,     exclusive: true,  shopLabel: 'Pass VIP (4,99 €)',    color: '#ffd900', accent: '#ff2666', trail: 'rgba(255, 217, 0, 0.46)' },
  { id: 'TROU_NOIR',     name: 'TROU NOIR 🌌',      xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (2,99 €)',    color: '#b366ff', accent: '#00f2ff', trail: 'rgba(179, 102, 255, 0.46)' },
  { id: 'ZEUS_FOUDRE',   name: 'ZEUS FOUDRE ⚡',    xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (3,49 €)',    color: '#00f2ff', accent: '#ffd900', trail: 'rgba(0, 242, 255, 0.46)' },
  { id: 'LEVIATHAN_OR',  name: 'LÉVIATHAN OR 🐲',   xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (3,99 €)',    color: '#ffaa00', accent: '#ffffff', trail: 'rgba(255, 170, 0, 0.48)' }
];

const THEMES = [
  { name: 'VIOLET CYBER',   bgTop: '#070314', bgBot: '#190a42', wall: '#160d36', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.22)' },
  { name: 'ROUGE CRIMSON',  bgTop: '#12030b', bgBot: '#380920', wall: '#2b091b', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.22)' },
  { name: 'VERT MATRIX',    bgTop: '#02120d', bgBot: '#083628', wall: '#07291f', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.22)' },
  { name: 'OR SOLAIRE',     bgTop: '#140c02', bgBot: '#382206', wall: '#2b1b06', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.22)' },
  { name: 'BLEU ABYSSE',    bgTop: '#030c1a', bgBot: '#092447', wall: '#091f3b', neon: '#00f2ff', grid: 'rgba(0, 242, 255, 0.22)' },
  { name: 'ROSE SYNTHWAVE', bgTop: '#14031a', bgBot: '#3b094a', wall: '#2e083b', neon: '#ff44cc', grid: 'rgba(255, 68, 204, 0.22)' }
];

let totalXP = parseInt(localStorage.getItem('cyber_dash_xp_v2') || '0', 10);
let isVIP = localStorage.getItem('cyber_dash_vip_v1') === 'true';
let ownedExclusiveSkins = JSON.parse(localStorage.getItem('cyber_dash_excl_skins_v1') || '{}');
let usedCodes = JSON.parse(localStorage.getItem('cyber_dash_used_codes_v1') || '{}');
if (isVIP) ownedExclusiveSkins['EMPEREUR_VIP'] = true;

let skinIndex = parseInt(localStorage.getItem('cyber_dash_selected_skin_v2') || '0', 10);
if (skinIndex < 0 || skinIndex >= SKINS.length) skinIndex = 0;

let records = JSON.parse(localStorage.getItem('cyber_dash_10stages_rec') || '{}');
let completedLevels = JSON.parse(localStorage.getItem('cyber_dash_10stages_win') || '{}');

let stageIndex = 0;
let soundOn = true;
let state = 'MENU';

let scoreBonus = 0;
let distance = 0;
let speed = 6.8;
let gridX = 0;
let shakeTime = 0;
let isNewRecord = false;
let globalAngle = 0;
let spawnTimer = 0;
let lastEarnedXP = 0;
let unlockBannerTimer = 0;
let lastUnlockedSkinName = '';
let finishPortal = null;

let currentThemeIndex = 0;
let colorFlashAlpha = 0;
let secondsToNextColor = 30;

let isFlying = false;
let isHoldingInput = false;
let modeBannerTimer = 0;
let modeBannerText = '';
let nextPortalDist = 0;
let turboTimer = 0;
let magnetTimer = 0;

const player = {
  x: 135,
  y: FLOOR_Y - 40,
  vy: 0,
  size: 40,
  inverted: false,
  jumpSpeed: 30,
  hasShield: false,
  trail: []
};

let obstacles = [];
let modePortals = [];
let turboPads = [];
let crystals = [];
let shields = [];
let magnets = [];
let particles = [];

let audioCtx = null;
function ensureAudioContext() {
  if (!soundOn) return null;
  try {
    if (!audioCtx) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      if (Ctx) audioCtx = new Ctx();
    }
    if (audioCtx && audioCtx.state === 'suspended') {
      audioCtx.resume().catch(() => {});
    }
  } catch (err) {
    audioCtx = null;
  }
  return audioCtx;
}

function playTone(freqStart, freqEnd, duration, type = 'sine', vol = 0.15, delay = 0) {
  if (!soundOn) return;
  const ctxAudio = ensureAudioContext();
  if (!ctxAudio) return;
  try {
    const startTime = ctxAudio.currentTime + delay;
    const osc = ctxAudio.createOscillator();
    const gain = ctxAudio.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freqStart, startTime);
    osc.frequency.exponentialRampToValueAtTime(Math.max(40, freqEnd), startTime + duration);
    gain.gain.setValueAtTime(vol, startTime);
    gain.gain.exponentialRampToValueAtTime(0.001, startTime + duration);
    osc.connect(gain);
    gain.connect(ctxAudio.destination);
    osc.start(startTime);
    osc.stop(startTime + duration);
  } catch (err) {}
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

function isAnyModalOpen() {
  return shopOverlay.classList.contains('open') || compOverlay.classList.contains('open') || adminOverlay.classList.contains('open');
}

function closeAllModals() {
  shopOverlay.classList.remove('open');
  compOverlay.classList.remove('open');
  adminOverlay.classList.remove('open');
}

adminBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  isHoldingInput = false;
  closeAllModals();
  renderAdminModal();
  adminOverlay.classList.add('open');
  syncRealOnlinePlayers();
  playTone(500, 750, 0.1, 'triangle', 0.12);
});

closeAdminBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  adminOverlay.classList.remove('open');
  ensureGameFocus();
});

refreshAdminBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  syncRealOnlinePlayers();
  playTone(600, 900, 0.08, 'sine', 0.12);
});

compBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  isHoldingInput = false;
  closeAllModals();
  renderCompetitionModal();
  compOverlay.classList.add('open');
  playTone(520, 780, 0.12, 'triangle', 0.14);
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
    syncRealOnlinePlayers();
    playTone(600, 900, 0.1, 'sine', 0.14);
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

function isSkinUnlocked(skin) {
  if (skin.exclusive) return !!ownedExclusiveSkins[skin.id];
  return totalXP >= skin.xpReq;
}

function renderShop() {
  shopGrid.innerHTML = '';
  SHOP_ITEMS.forEach(item => {
    const card = document.createElement('div');
    card.className = 'shopCard' + (item.type === 'VIP' ? ' vipCard' : '');

    let isOwned = false;
    if (item.type === 'VIP' && isVIP) isOwned = true;
    if (item.type === 'EXCLUSIVE_SKIN' && ownedExclusiveSkins[item.skinId]) isOwned = true;

    card.innerHTML = `
      <div>
        <div class="cardBadge" style="background:${item.badgeBg}; color:${item.badgeColor};">${item.badge}</div>
        <div class="cardTitle">${item.title}</div>
        <div class="cardDesc">${item.desc}</div>
      </div>
      <button class="buyBtn ${item.type === 'VIP' ? 'vipBuy' : ''} ${isOwned ? 'owned' : ''}" ${isOwned ? 'disabled' : ''}>
        ${isOwned ? '✓ DÉJÀ ACTIVÉ' : `💳 ACHETER — ${item.priceLabel}`}
      </button>
    `;

    const btn = card.querySelector('button');
    if (!isOwned) {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        window.open(item.paymentUrl, '_blank');
        redeemMsg.style.color = '#00f2ff';
        redeemMsg.textContent = 'Page ouverte ! Copie ton code reçu et active-le.';
      });
    }
    shopGrid.appendChild(card);
  });
}

redeemBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const code = redeemInput.value.trim().toUpperCase();
  if (!code) return;

  const matched = SHOP_ITEMS.find(it => it.secretCode.toUpperCase() === code);
  if (!matched) {
    redeemMsg.style.color = '#ff2666';
    redeemMsg.textContent = '❌ Code invalide.';
    playTone(200, 140, 0.15, 'sawtooth', 0.12);
    return;
  }

  if (matched.type === 'XP_PACK' && usedCodes[code]) {
    redeemMsg.style.color = '#ff9900';
    redeemMsg.textContent = '⚠️ Code déjà utilisé.';
    return;
  }

  if (matched.type === 'VIP') {
    isVIP = true;
    localStorage.setItem('cyber_dash_vip_v1', 'true');
    ownedExclusiveSkins['EMPEREUR_VIP'] = true;
    localStorage.setItem('cyber_dash_excl_skins_v1', JSON.stringify(ownedExclusiveSkins));
    skinIndex = SKINS.findIndex(s => s.id === 'EMPEREUR_VIP');
    localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex);
    lastUnlockedSkinName = 'PASS VIP + EMPÉREUR VIP 👑';
    unlockBannerTimer = 220;
  } else if (matched.type === 'EXCLUSIVE_SKIN') {
    ownedExclusiveSkins[matched.skinId] = true;
    localStorage.setItem('cyber_dash_excl_skins_v1', JSON.stringify(ownedExclusiveSkins));
    const idx = SKINS.findIndex(s => s.id === matched.skinId);
    if (idx !== -1) {
      skinIndex = idx;
      localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex);
      lastUnlockedSkinName = SKINS[idx].name;
      unlockBannerTimer = 220;
    }
  } else if (matched.type === 'XP_PACK') {
    usedCodes[code] = true;
    localStorage.setItem('cyber_dash_used_codes_v1', JSON.stringify(usedCodes));
    addXP(matched.xpAmount, true);
    lastUnlockedSkinName = `+${matched.xpAmount} XP AJOUTÉS !`;
    unlockBannerTimer = 200;
  }

  playVictoryFanfare();
  updateSkinButtonUI();
  renderShop();
  redeemInput.value = '';
  redeemMsg.style.color = '#00ff88';
  redeemMsg.textContent = `✅ ACTIVÉ : ${matched.title} !`;
});

shopBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  isHoldingInput = false;
  closeAllModals();
  renderShop();
  shopOverlay.classList.add('open');
  playTone(480, 720, 0.1, 'triangle', 0.12);
});

closeShopBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  shopOverlay.classList.remove('open');
  ensureGameFocus();
});

function addXP(amount, skipVipMultiplier = false) {
  if (amount <= 0) return 0;
  const finalGain = (isVIP && !skipVipMultiplier) ? amount * 2 : amount;
  const oldXP = totalXP;
  totalXP += finalGain;
  localStorage.setItem('cyber_dash_xp_v2', totalXP);

  for (let i = 0; i < SKINS.length; i++) {
    if (!SKINS[i].exclusive && oldXP < SKINS[i].xpReq && totalXP >= SKINS[i].xpReq) {
      lastUnlockedSkinName = SKINS[i].name;
      unlockBannerTimer = 210;
      skinIndex = i;
      localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex);
      updateSkinButtonUI();
      playUnlockSound();
    }
  }
  return finalGain;
}

function getNextLockedSkin() {
  for (let i = 0; i < SKINS.length; i++) {
    if (!SKINS[i].exclusive && totalXP < SKINS[i].xpReq) return SKINS[i];
  }
  return null;
}

function getUnlockedSkinCount() {
  let count = 0;
  for (let i = 0; i < SKINS.length; i++) {
    if (isSkinUnlocked(SKINS[i])) count++;
  }
  return count;
}

function getCompletedCount() {
  let count = 0;
  for (let i = 0; i < 10; i++) {
    if (completedLevels[STAGES[i].id]) count++;
  }
  return count;
}

function isMobileScreen() {
  return window.innerWidth <= 900;
}

function updateDiffButtonUI() {
  const s = STAGES[stageIndex];
  const star = completedLevels[s.id] ? ' ⭐' : '';
  const text = isMobileScreen() ? s.shortLabel : s.label;
  diffBtn.textContent = `${s.icon} ${text}${star}`;
  diffBtn.style.borderColor = s.color;
  diffBtn.style.color = s.color;
}

function updateSkinButtonUI() {
  const s = SKINS[skinIndex];
  const unlocked = isSkinUnlocked(s);
  const num = `${skinIndex + 1}/${SKINS.length}`;
  if (unlocked) {
    skinBtn.textContent = isMobileScreen() ? `🎨 ${num}` : `🎨 SKIN ${num} : ${s.name}`;
    skinBtn.style.borderColor = s.color;
    skinBtn.style.color = s.color;
  } else {
    const reqText = s.exclusive ? s.shopLabel : `${s.xpReq} XP`;
    skinBtn.textContent = isMobileScreen() ? `🔒 ${num}` : `🔒 ${num} ${s.name} (${reqText})`;
    skinBtn.style.borderColor = '#888888';
    skinBtn.style.color = '#aaaaaa';
  }
}

window.addEventListener('resize', () => {
  updateDiffButtonUI();
  updateSkinButtonUI();
});

updateDiffButtonUI();
updateSkinButtonUI();

diffBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  stageIndex = (stageIndex + 1) % STAGES.length;
  updateDiffButtonUI();
  playTone(380 + stageIndex * 55, 580 + stageIndex * 65, 0.1, 'triangle', 0.12);
  if (state === 'JEU' || state === 'VICTORY') startGame();
  ensureGameFocus();
});

skinBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  skinIndex = (skinIndex + 1) % SKINS.length;
  updateSkinButtonUI();
  if (isSkinUnlocked(SKINS[skinIndex])) {
    localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex);
    playTone(540, 820, 0.08, 'sine', 0.12);
  } else {
    playTone(220, 160, 0.1, 'sawtooth', 0.1);
  }
  ensureGameFocus();
});

soundBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  soundOn = !soundOn;
  soundBtn.textContent = soundOn ? '🔊' : '🔇';
  if (soundOn) ensureAudioContext();
  ensureGameFocus();
});

function getActiveSkin() {
  if (isSkinUnlocked(SKINS[skinIndex])) return SKINS[skinIndex];
  for (let i = SKINS.length - 1; i >= 0; i--) {
    if (isSkinUnlocked(SKINS[i])) return SKINS[i];
  }
  return SKINS[0];
}

function pressInput() {
  if (isAnyModalOpen()) return;
  ensureGameFocus();
  ensureAudioContext();
  isHoldingInput = true;

  if (!isSkinUnlocked(SKINS[skinIndex])) {
    for (let i = SKINS.length - 1; i >= 0; i--) {
      if (isSkinUnlocked(SKINS[i])) {
        skinIndex = i;
        updateSkinButtonUI();
        break;
      }
    }
  }

  if (state === 'VICTORY') {
    if (stageIndex < STAGES.length - 1) {
      stageIndex++;
      updateDiffButtonUI();
    }
    startGame();
    return;
  }
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }
  if (state === 'JEU' && !isFlying) {
    const activeSkin = getActiveSkin();
    player.inverted = !player.inverted;
    spawnParticles(player.x + player.size / 2, player.y + player.size / 2, activeSkin.color, 12);
    playTone(player.inverted ? 350 : 600, player.inverted ? 750 : 280, 0.12, 'sine', 0.12);
  }
}

function releaseInput() {
  isHoldingInput = false;
}

canvas.addEventListener('pointerdown', (e) => {
  e.preventDefault();
  pressInput();
});

window.addEventListener('pointerup', () => releaseInput());
window.addEventListener('pointercancel', () => releaseInput());

function isActionKey(e) {
  return (
    e.code === 'Space' ||
    e.key === ' ' ||
    e.key === 'Spacebar' ||
    e.keyCode === 32 ||
    e.code === 'ArrowUp' ||
    e.code === 'ArrowDown' ||
    e.code === 'KeyW' ||
    e.code === 'KeyZ'
  );
}

document.addEventListener('keydown', (e) => {
  if (isAnyModalOpen()) return;
  if (isActionKey(e)) {
    e.preventDefault();
    e.stopPropagation();
    if (!e.repeat) pressInput();
    isHoldingInput = true;
  }
}, { capture: true });

document.addEventListener('keyup', (e) => {
  if (isActionKey(e)) {
    e.preventDefault();
    releaseInput();
  }
}, { capture: true });

function getCurrentScore() {
  const stg = STAGES[stageIndex];
  return Math.floor((distance + scoreBonus) * stg.mult);
}

function getProgressPercent() {
  const stg = STAGES[stageIndex];
  if (!stg.goalDist) return null;
  return Math.min(100, Math.floor((distance / stg.goalDist) * 100));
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
  const stg = STAGES[stageIndex];
  totalRunsPlayed += 1;
  localStorage.setItem('cyber_dash_runs_v1', String(totalRunsPlayed));

  state = 'JEU';
  scoreBonus = 0;
  distance = 0;
  speed = stg.baseSpeed;
  isNewRecord = false;
  spawnTimer = 0;
  finishPortal = null;
  lastEarnedXP = 0;
  turboTimer = 0;
  magnetTimer = 0;
  isHoldingInput = false;

  isFlying = (stg.flightMode === 'FULL');
  player.inverted = false;
  player.vy = 0;
  player.y = isFlying ? (canvas.height / 2 - player.size / 2) : (FLOOR_Y - player.size);
  player.hasShield = stg.isComp ? false : isVIP;
  player.trail = [];

  if (stg.isComp) {
    modeBannerText = '🏆 MODE COMPÉTITION — RÈGLES STRICTES (SANS BOUCLIER) !';
    modeBannerTimer = 160;
    nextPortalDist = 290;
  } else if (stg.flightMode === 'FULL') {
    modeBannerText = '🚀 MODE FLYING ACTIVÉ ! MAINTIENS LE DOIGT / ESPACE';
    modeBannerTimer = 170;
    nextPortalDist = 999999;
  } else if (stg.flightMode === 'MIXED') {
    modeBannerText = '';
    modeBannerTimer = 0;
    nextPortalDist = stg.goalDist ? Math.floor(stg.goalDist * 0.36) : 320;
  } else {
    modeBannerText = '';
    modeBannerTimer = 0;
    nextPortalDist = 999999;
  }

  obstacles = [];
  modePortals = [];
  turboPads = [];
  crystals = [];
  shields = [];
  magnets = [];
  particles = [];

  playTone(300, 700, 0.18, 'triangle', 0.15);
}

function spawnWave() {
  const stg = STAGES[stageIndex];
  if (stg.goalDist && distance >= stg.goalDist - 45) return;
  if (modePortals.some(p => p.x > canvas.width - 140)) return;

  const startX = canvas.width + 50;

  if (isFlying) {
    const roll = Math.random();
    if (roll < 0.65) {
      const gapH = Math.max(165, 215 - stageIndex * 4);
      const minTopH = 40;
      const maxTopH = (FLOOR_Y - CEIL_Y) - gapH - 40;
      const topH = Math.floor(Math.random() * (maxTopH - minTopH)) + minTopH;
      const botY = CEIL_Y + topH + gapH;
      const botH = FLOOR_Y - botY;

      obstacles.push({ type: 'PILLAR', x: startX, y: CEIL_Y, w: 48, h: topH, onTop: true });
      obstacles.push({ type: 'PILLAR', x: startX, y: botY, w: 48, h: botH, onTop: false });

      const midY = CEIL_Y + topH + gapH / 2;
      if (!player.hasShield && Math.random() < stg.shieldRate) {
        shields.push({ x: startX + 24, y: midY, r: 15 });
      } else if (stg.magnetRate > 0 && magnetTimer <= 0 && Math.random() < stg.magnetRate) {
        magnets.push({ x: startX + 24, y: midY, r: 15 });
      } else {
        crystals.push({ x: startX + 24, y: midY, r: 12 });
      }
    } else {
      const y1 = CEIL_Y + 65 + Math.random() * 90;
      const y2 = FLOOR_Y - 65 - Math.random() * 90;
      obstacles.push({ type: 'MINE', x: startX, y: y1, w: 38, h: 38, onTop: true });
      if (stageIndex >= 5) {
        obstacles.push({ type: 'MINE', x: startX + 130, y: y2, w: 38, h: 38, onTop: false });
      }
      crystals.push({ x: startX + 22, y: (y1 + y2) / 2, r: 12 });
      crystals.push({ x: startX + 58, y: (y1 + y2) / 2, r: 12 });
    }
    return;
  }

  const onTop = Math.random() < 0.5;
  const spikeW = 42;
  const spikeH = 48;

  const roll = Math.random();
  let totalWidth = spikeW;

  if (stg.laserRate > 0 && roll < stg.laserRate) {
    const laserH = 170;
    const ly = onTop ? CEIL_Y : (FLOOR_Y - laserH);
    obstacles.push({ type: 'LASER', x: startX, y: ly, w: 22, h: laserH, onTop });
    totalWidth = 22;
  } else if (roll < 0.68) {
    const count = Math.floor(Math.random() * stg.maxSpikes) + 1;
    for (let i = 0; i < count; i++) {
      const sx = startX + i * spikeW;
      const sy = onTop ? CEIL_Y : (FLOOR_Y - spikeH);
      obstacles.push({ type: 'SPIKE', x: sx, y: sy, w: spikeW, h: spikeH, onTop });
    }
    totalWidth = count * spikeW;
  } else {
    const blockW = 48;
    const blockH = 48;
    const by = onTop ? CEIL_Y : (FLOOR_Y - blockH);
    obstacles.push({ type: 'BLOCK', x: startX, y: by, w: blockW, h: blockH, onTop });

    const sy = onTop ? (CEIL_Y + blockH) : (FLOOR_Y - blockH - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX + 3, y: sy, w: spikeW, h: spikeH, onTop });
    totalWidth = blockW;
  }

  const safePadY = onTop ? (FLOOR_Y - 14) : CEIL_Y;
  const itemX = startX + Math.min(totalWidth, 80) / 2;
  const itemY = onTop ? (FLOOR_Y - 44) : (CEIL_Y + 26);

  if (stg.turboRate > 0 && Math.random() < stg.turboRate) {
    turboPads.push({ x: startX, y: safePadY, w: 68, h: 14, onTop: !onTop, used: false });
  } else if (!player.hasShield && Math.random() < stg.shieldRate) {
    shields.push({ x: itemX, y: itemY, r: 15 });
  } else if (stg.magnetRate > 0 && magnetTimer <= 0 && Math.random() < stg.magnetRate) {
    magnets.push({ x: itemX, y: itemY, r: 15 });
  } else if (Math.random() < 0.85) {
    const crystalCount = (magnetTimer > 0) ? 3 : (Math.random() < 0.45 ? 2 : 1);
    for (let c = 0; c < crystalCount; c++) {
      crystals.push({ x: itemX + c * 32, y: itemY, r: 12 });
    }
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
  const stgId = STAGES[stageIndex].id;
  if (finalScore > (records[stgId] || 0)) {
    records[stgId] = finalScore;
    localStorage.setItem('cyber_dash_10stages_rec', JSON.stringify(records));
    isNewRecord = true;
  }
  if (STAGES[stageIndex].isComp && finalScore > bestCompScore) {
    bestCompScore = finalScore;
    localStorage.setItem('cyber_dash_comp_best_v1', String(bestCompScore));
  }
}

function triggerGameOver(finalScore) {
  state = 'GAMEOVER';
  shakeTime = 16;
  spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#ff2666', 45);
  playTone(220, 55, 0.45, 'sawtooth', 0.22);
  saveRecordIfBest(finalScore);

  const baseXP = Math.max(25, Math.floor(finalScore * 0.75));
  lastEarnedXP = addXP(baseXP);
}

function triggerVictory(finalScore) {
  const stg = STAGES[stageIndex];
  state = 'VICTORY';
  scoreBonus += 350;
  const finalTotal = getCurrentScore();

  completedLevels[stg.id] = true;
  localStorage.setItem('cyber_dash_10stages_win', JSON.stringify(completedLevels));
  updateDiffButtonUI();

  saveRecordIfBest(finalTotal);
  playVictoryFanfare();

  const baseXP = Math.floor(finalTotal * 1.25) + 250 + stageIndex * 90;
  lastEarnedXP = addXP(baseXP);

  for (let k = 0; k < 6; k++) {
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
  const nowMs = performance.now();
  const newThemeIdx = Math.floor(nowMs / 30000) % THEMES.length;
  secondsToNextColor = 30 - Math.floor((nowMs % 30000) / 1000);

  if (newThemeIdx !== currentThemeIndex) {
    currentThemeIndex = newThemeIdx;
    colorFlashAlpha = 0.42;
    const t = THEMES[currentThemeIndex];
    gameWrapper.style.borderColor = t.neon;
    gameWrapper.style.boxShadow = `0 0 36px ${t.neon}80`;
    playTone(440, 660, 0.14, 'sine', 0.08);
    if (state === 'JEU' && modeBannerTimer <= 0) {
      modeBannerText = `🎨 COULEUR : ${t.name} !`;
      modeBannerTimer = 95;
    }
  }
  if (colorFlashAlpha > 0) colorFlashAlpha = Math.max(0, colorFlashAlpha - 0.018);

  const stg = STAGES[stageIndex];
  const activeSpeed = (state === 'JEU')
    ? (turboTimer > 0 ? speed * 1.30 : speed)
    : 2.5;

  gridX = (gridX - activeSpeed) % 60;
  globalAngle += 0.09;
  if (shakeTime > 0) shakeTime--;
  if (unlockBannerTimer > 0) unlockBannerTimer--;
  if (modeBannerTimer > 0) modeBannerTimer--;
  if (turboTimer > 0) turboTimer--;
  if (magnetTimer > 0) magnetTimer--;

  STARS.forEach(s => {
    s.x -= activeSpeed * s.speedMult;
    if (s.x < 0) s.x += canvas.width;
  });

  SKYLINE.forEach(b => {
    b.x -= activeSpeed * 0.28;
    if (b.x + b.w < 0) b.x += SKYLINE.length * 68;
  });

  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.life -= 0.03;
    if (p.life <= 0) particles.splice(i, 1);
  }

  if (state !== 'JEU') return;

  speed += stg.accel;
  distance += activeSpeed * 0.05;
  const totalScore = getCurrentScore();

  if (stg.flightMode === 'MIXED' && distance >= nextPortalDist) {
    if (!stg.goalDist || distance < stg.goalDist - 95) {
      const targetFly = !isFlying;
      modePortals.push({ x: canvas.width + 60, w: 54, targetFlying: targetFly, passed: false });
      nextPortalDist += stg.goalDist ? Math.floor(stg.goalDist * 0.42) : 340;
    }
  }

  for (let i = modePortals.length - 1; i >= 0; i--) {
    const mp = modePortals[i];
    mp.x -= activeSpeed;
    if (!mp.passed && player.x + player.size >= mp.x + 12) {
      mp.passed = true;
      isFlying = mp.targetFlying;
      player.vy = 0;
      player.inverted = false;
      obstacles = [];
      spawnParticles(player.x + player.size / 2, player.y + player.size / 2, isFlying ? '#ff44cc' : '#00f2ff', 30);
      playTone(isFlying ? 320 : 680, isFlying ? 880 : 340, 0.25, 'triangle', 0.2);

      modeBannerText = isFlying
        ? '🚀 MODE FLYING ! MAINTIENS L’ÉCRAN / ESPACE POUR VOLER'
        : '⚡ MODE GRAVITÉ ! TOUCHE POUR INVERSER LE SOL/PLAFOND';
      modeBannerTimer = 150;
    }
    if (mp.x + mp.w < 0) modePortals.splice(i, 1);
  }

  if (stg.goalDist && !finishPortal && distance >= stg.goalDist - 35) {
    finishPortal = { x: canvas.width + 60, w: 64 };
  }

  if (finishPortal) {
    finishPortal.x -= activeSpeed;
    if (player.x + player.size >= finishPortal.x + 15) {
      triggerVictory(totalScore);
      return;
    }
  }

  if (isFlying) {
    if (isHoldingInput) {
      player.vy -= 0.66;
      if (Math.random() < 0.65) {
        particles.push({
          x: player.x - 4,
          y: player.y + player.size / 2 + (Math.random() - 0.5) * 10,
          vx: -4 - Math.random() * 3,
          vy: (Math.random() - 0.5) * 2.5,
          life: 0.75,
          color: '#ff9900',
          size: 5
        });
      }
    } else {
      player.vy += 0.56;
    }
    player.vy = Math.max(-7.8, Math.min(7.8, player.vy));
    player.y += player.vy;

    if (player.y < CEIL_Y) {
      player.y = CEIL_Y;
      player.vy = 0;
    } else if (player.y > FLOOR_Y - player.size) {
      player.y = FLOOR_Y - player.size;
      player.vy = 0;
    }
  } else {
    const targetY = player.inverted ? CEIL_Y : (FLOOR_Y - player.size);
    if (player.y < targetY) player.y = Math.min(targetY, player.y + player.jumpSpeed);
    else if (player.y > targetY) player.y = Math.max(targetY, player.y - player.jumpSpeed);
  }

  player.trail.push({ x: player.x, y: player.y });
  if (player.trail.length > (turboTimer > 0 || isFlying ? 16 : 11)) player.trail.shift();
  player.trail.forEach(t => t.x -= activeSpeed * 0.8);

  spawnTimer += activeSpeed;
  if (spawnTimer > stg.spawnGap) {
    spawnWave();
    spawnTimer = 0;
  }

  for (let i = turboPads.length - 1; i >= 0; i--) {
    const pad = turboPads[i];
    pad.x -= activeSpeed;
    if (!pad.used && rectsCollide(player.x, player.y, player.size, player.size, pad.x, pad.y - 6, pad.w, pad.h + 12)) {
      pad.used = true;
      turboTimer = 95;
      scoreBonus += 50;
      spawnParticles(player.x + player.size / 2, player.y + player.size / 2, '#ff9900', 22);
      playTone(420, 1150, 0.25, 'sawtooth', 0.16);
    }
    if (pad.x + pad.w < 0) turboPads.splice(i, 1);
  }

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i];
    obs.x -= activeSpeed;

    let collided = false;
    if (obs.type === 'SPIKE') {
      collided = hitSpike(player.x, player.y, player.size, player.size, obs);
    } else if (obs.type === 'MINE') {
      collided = rectsCollide(player.x + 6, player.y + 6, player.size - 12, player.size - 12, obs.x + 8, obs.y + 8, obs.w - 16, obs.h - 16);
    } else {
      collided = rectsCollide(player.x + 4, player.y + 4, player.size - 8, player.size - 8, obs.x + 3, obs.y + 3, obs.w - 6, obs.h - 6);
    }

    if (collided) {
      if (player.hasShield || turboTimer > 0) {
        if (turboTimer <= 0) player.hasShield = false;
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
    c.x -= activeSpeed;

    if (magnetTimer > 0 && c.x < player.x + 340) {
      const dx = (player.x + player.size / 2) - c.x;
      const dy = (player.y + player.size / 2) - c.y;
      c.x += dx * 0.16;
      c.y += dy * 0.16;
    }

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
    s.x -= activeSpeed;
    if (rectsCollide(player.x, player.y, player.size, player.size, s.x - s.r, s.y - s.r, s.r * 2, s.r * 2)) {
      player.hasShield = true;
      spawnParticles(s.x, s.y, '#00f2ff', 20);
      playTone(400, 950, 0.22, 'triangle', 0.16);
      shields.splice(i, 1);
    } else if (s.x + s.r < 0) {
      shields.splice(i, 1);
    }
  }

  for (let i = magnets.length - 1; i >= 0; i--) {
    const m = magnets[i];
    m.x -= activeSpeed;
    if (rectsCollide(player.x, player.y, player.size, player.size, m.x - m.r, m.y - m.r, m.r * 2, m.r * 2)) {
      magnetTimer = 360;
      spawnParticles(m.x, m.y, '#b366ff', 22);
      playTone(500, 1100, 0.22, 'sine', 0.16);
      magnets.splice(i, 1);
    } else if (m.x + m.r < 0) {
      magnets.splice(i, 1);
    }
  }
}

function drawStyledSkin(skin, x, y, size, inverted = false, isLockedPreview = false) {
  const cx = x + size / 2;
  const cy = y + size / 2;
  const r = size / 2;

  ctx.save();
  ctx.globalAlpha = isLockedPreview ? 0.45 : 1.0;
  ctx.translate(cx, cy);

  if (isFlying && state === 'JEU' && !isLockedPreview) {
    ctx.rotate(player.vy * 0.055);
  }

  ctx.shadowBlur = 18;
  ctx.shadowColor = (turboTimer > 0 && state === 'JEU') ? '#ff9900' : skin.color;

  if (isFlying && !isLockedPreview) {
    ctx.fillStyle = '#ff44cc';
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-r * 1.15, r * 0.25);
    ctx.lineTo(r * 1.25, r * 0.45);
    ctx.lineTo(r * 0.65, r * 0.95);
    ctx.lineTo(-r * 0.95, r * 0.95);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();
  }

  const drawSize = isFlying && !isLockedPreview ? size * 0.76 : size;
  const dr = drawSize / 2;
  if (isFlying && !isLockedPreview) ctx.translate(0, -r * 0.15);

  if (skin.id === 'CARRE_CYBER') {
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.fillRect(-dr, -dr, drawSize, drawSize);
    ctx.strokeRect(-dr, -dr, drawSize, drawSize);

    ctx.shadowBlur = 0;
    ctx.fillStyle = '#070312';
    ctx.fillRect(-dr * 0.55, -dr * 0.45, dr * 0.35, dr * 0.35);
    ctx.fillRect(dr * 0.2, -dr * 0.45, dr * 0.35, dr * 0.35);
    ctx.fillRect(-dr * 0.55, dr * 0.2, dr * 1.1, dr * 0.28);

  } else if (skin.id === 'ORBE_PLASMA') {
    ctx.fillStyle = skin.color;
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.72, 0, Math.PI * 2);
    ctx.fill();

    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.32, 0, Math.PI * 2);
    ctx.fill();

    ctx.rotate(globalAngle * 1.4);
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.ellipse(0, 0, dr * 1.05, dr * 0.42, 0, 0, Math.PI * 2);
    ctx.stroke();

  } else if (skin.id === 'FLECHE_SUP') {
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(dr * 1.05, 0);
    ctx.lineTo(-dr * 0.9, -dr * 0.85);
    ctx.lineTo(-dr * 0.45, 0);
    ctx.lineTo(-dr * 0.9, dr * 0.85);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#00f2ff';
    ctx.beginPath();
    ctx.moveTo(dr * 0.35, 0);
    ctx.lineTo(-dr * 0.25, -dr * 0.3);
    ctx.lineTo(-dr * 0.25, dr * 0.3);
    ctx.closePath();
    ctx.fill();

  } else if (skin.id === 'CRISTAL_PRISM') {
    ctx.rotate(globalAngle * 0.9);
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(0, -dr * 1.05);
    ctx.lineTo(dr * 0.85, 0);
    ctx.lineTo(0, dr * 1.05);
    ctx.lineTo(-dr * 0.85, 0);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.rotate(-globalAngle * 1.8);
    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    ctx.moveTo(0, -dr * 0.5);
    ctx.lineTo(dr * 0.5, 0);
    ctx.lineTo(0, dr * 0.5);
    ctx.lineTo(-dr * 0.5, 0);
    ctx.closePath();
    ctx.fill();

  } else if (skin.id === 'SHURIKEN') {
    ctx.rotate(globalAngle * (inverted && !isFlying ? -1.8 : 1.8));
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2;
    ctx.beginPath();
    const spikes = 8;
    for (let i = 0; i < spikes * 2; i++) {
      const rad = (i % 2 === 0) ? dr * 1.05 : dr * 0.45;
      const a = (i * Math.PI) / spikes;
      const px = Math.cos(a) * rad;
      const py = Math.sin(a) * rad;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#070312';
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.24, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'TRIDENT') {
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(-dr * 0.85, -dr * 0.75);
    ctx.lineTo(dr * 0.75, -dr * 0.75);
    ctx.lineTo(dr * 0.25, -dr * 0.35);
    ctx.lineTo(dr * 1.1, 0);
    ctx.lineTo(dr * 0.25, dr * 0.35);
    ctx.lineTo(dr * 0.75, dr * 0.75);
    ctx.lineTo(-dr * 0.85, dr * 0.75);
    ctx.lineTo(-dr * 0.45, 0);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

  } else if (skin.id === 'TITAN_HEX') {
    ctx.fillStyle = '#1f1404';
    ctx.strokeStyle = skin.color;
    ctx.lineWidth = 3.5;
    ctx.beginPath();
    for (let i = 0; i < 6; i++) {
      const a = (i * Math.PI) / 3;
      const px = Math.cos(a) * dr * 0.98;
      const py = Math.sin(a) * dr * 0.98;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = skin.color;
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.42, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'COURONNE') {
    if (inverted && !isFlying) ctx.scale(1, -1);
    ctx.fillStyle = skin.color;
    ctx.strokeStyle = skin.accent;
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(-dr * 0.95, dr * 0.75);
    ctx.lineTo(-dr * 0.95, -dr * 0.55);
    ctx.lineTo(-dr * 0.45, dr * 0.05);
    ctx.lineTo(0, -dr * 0.85);
    ctx.lineTo(dr * 0.45, dr * 0.05);
    ctx.lineTo(dr * 0.95, -dr * 0.55);
    ctx.lineTo(dr * 0.95, dr * 0.75);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.shadowBlur = 0;
    ctx.fillStyle = '#ff2666';
    ctx.beginPath(); ctx.arc(0, dr * 0.32, dr * 0.18, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = '#00f2ff';
    ctx.beginPath(); ctx.arc(-dr * 0.55, dr * 0.38, dr * 0.13, 0, Math.PI * 2); ctx.fill();
    ctx.beginPath(); ctx.arc(dr * 0.55, dr * 0.38, dr * 0.13, 0, Math.PI * 2); ctx.fill();

  } else if (skin.id === 'ECLIPSE') {
    ctx.rotate(globalAngle * 1.2);
    ctx.fillStyle = '#ff5500';
    ctx.beginPath();
    const rays = 12;
    for (let i = 0; i < rays * 2; i++) {
      const rad = (i % 2 === 0) ? dr * 1.08 : dr * 0.72;
      const a = (i * Math.PI) / rays;
      const px = Math.cos(a) * rad;
      const py = Math.sin(a) * rad;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();

    ctx.fillStyle = '#070312';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.58, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();

  } else if (skin.id === 'DRAGON_CYBER') {
    if (inverted && !isFlying) ctx.scale(1, -1);
    ctx.fillStyle = '#00cc52';
    ctx.strokeStyle = '#aaffcc';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(dr * 1.05, 0.15 * dr);
    ctx.lineTo(dr * 0.2, -dr * 0.45);
    ctx.lineTo(-dr * 0.85, -dr * 0.95);
    ctx.lineTo(-dr * 0.55, -dr * 0.25);
    ctx.lineTo(-dr * 0.95, dr * 0.15);
    ctx.lineTo(-dr * 0.45, dr * 0.75);
    ctx.lineTo(dr * 0.65, dr * 0.65);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.shadowBlur = 8;
    ctx.shadowColor = '#ff2666';
    ctx.fillStyle = '#ff2666';
    ctx.beginPath();
    ctx.arc(dr * 0.25, -dr * 0.05, dr * 0.18, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'PHENIX') {
    const flap = Math.sin(globalAngle * 2.2) * 0.18;
    ctx.fillStyle = '#ff2666';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2;

    ctx.beginPath();
    ctx.moveTo(0, -dr * 0.2);
    ctx.lineTo(-dr * 1.15, -dr * (0.95 + flap));
    ctx.lineTo(-dr * 0.65, dr * 0.25);
    ctx.lineTo(-dr * 1.0, dr * 0.85);
    ctx.lineTo(0, dr * 0.45);
    ctx.lineTo(dr * 1.0, dr * 0.85);
    ctx.lineTo(dr * 0.65, dr * 0.25);
    ctx.lineTo(dr * 1.15, -dr * (0.95 + flap));
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#00f2ff';
    ctx.beginPath();
    ctx.moveTo(0, -dr * 0.75);
    ctx.lineTo(dr * 0.42, 0);
    ctx.lineTo(0, dr * 0.75);
    ctx.lineTo(-dr * 0.42, 0);
    ctx.closePath();
    ctx.fill();

  } else if (skin.id === 'DIEU_COSMIQUE') {
    const hue = (globalAngle * 45) % 360;
    ctx.shadowBlur = 20;
    ctx.shadowColor = `hsl(${hue}, 100%, 60%)`;

    ctx.save();
    ctx.rotate(globalAngle * 1.5);
    ctx.strokeStyle = `hsl(${hue}, 100%, 65%)`;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.ellipse(0, 0, dr * 1.12, dr * 0.45, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.rotate(Math.PI / 2);
    ctx.beginPath();
    ctx.ellipse(0, 0, dr * 1.12, dr * 0.45, 0, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();

    ctx.fillStyle = '#ffffff';
    ctx.beginPath();
    for (let i = 0; i < 8; i++) {
      const rad = (i % 2 === 0) ? dr * 0.85 : dr * 0.35;
      const a = (i * Math.PI) / 4;
      const px = Math.cos(a) * rad;
      const py = Math.sin(a) * rad;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fill();

  } else if (skin.id === 'EMPEREUR_VIP') {
    ctx.rotate(globalAngle * 0.6);
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2.5;
    ctx.strokeRect(-dr * 0.88, -dr * 0.88, drawSize * 0.88, drawSize * 0.88);
    ctx.rotate(Math.PI / 4);
    ctx.fillStyle = '#ffd900';
    ctx.fillRect(-dr * 0.68, -dr * 0.68, drawSize * 0.68, drawSize * 0.68);
    ctx.fillStyle = '#ff2666';
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.35, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'TROU_NOIR') {
    ctx.rotate(-globalAngle * 2.2);
    const grad = ctx.createRadialGradient(0, 0, dr * 0.2, 0, 0, dr * 1.15);
    grad.addColorStop(0, '#000000');
    grad.addColorStop(0.55, '#6a00ff');
    grad.addColorStop(1, 'rgba(0, 242, 255, 0)');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(0, 0, dr * 1.15, 0, Math.PI * 2);
    ctx.fill();

    ctx.strokeStyle = '#00f2ff';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.ellipse(0, 0, dr * 1.15, dr * 0.35, 0.3, 0, Math.PI * 2);
    ctx.stroke();

    ctx.fillStyle = '#05010d';
    ctx.beginPath();
    ctx.arc(0, 0, dr * 0.52, 0, Math.PI * 2);
    ctx.fill();

  } else if (skin.id === 'ZEUS_FOUDRE') {
    ctx.fillStyle = '#00f2ff';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2.4;
    ctx.beginPath();
    ctx.moveTo(dr * 0.25, -dr * 1.05);
    ctx.lineTo(-dr * 0.65, dr * 0.1);
    ctx.lineTo(-dr * 0.05, dr * 0.1);
    ctx.lineTo(-dr * 0.25, dr * 1.05);
    ctx.lineTo(dr * 0.65, -dr * 0.1);
    ctx.lineTo(dr * 0.05, -dr * 0.1);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

  } else if (skin.id === 'LEVIATHAN_OR') {
    if (inverted && !isFlying) ctx.scale(1, -1);
    ctx.fillStyle = '#ffd900';
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 2.2;
    ctx.beginPath();
    ctx.moveTo(dr * 1.15, 0.1 * dr);
    ctx.lineTo(dr * 0.25, -dr * 0.55);
    ctx.lineTo(-dr * 0.95, -dr * 1.05);
    ctx.lineTo(-dr * 0.55, -dr * 0.25);
    ctx.lineTo(-dr * 1.05, dr * 0.2);
    ctx.lineTo(-dr * 0.45, dr * 0.85);
    ctx.lineTo(dr * 0.7, dr * 0.7);
    ctx.closePath();
    ctx.fill();
    ctx.stroke();

    ctx.fillStyle = '#00f2ff';
    ctx.beginPath();
    ctx.arc(dr * 0.28, -dr * 0.08, dr * 0.18, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.restore();
}

function drawPolygon(sides, cx, cy, radius, rotation, fill, stroke) {
  ctx.save();
  ctx.globalAlpha = 1.0;
  ctx.translate(cx, cy); ctx.rotate(rotation);
  ctx.shadowBlur = 12;
  ctx.shadowColor = fill;
  ctx.beginPath();
  for (let i = 0; i < sides; i++) {
    const a = (i * 2 * Math.PI) / sides;
    const px = Math.cos(a) * radius, py = Math.sin(a) * radius;
    if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
  }
  ctx.closePath(); ctx.fillStyle = fill; ctx.fill();
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = 2; ctx.stroke(); }
  ctx.restore();
}

function drawModernModePortal(mp) {
  const x = mp.x;
  const w = mp.w;
  const h = FLOOR_Y - CEIL_Y;
  const isFly = mp.targetFlying;
  const primary = isFly ? '#ff44cc' : '#00f2ff';
  const secondary = isFly ? '#ffd900' : '#8c33ff';
  const label = isFly ? '🚀 FLYING' : '⚡ GRAVITY';

  ctx.save();
  ctx.globalAlpha = 1.0;

  // Halo dégradé horizontal
  const aura = ctx.createLinearGradient(x - 14, CEIL_Y, x + w + 14, CEIL_Y);
  aura.addColorStop(0, 'rgba(0,0,0,0)');
  aura.addColorStop(0.5, isFly ? 'rgba(255, 68, 204, 0.36)' : 'rgba(0, 242, 255, 0.36)');
  aura.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = aura;
  ctx.fillRect(x - 14, CEIL_Y, w + 28, h);

  // Cadre néon arrondi avec dégradé vertical
  const frameGrad = ctx.createLinearGradient(x + 8, CEIL_Y, x + w - 8, FLOOR_Y);
  frameGrad.addColorStop(0, primary);
  frameGrad.addColorStop(0.5, '#ffffff');
  frameGrad.addColorStop(1, secondary);

  ctx.shadowBlur = 18;
  ctx.shadowColor = primary;
  ctx.strokeStyle = frameGrad;
  ctx.lineWidth = 3.5;
  ctx.beginPath();
  ctx.roundRect(x + 10, CEIL_Y + 6, w - 20, h - 12, 12);
  ctx.stroke();

  // Ondes énergétiques animées à l'intérieur du portail
  ctx.shadowBlur = 0;
  const waveStep = 28;
  const offset = (globalAngle * 14) % waveStep;
  ctx.strokeStyle = isFly ? 'rgba(255, 217, 0, 0.55)' : 'rgba(0, 242, 255, 0.55)';
  ctx.lineWidth = 2;
  for (let wy = CEIL_Y + 18 + offset; wy < FLOOR_Y - 18; wy += waveStep) {
    ctx.beginPath();
    ctx.moveTo(x + 16, wy);
    ctx.lineTo(x + w / 2, wy + 7);
    ctx.lineTo(x + w - 16, wy);
    ctx.stroke();
  }

  // Badge vertical lumineux
  ctx.translate(x - 12, CEIL_Y + h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.shadowBlur = 12;
  ctx.shadowColor = primary;
  ctx.font = '800 14px Orbitron, sans-serif';
  ctx.fillStyle = primary;
  ctx.textAlign = 'center';
  ctx.fillText(label, 0, 0);

  ctx.restore();
}

function drawModernSpike(obs, x, y, w, h) {
  const cx = x + w / 2;
  const tipY = obs.onTop ? (y + h) : y;
  const baseY = obs.onTop ? y : (y + h);

  ctx.save();
  ctx.globalAlpha = 1.0;
  ctx.shadowBlur = 16;
  ctx.shadowColor = '#ff2666';

  const leftGrad = ctx.createLinearGradient(x, baseY, cx, tipY);
  leftGrad.addColorStop(0, '#ff1e56');
  leftGrad.addColorStop(0.6, '#ff4d8d');
  leftGrad.addColorStop(1, '#ffd6e7');
  ctx.fillStyle = leftGrad;
  ctx.beginPath();
  ctx.moveTo(cx, tipY);
  ctx.lineTo(cx, baseY);
  ctx.lineTo(x, baseY);
  ctx.closePath();
  ctx.fill();

  const rightGrad = ctx.createLinearGradient(x + w, baseY, cx, tipY);
  rightGrad.addColorStop(0, '#4a0836');
  rightGrad.addColorStop(0.55, '#b5175c');
  rightGrad.addColorStop(1, '#ff5c93');
  ctx.fillStyle = rightGrad;
  ctx.beginPath();
  ctx.moveTo(cx, tipY);
  ctx.lineTo(x + w, baseY);
  ctx.lineTo(cx, baseY);
  ctx.closePath();
  ctx.fill();

  ctx.shadowBlur = 0;
  ctx.strokeStyle = 'rgba(255, 255, 255, 0.75)';
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.moveTo(cx, tipY);
  ctx.lineTo(cx, baseY);
  ctx.stroke();

  ctx.fillStyle = '#ffd900';
  ctx.beginPath();
  ctx.arc(cx, baseY + (obs.onTop ? 7 : -7), 3.2, 0, Math.PI * 2);
  ctx.fill();

  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.moveTo(cx, tipY);
  ctx.lineTo(x + w, baseY);
  ctx.lineTo(x, baseY);
  ctx.closePath();
  ctx.stroke();

  ctx.restore();
}

function drawModernFinishPortal(portal) {
  const x = portal.x;
  const w = portal.w;
  const h = FLOOR_Y - CEIL_Y;
  const pulse = 0.7 + Math.sin(globalAngle * 2.5) * 0.3;

  ctx.save();
  ctx.globalAlpha = 1.0;

  const bgGrad = ctx.createLinearGradient(x - 16, CEIL_Y, x + w + 16, CEIL_Y);
  bgGrad.addColorStop(0, 'rgba(0, 255, 136, 0)');
  bgGrad.addColorStop(0.35, `rgba(0, 255, 136, ${0.42 * pulse})`);
  bgGrad.addColorStop(0.7, `rgba(0, 242, 255, ${0.48 * pulse})`);
  bgGrad.addColorStop(1, 'rgba(255, 217, 0, 0)');
  ctx.fillStyle = bgGrad;
  ctx.fillRect(x - 16, CEIL_Y, w + 32, h);

  const frameGrad = ctx.createLinearGradient(x + 6, CEIL_Y, x + w - 6, FLOOR_Y);
  frameGrad.addColorStop(0, '#00ff88');
  frameGrad.addColorStop(0.5, '#00f2ff');
  frameGrad.addColorStop(1, '#ffd900');

  ctx.shadowBlur = 22;
  ctx.shadowColor = '#00ff88';
  ctx.strokeStyle = frameGrad;
  ctx.lineWidth = 4;
  ctx.beginPath();
  ctx.roundRect(x + 8, CEIL_Y + 4, w - 16, h - 8, 12);
  ctx.stroke();

  ctx.shadowBlur = 0;
  const sq = 16;
  const cols = 3;
  const startColX = x + (w - cols * sq) / 2;
  for (let row = 0; row < Math.floor((h - 12) / sq); row++) {
    for (let col = 0; col < cols; col++) {
      const isEven = (row + col) % 2 === 0;
      ctx.fillStyle = isEven ? '#00ff88' : (col === 1 ? '#ffd900' : '#00f2ff');
      ctx.fillRect(startColX + col * sq, CEIL_Y + 6 + row * sq, sq - 2, sq - 2);
    }
  }

  ctx.translate(x - 14, CEIL_Y + h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.shadowBlur = 14;
  ctx.shadowColor = '#00ff88';
  ctx.font = '900 16px Orbitron, sans-serif';
  ctx.fillStyle = '#ffd900';
  ctx.textAlign = 'center';
  ctx.fillText('★ FINISH ★', 0, 0);
  ctx.restore();
}

function drawModernBlock(x, y, w, h) {
  ctx.save();
  ctx.globalAlpha = 1.0;
  const bGrad = ctx.createLinearGradient(x, y, x + w, y + h);
  bGrad.addColorStop(0, '#00c6ff');
  bGrad.addColorStop(0.55, '#6a11cb');
  bGrad.addColorStop(1, '#ff2666');

  ctx.shadowBlur = 14;
  ctx.shadowColor = '#00f2ff';
  ctx.fillStyle = bGrad;
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, 7);
  ctx.fill();

  ctx.shadowBlur = 0;
  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2.2;
  ctx.beginPath();
  ctx.roundRect(x + 1, y + 1, w - 2, h - 2, 7);
  ctx.stroke();

  ctx.strokeStyle = 'rgba(255, 255, 255, 0.45)';
  ctx.lineWidth = 1.4;
  ctx.beginPath();
  ctx.roundRect(x + 7, y + 7, w - 14, h - 14, 4);
  ctx.stroke();
  ctx.restore();
}

function drawModernMine(x, y, w, h) {
  const cx = x + w / 2;
  const cy = y + h / 2;
  const r = Math.min(w, h) / 2;

  ctx.save();
  ctx.globalAlpha = 1.0;
  ctx.translate(cx, cy);
  ctx.rotate(-globalAngle * 1.4);

  ctx.shadowBlur = 14;
  ctx.shadowColor = '#ff2666';
  ctx.fillStyle = '#ff2666';
  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 2;

  ctx.beginPath();
  for (let i = 0; i < 12; i++) {
    const rad = (i % 2 === 0) ? r : r * 0.58;
    const a = (i * Math.PI) / 6;
    const px = Math.cos(a) * rad;
    const py = Math.sin(a) * rad;
    if (i === 0) ctx.moveTo(px, py);
    else ctx.lineTo(px, py);
  }
  ctx.closePath();
  ctx.fill();
  ctx.stroke();

  ctx.shadowBlur = 0;
  ctx.fillStyle = '#070312';
  ctx.beginPath();
  ctx.arc(0, 0, r * 0.3, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawGlassCard(x, y, w, h, borderColor) {
  ctx.save();
  ctx.fillStyle = 'rgba(12, 7, 34, 0.82)';
  ctx.strokeStyle = borderColor;
  ctx.lineWidth = 2;
  ctx.shadowBlur = 24;
  ctx.shadowColor = borderColor;
  ctx.beginPath();
  ctx.roundRect(x, y, w, h, 16);
  ctx.fill();
  ctx.stroke();
  ctx.restore();
}

function draw() {
  const stg = STAGES[stageIndex];
  const theme = THEMES[currentThemeIndex];
  const previewSkin = SKINS[skinIndex];
  const activeSkin = getActiveSkin();

  ctx.save();
  ctx.globalAlpha = 1.0;
  if (shakeTime > 0) ctx.translate((Math.random() - 0.5) * 12, (Math.random() - 0.5) * 12);

  const bgGrad = ctx.createLinearGradient(0, CEIL_Y, 0, FLOOR_Y);
  bgGrad.addColorStop(0, theme.bgTop);
  bgGrad.addColorStop(0.5, theme.bgBot);
  bgGrad.addColorStop(1, theme.bgTop);
  ctx.fillStyle = bgGrad;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  STARS.forEach(s => {
    const alpha = 0.35 + 0.55 * Math.abs(Math.sin(globalAngle * 0.4 + s.phase));
    ctx.fillStyle = `rgba(255, 255, 255, ${alpha})`;
    ctx.beginPath();
    ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    ctx.fill();
  });

  SKYLINE.forEach(b => {
    ctx.fillStyle = 'rgba(255, 255, 255, 0.035)';
    ctx.fillRect(b.x, FLOOR_Y - b.h, b.w, b.h);
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.07)';
    ctx.lineWidth = 1;
    ctx.strokeRect(b.x, FLOOR_Y - b.h, b.w, b.h);
  });

  ctx.strokeStyle = theme.grid;
  ctx.lineWidth = 1;
  for (let gx = gridX; gx < canvas.width; gx += 60) {
    ctx.beginPath(); ctx.moveTo(gx, CEIL_Y); ctx.lineTo(gx, FLOOR_Y); ctx.stroke();
  }
  for (let gy = CEIL_Y + 80; gy < FLOOR_Y; gy += 80) {
    ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(canvas.width, gy); ctx.stroke();
  }

  if (colorFlashAlpha > 0) {
    ctx.fillStyle = theme.neon; ctx.globalAlpha = colorFlashAlpha;
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y); ctx.globalAlpha = 1.0;
  }

  ctx.fillStyle = theme.wall;
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.save();
  const railColor = isFlying && state === 'JEU' ? '#ff44cc' : theme.neon;
  ctx.strokeStyle = railColor;
  ctx.shadowBlur = 14;
  ctx.shadowColor = railColor;
  ctx.lineWidth = 3.5;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();
  ctx.restore();

  modePortals.forEach(mp => drawModernModePortal(mp));

  if (finishPortal) {
    drawModernFinishPortal(finishPortal);
  }

  turboPads.forEach(pad => {
    ctx.save(); ctx.globalAlpha = 1.0;
    ctx.shadowBlur = pad.used ? 0 : 12;
    ctx.shadowColor = '#ff9900';
    ctx.fillStyle = pad.used ? '#554422' : '#ff9900';
    ctx.fillRect(pad.x, pad.y, pad.w, pad.h);
    ctx.restore();
  });

  if (state === 'JEU' || state === 'VICTORY') {
    player.trail.forEach((t, idx) => {
      ctx.fillStyle = activeSkin.trail;
      ctx.globalAlpha = (idx / player.trail.length) * 0.42;
      ctx.beginPath();
      ctx.arc(t.x + player.size / 2, t.y + player.size / 2, 16 * (idx / player.trail.length) + 4, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.globalAlpha = 1.0;
    drawStyledSkin(activeSkin, player.x, player.y, player.size, player.inverted, false);
    if (player.hasShield || turboTimer > 0) {
      ctx.strokeStyle = (turboTimer > 0) ? '#ff9900' : '#00f2ff'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.arc(player.x + player.size / 2, player.y + player.size / 2, 30, 0, Math.PI * 2); ctx.stroke();
    }
  }

  ctx.globalAlpha = 1.0;
  obstacles.forEach(obs => {
    const x = Number(obs.x) || 0;
    const w = obs.type === 'BLOCK' ? 48 : (Number(obs.w) || 48);
    const h = obs.type === 'BLOCK' ? 48 : (Number(obs.h) || 48);
    const y = obs.type === 'BLOCK'
      ? (obs.onTop ? CEIL_Y : (FLOOR_Y - h))
      : (Number(obs.y) || (FLOOR_Y - h));

    ctx.save();
    ctx.globalAlpha = 1.0;
    if (obs.type === 'SPIKE') {
      drawModernSpike(obs, x, y, w, h);
    } else if (obs.type === 'PILLAR') {
      const pGrad = ctx.createLinearGradient(x, y, x + w, y + h);
      pGrad.addColorStop(0, '#5e17eb');
      pGrad.addColorStop(1, '#ff44cc');
      ctx.fillStyle = pGrad;
      ctx.strokeStyle = '#ffffff';
      ctx.lineWidth = 2.5;
      ctx.beginPath();
      ctx.roundRect(x, y, w, h, 6);
      ctx.fill();
      ctx.stroke();
    } else if (obs.type === 'MINE') {
      drawModernMine(x, y, w, h);
    } else if (obs.type === 'LASER') {
      ctx.shadowBlur = 18;
      ctx.shadowColor = '#ff0055';
      ctx.fillStyle = '#ff0055';
      ctx.fillRect(x + 4, y, w - 8, h);
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(x + 9, y, w - 18, h);
    } else {
      drawModernBlock(x, y, w, h);
    }
    ctx.restore();
  });

  crystals.forEach(c => drawPolygon(6, c.x, c.y, c.r, globalAngle, '#ffd900', '#ffffff'));
  shields.forEach(s => {
    ctx.save(); ctx.globalAlpha = 1.0;
    ctx.shadowBlur = 10; ctx.shadowColor = '#00f2ff';
    ctx.strokeStyle = '#00f2ff'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.stroke();
    ctx.restore();
  });
  magnets.forEach(m => drawPolygon(4, m.x, m.y, m.r, -globalAngle, '#b366ff', '#ffffff'));

  particles.forEach(p => { ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = p.color; ctx.fillRect(p.x, p.y, p.size, p.size); });
  ctx.globalAlpha = 1.0;

  if (modeBannerTimer > 0 && state === 'JEU') {
    drawGlassCard(canvas.width / 2 - 280, CEIL_Y + 12, 560, 38, isFlying ? '#ff44cc' : theme.neon);
    ctx.textAlign = 'center'; ctx.font = 'bold 14px Orbitron, sans-serif'; ctx.fillStyle = isFlying ? '#ff66d9' : '#ffffff';
    ctx.fillText(modeBannerText, canvas.width / 2, CEIL_Y + 36);
  }

  ctx.textAlign = 'left'; ctx.font = 'bold 15px Orbitron, sans-serif'; ctx.fillStyle = '#ffffff';
  ctx.fillText(`SCORE ${getCurrentScore()}`, 14, 38);
  ctx.fillStyle = '#ffd900'; ctx.font = 'bold 12px Orbitron, sans-serif';
  ctx.fillText(isVIP ? '👑 VIP ×2' : `⚡ ${totalXP} XP`, 155, 38);
  ctx.fillStyle = '#00ff88';
  ctx.fillText(`👥 ${realOnlineCount} LIVE`, 245, 38);
  ctx.fillStyle = theme.neon;
  ctx.fillText(`🎨 ${secondsToNextColor}s`, 335, 38);

  const pct = getProgressPercent();
  if (state === 'JEU' && pct !== null) {
    const barW = 84, barH = 11, barX = 390, barY = 28;
    ctx.fillStyle = 'rgba(0, 0, 0, 0.6)'; ctx.fillRect(barX, barY, barW, barH);
    ctx.strokeStyle = stg.color; ctx.lineWidth = 1.5; ctx.strokeRect(barX, barY, barW, barH);
    ctx.fillStyle = stg.color; ctx.fillRect(barX + 2, barY + 2, (barW - 4) * (pct / 100), barH - 4);
    ctx.fillStyle = '#ffffff'; ctx.font = 'bold 11.5px Orbitron, sans-serif';
    ctx.fillText(`${pct}%`, barX + barW + 8, 37);
  }

  if (state !== 'JEU') {
    ctx.fillStyle = 'rgba(5, 2, 16, 0.72)'; ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);
    if (state === 'MENU') {
      drawGlassCard(canvas.width / 2 - 330, CEIL_Y + 24, 660, FLOOR_Y - CEIL_Y - 48, stg.color);
      drawStyledSkin(previewSkin, canvas.width / 2 - 28, CEIL_Y + 42, 56, false, !isSkinUnlocked(previewSkin));
      ctx.textAlign = 'center'; ctx.font = '900 40px Orbitron, sans-serif'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('CYBER DASH', canvas.width / 2, CEIL_Y + 148);
      ctx.font = 'bold 17px Orbitron, sans-serif'; ctx.fillStyle = stg.color;
      ctx.fillText(`${stg.icon} ${stg.label}`, canvas.width / 2, CEIL_Y + 182);
      ctx.font = '600 15.5px Rajdhani, sans-serif'; ctx.fillStyle = '#e2dcff';
      ctx.fillText(stg.desc, canvas.width / 2, CEIL_Y + 212);
      ctx.font = 'bold 14.5px Orbitron, sans-serif'; ctx.fillStyle = '#ffd900';
      ctx.fillText(`RECORD ${records[stg.id] || 0}  •  PARTIES ${totalRunsPlayed}  •  👥 ${realOnlineCount} EN LIGNE`, canvas.width / 2, CEIL_Y + 258);
      ctx.font = '800 18px Orbitron, sans-serif'; ctx.fillStyle = '#00ff88';
      ctx.fillText('▶ TOUCHE L’ÉCRAN / ESPACE POUR JOUER', canvas.width / 2, CEIL_Y + 312);
    } else if (state === 'GAMEOVER') {
      drawGlassCard(canvas.width / 2 - 290, CEIL_Y + 55, 580, FLOOR_Y - CEIL_Y - 110, '#ff2666');
      ctx.textAlign = 'center'; ctx.font = '900 40px Orbitron, sans-serif'; ctx.fillStyle = '#ff2666';
      ctx.fillText('CRASH !', canvas.width / 2, CEIL_Y + 125);
      ctx.font = 'bold 20px Orbitron, sans-serif'; ctx.fillStyle = '#ffffff';
      ctx.fillText(`SCORE ${getCurrentScore()}  |  RECORD ${records[stg.id] || 0}`, canvas.width / 2, CEIL_Y + 178);
      ctx.font = 'bold 17px Orbitron, sans-serif'; ctx.fillStyle = '#ffd900';
      ctx.fillText(`⚡ +${lastEarnedXP} XP  •  TOTAL ${totalXP} XP`, canvas.width / 2, CEIL_Y + 218);
      ctx.font = '800 17px Orbitron, sans-serif'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('↻ TOUCHE / ESPACE POUR RÉESSAYER', canvas.width / 2, CEIL_Y + 278);
    } else if (state === 'VICTORY') {
      drawGlassCard(canvas.width / 2 - 300, CEIL_Y + 55, 600, FLOOR_Y - CEIL_Y - 110, '#00ff88');
      ctx.textAlign = 'center'; ctx.font = '900 34px Orbitron, sans-serif'; ctx.fillStyle = '#00ff88';
      ctx.fillText('🏆 ÉTAPE TERMINÉE !', canvas.width / 2, CEIL_Y + 125);
      ctx.font = 'bold 20px Orbitron, sans-serif'; ctx.fillStyle = '#ffffff';
      ctx.fillText(`SCORE ${getCurrentScore()}  |  RECORD ${records[stg.id] || 0}`, canvas.width / 2, CEIL_Y + 178);
      ctx.font = 'bold 17px Orbitron, sans-serif'; ctx.fillStyle = '#ffd900';
      ctx.fillText(`⚡ +${lastEarnedXP} XP  •  TOTAL ${totalXP} XP`, canvas.width / 2, CEIL_Y + 218);
      ctx.font = '800 17px Orbitron, sans-serif'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('▶ TOUCHE POUR PASSER À LA SUITE', canvas.width / 2, CEIL_Y + 278);
    }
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

# ==============================================================================
# 3. AFFICHAGE PLEIN ÉCRAN DANS STREAMLIT
# ==============================================================================
components.html(GAME_HTML, height=800, scrolling=False)
