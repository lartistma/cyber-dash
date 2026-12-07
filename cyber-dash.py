import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. CONFIGURATION DE LA PAGE STREAMLIT (PLEIN ÉCRAN MOBILE & PC)
# ==============================================================================
st.set_page_config(
    page_title="Cyber Dash - Boutique VIP & Skins Exclusifs",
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

# ==============================================================================
# 2. CODE DU JEU (HTML5 / CSS / JAVASCRIPT — RESPONSIVE MOBILE & PC)
# ==============================================================================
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
    max-width: 76%;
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
  .shopBtnStyle {
    background: linear-gradient(135deg, #3b2200, #663d00);
    color: #ffd900;
    border-color: #ffd900;
  }
  .shopBtnStyle:active, .shopBtnStyle:hover {
    background: #ffd900;
    color: #0d071f;
  }
  .adminBtnStyle {
    background: rgba(15, 38, 48, 0.92);
    color: #00ff88;
    border-color: #00ff88;
  }
  .adminBtnStyle:active, .adminBtnStyle:hover {
    background: #00ff88;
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
    border-bottom: 1.5px solid rgba(255, 217, 0, 0.35);
    padding-bottom: 6px;
    gap: 8px;
  }
  .modalTitle {
    font-size: 16px;
    font-weight: 800;
    color: #ffd900;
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

  .shopGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin: 8px 0;
    flex: 1;
  }
  .shopCard {
    background: rgba(28, 17, 64, 0.95);
    border: 1.5px solid #8c33ff;
    border-radius: 9px;
    padding: 8px 10px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .shopCard.vipCard {
    border: 2px solid #ffd900;
    background: linear-gradient(160deg, rgba(61, 38, 5, 0.95), rgba(31, 20, 71, 0.95));
  }
  .cardBadge {
    font-size: 9px;
    font-weight: bold;
    text-transform: uppercase;
    padding: 2px 6px;
    border-radius: 5px;
    display: inline-block;
    width: fit-content;
    margin-bottom: 3px;
  }
  .cardTitle {
    font-size: 13px;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 2px;
  }
  .cardDesc {
    font-size: 10.5px;
    color: #cfc6f5;
    line-height: 1.25;
  }
  .buyBtn {
    margin-top: 6px;
    width: 100%;
    padding: 6px 0;
    border-radius: 7px;
    border: none;
    font-weight: 800;
    font-size: 12px;
    cursor: pointer;
    background: #00ff88;
    color: #090418;
  }
  .buyBtn.vipBuy {
    background: linear-gradient(90deg, #ffd900, #ff9900);
    color: #090418;
  }
  .buyBtn.owned {
    background: #2b224a;
    color: #00ff88;
    border: 1px solid #00ff88;
    cursor: default;
  }

  .redeemBar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
    background: rgba(20, 12, 48, 0.95);
    border: 1.5px solid #00f2ff;
    border-radius: 8px;
    padding: 6px 10px;
  }
  .redeemInput {
    background: #0d071f;
    border: 1px solid #8c33ff;
    border-radius: 6px;
    color: #ffffff;
    padding: 5px 8px;
    font-size: 12px;
    font-weight: bold;
    width: 165px;
    text-transform: uppercase;
    user-select: text;
    -webkit-user-select: text;
  }
  .redeemBtn {
    background: #00f2ff;
    color: #090418;
    border: none;
    border-radius: 6px;
    padding: 6px 10px;
    font-weight: 800;
    font-size: 11.5px;
    cursor: pointer;
  }
  #redeemMsg {
    font-size: 11px;
    font-weight: bold;
    color: #ffd900;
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

  .adminPanelGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
    margin: 10px 0;
  }
  .adminStatBox {
    background: rgba(24, 15, 58, 0.95);
    border: 1.5px solid #00ff88;
    border-radius: 9px;
    padding: 12px;
  }
  .adminStatLabel {
    font-size: 11px;
    color: #cfc6f5;
    text-transform: uppercase;
  }
  .adminStatVal {
    font-size: 20px;
    font-weight: 800;
    color: #00ff88;
    margin-top: 4px;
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
      max-width: 76%;
    }
    .hudBtn {
      padding: 4px 6px;
      font-size: 10px;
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

  <!-- MODALE ADMIN -->
  <div id="adminOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle" style="color:#00ff88;">📊 TABLEAU ADMIN — SUIVI JOUEURS &amp; PARTIES</div>
      <button id="closeAdminBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div class="adminPanelGrid">
      <div class="adminStatBox">
        <div class="adminStatLabel">En ligne (estimation locale)</div>
        <div id="adminOnlineVal" class="adminStatVal">~11 (estim.)</div>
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

    <div class="redeemBar" style="border-color:#00ff88;">
      <span style="font-size:11px; color:#cfc6f5;">
        Sans serveur multijoueur centralisé, le compteur local est réel ; l’effectif simultané est une estimation indicative.
      </span>
      <button id="refreshAdminBtn" class="redeemBtn" style="background:#00ff88; color:#090418;">↻ ACTUALISER</button>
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

    <div class="redeemBar" style="border-color:#ff44cc;">
      <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
        <span style="font-size:11.5px; color:#ff44cc; font-weight:bold;">👤 Ton Pseudo :</span>
        <input id="playerNameInput" class="redeemInput" style="width:145px;" type="text" maxlength="14" placeholder="TON PSEUDO" />
        <button id="saveNameBtn" class="redeemBtn" style="background:#ff44cc; color:#fff;">ENREGISTRER</button>
      </div>
      <button id="launchCompBtn" class="playCompBtn">⚔️ LANCER COMPÉTITION</button>
    </div>
  </div>

  <!-- BOUTIQUE PREMIUM -->
  <div id="shopOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle">🛒 BOUTIQUE VIP &amp; SKINS EXCLUSIFS</div>
      <button id="closeShopBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div id="shopGrid" class="shopGrid"></div>

    <div class="redeemBar">
      <div style="display:flex; align-items:center; gap:6px;">
        <span style="font-size:11px; color:#00f2ff; font-weight:bold;">🔑 Code :</span>
        <input id="redeemInput" class="redeemInput" type="text" placeholder="VIP-OMEGA-2026" />
        <button id="redeemBtn" class="redeemBtn">OK</button>
      </div>
      <span id="redeemMsg">Entrez le code reçu après paiement</span>
    </div>
  </div>

  <canvas id="gameCanvas" width="960" height="540" tabindex="0"></canvas>
</div>

<script>
// =============================================================================
// A. PARAMÈTRES BOUTIQUE, 10 ÉTAPES (VITESSE NORMALE) & 16 SKINS
// =============================================================================
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const gameWrapper = document.getElementById('gameWrapper');

const shopBtn = document.getElementById('shopBtn');
const shopOverlay = document.getElementById('shopOverlay');
const closeShopBtn = document.getElementById('closeShopBtn');
const shopGrid = document.getElementById('shopGrid');
const redeemInput = document.getElementById('redeemInput');
const redeemBtn = document.getElementById('redeemBtn');
const redeemMsg = document.getElementById('redeemMsg');

const compBtn = document.getElementById('compBtn');
const compOverlay = document.getElementById('compOverlay');
const closeCompBtn = document.getElementById('closeCompBtn');
const lbBody = document.getElementById('lbBody');
const playerNameInput = document.getElementById('playerNameInput');
const saveNameBtn = document.getElementById('saveNameBtn');
const launchCompBtn = document.getElementById('launchCompBtn');

const adminBtn = document.getElementById('adminBtn');
const adminOverlay = document.getElementById('adminOverlay');
const closeAdminBtn = document.getElementById('closeAdminBtn');
const refreshAdminBtn = document.getElementById('refreshAdminBtn');
const adminOnlineVal = document.getElementById('adminOnlineVal');
const adminRunsVal = document.getElementById('adminRunsVal');
const adminSessionsVal = document.getElementById('adminSessionsVal');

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

let totalRunsPlayed = parseInt(localStorage.getItem('cyber_dash_runs_v1') || '0', 10);
let sessionCount = parseInt(localStorage.getItem('cyber_dash_sessions_v1') || '0', 10) + 1;
localStorage.setItem('cyber_dash_sessions_v1', String(sessionCount));

function getEstimatedOnlinePlayers() {
  const minuteBucket = Math.floor(Date.now() / 60000);
  const wave = Math.sin(minuteBucket * 0.7) * 3 + Math.cos(minuteBucket * 0.3) * 2;
  return Math.max(1, Math.round(11 + wave));
}

function renderAdminModal() {
  adminOnlineVal.textContent = `~${getEstimatedOnlinePlayers()} (estim.)`;
  adminRunsVal.textContent = String(totalRunsPlayed);
  adminSessionsVal.textContent = String(sessionCount);
}

let playerPseudo = localStorage.getItem('cyber_dash_pseudo_v1') || 'TOI (JOUEUR)';
let bestCompScore = parseInt(localStorage.getItem('cyber_dash_comp_best_v1') || '0', 10);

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
  { id: 'CARRE_CYBER',   name: 'CARRÉ CYBER',       xpReq: 0,     exclusive: false, color: '#00f2ff', accent: '#ffffff', trail: 'rgba(0, 242, 255, 0.32)' },
  { id: 'ORBE_PLASMA',   name: 'ORBE PLASMA',       xpReq: 500,   exclusive: false, color: '#00ff88', accent: '#ccffea', trail: 'rgba(0, 255, 136, 0.32)' },
  { id: 'FLECHE_SUP',    name: 'FLÈCHE SUPERSONIC', xpReq: 1200,  exclusive: false, color: '#ff2666', accent: '#ffd6e2', trail: 'rgba(255, 38, 102, 0.32)' },
  { id: 'CRISTAL_PRISM', name: 'CRISTAL PRISME',    xpReq: 2200,  exclusive: false, color: '#38b6ff', accent: '#ffffff', trail: 'rgba(56, 182, 255, 0.34)' },
  { id: 'SHURIKEN',      name: 'ÉTOILE NINJA',      xpReq: 3500,  exclusive: false, color: '#b366ff', accent: '#f0e0ff', trail: 'rgba(179, 102, 255, 0.35)' },
  { id: 'TRIDENT',       name: 'TRIDENT NÉON',      xpReq: 5000,  exclusive: false, color: '#ff00aa', accent: '#ffe6f7', trail: 'rgba(255, 0, 170, 0.35)' },
  { id: 'TITAN_HEX',     name: 'BOUCLIER TITAN',    xpReq: 7000,  exclusive: false, color: '#ffaa00', accent: '#ffffff', trail: 'rgba(255, 170, 0, 0.35)' },
  { id: 'COURONNE',      name: 'COURONNE ROYALE',   xpReq: 9500,  exclusive: false, color: '#ffd900', accent: '#ffffff', trail: 'rgba(255, 217, 0, 0.36)' },
  { id: 'ECLIPSE',       name: 'ÉCLIPSE SOLAIRE',   xpReq: 12500, exclusive: false, color: '#ff5500', accent: '#ffd900', trail: 'rgba(255, 85, 0, 0.38)' },
  { id: 'DRAGON_CYBER',  name: 'DRAGON CYBER',      xpReq: 16000, exclusive: false, color: '#00ff66', accent: '#ff2666', trail: 'rgba(0, 255, 102, 0.38)' },
  { id: 'PHENIX',        name: 'PHÉNIX OMEGA',      xpReq: 20000, exclusive: false, color: '#ff7700', accent: '#00f2ff', trail: 'rgba(255, 119, 0, 0.40)' },
  { id: 'DIEU_COSMIQUE', name: 'DIEU COSMIQUE',     xpReq: 25000, exclusive: false, color: '#ffffff', accent: '#00f2ff', trail: 'rgba(255, 255, 255, 0.42)' },
  { id: 'EMPEREUR_VIP',  name: 'EMPÉREUR VIP 👑',   xpReq: 0,     exclusive: true,  shopLabel: 'Pass VIP (4,99 €)',    color: '#ffd900', accent: '#ff2666', trail: 'rgba(255, 217, 0, 0.45)' },
  { id: 'TROU_NOIR',     name: 'TROU NOIR 🌌',      xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (2,99 €)',    color: '#b366ff', accent: '#00f2ff', trail: 'rgba(179, 102, 255, 0.45)' },
  { id: 'ZEUS_FOUDRE',   name: 'ZEUS FOUDRE ⚡',    xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (3,49 €)',    color: '#00f2ff', accent: '#ffd900', trail: 'rgba(0, 242, 255, 0.45)' },
  { id: 'LEVIATHAN_OR',  name: 'LÉVIATHAN OR 🐲',   xpReq: 0,     exclusive: true,  shopLabel: 'Boutique (3,99 €)',    color: '#ffaa00', accent: '#ffffff', trail: 'rgba(255, 170, 0, 0.48)' }
];

const THEMES = [
  { name: 'VIOLET CYBER',   bg: '#0d071f', wall: '#1f1447', neon: '#8c33ff', grid: 'rgba(140, 51, 255, 0.18)' },
  { name: 'ROUGE CRIMSON',  bg: '#1a0612', wall: '#3b0d26', neon: '#ff2666', grid: 'rgba(255, 38, 102, 0.18)' },
  { name: 'VERT MATRIX',    bg: '#041a14', wall: '#0a382b', neon: '#00ff88', grid: 'rgba(0, 255, 136, 0.18)' },
  { name: 'OR SOLAIRE',     bg: '#1a1204', wall: '#3b280a', neon: '#ffaa00', grid: 'rgba(255, 170, 0, 0.18)' },
  { name: 'BLEU ABYSSE',    bg: '#051324', wall: '#0d2b4d', neon: '#00f2ff', grid: 'rgba(0, 242, 255, 0.18)' },
  { name: 'ROSE SYNTHWAVE', bg: '#1d0624', wall: '#420d52', neon: '#ff44cc', grid: 'rgba(255, 68, 204, 0.18)' }
];

let totalXP = parseInt(localStorage.getItem('cyber_dash_xp_v2') || '0', 10);
let isVIP = localStorage.getItem('cyber_dash_vip_v1') === 'true';
let ownedExclusiveSkins = JSON.parse(localStorage.getItem('cyber_dash_excl_skins_v1') || '{}');
let usedCodes = JSON.parse(localStorage.getItem('cyber_dash_used_codes_v1') || '{}');
if (isVIP) ownedExclusiveSkins['EMPEREUR_VIP'] = true;

let skinIndex = parseInt(localStorage.getItem('cyber_dash_selected_skin_v2') || '0', 10);
if (skinIndex >= SKINS.length) skinIndex = 0;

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
// C. COMPÉTITION, ADMIN & BOUTIQUE
// =============================================================================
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
  playTone(500, 750, 0.1, 'triangle', 0.12);
});

closeAdminBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  adminOverlay.classList.remove('open');
  ensureGameFocus();
});

refreshAdminBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  renderAdminModal();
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
  if (amount <= 0) return;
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
    spawnParticles(player.x + player.size / 2, player.y + player.size / 2, activeSkin.color, 10);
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

// =============================================================================
// D. LOGIQUE DE JEU, COMPÉTITION, MODE FLYING & AVANTAGES VIP
// =============================================================================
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
      obstacles.push({ type: 'MINE', x: startX, y: y1, w: 44, h: 44, onTop: true });
      if (stageIndex >= 5) {
        obstacles.push({ type: 'MINE', x: startX + 130, y: y2, w: 44, h: 44, onTop: false });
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
    const blockW = 46;
    const blockH = 46;
    const by = onTop ? CEIL_Y : (FLOOR_Y - blockH);
    obstacles.push({ type: 'BLOCK', x: startX, y: by, w: blockW, h: blockH, onTop });

    const sy = onTop ? (CEIL_Y + blockH) : (FLOOR_Y - blockH - spikeH);
    obstacles.push({ type: 'SPIKE', x: startX + 2, y: sy, w: spikeW, h: spikeH, onTop });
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
    gameWrapper.style.boxShadow = `0 0 28px ${t.neon}80`;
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
      nextPortalDist += stg.goalDist ? Math.floor(stg.goalDist * 0.42) : 360;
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
  if (player.trail.length > (turboTimer > 0 || isFlying ? 15 : 10)) player.trail.shift();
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

// =============================================================================
// E. RENDU GRAPHIQUE DES 16 SKINS & DU DÉCOR
// =============================================================================
function drawStyledSkin(skin, x, y, size, inverted = false, isLockedPreview = false) {
  const cx = x + size / 2;
  const cy = y + size / 2;
  const r = size / 2;

  ctx.save();
  ctx.translate(cx, cy);
  if (isLockedPreview) ctx.globalAlpha = 0.45;

  if (isFlying && state === 'JEU' && !isLockedPreview) {
    ctx.rotate(player.vy * 0.055);
  }

  ctx.shadowBlur = 14;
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
    ctx.fillStyle = '#0d071f';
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

    ctx.fillStyle = '#0d071f';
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

    ctx.fillStyle = '#0d071f';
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

function drawModePortal(mp) {
  const x = mp.x;
  const w = mp.w;
  const h = FLOOR_Y - CEIL_Y;
  const mainColor = mp.targetFlying ? '#ff44cc' : '#00f2ff';
  const label = mp.targetFlying ? 'FLYING 🚀' : 'GRAVITY ⚡';

  ctx.save();
  const grad = ctx.createLinearGradient(x, CEIL_Y, x + w, CEIL_Y);
  grad.addColorStop(0, 'rgba(0,0,0,0)');
  grad.addColorStop(0.5, mp.targetFlying ? 'rgba(255, 68, 204, 0.55)' : 'rgba(0, 242, 255, 0.55)');
  grad.addColorStop(1, 'rgba(0,0,0,0)');

  ctx.fillStyle = grad;
  ctx.fillRect(x, CEIL_Y, w, h);

  ctx.strokeStyle = mainColor;
  ctx.lineWidth = 3.5;
  ctx.strokeRect(x + 10, CEIL_Y + 6, w - 20, h - 12);

  ctx.translate(x - 10, CEIL_Y + h / 2);
  ctx.rotate(-Math.PI / 2);
  ctx.font = 'bold 17px Segoe UI, sans-serif';
  ctx.fillStyle = mainColor;
  ctx.textAlign = 'center';
  ctx.fillText(label, 0, 0);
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

function drawLaserBarrier(obs) {
  ctx.save();
  ctx.fillStyle = '#2d1b4e';
  ctx.strokeStyle = '#ffffff';
  ctx.lineWidth = 1.5;
  const capH = 16;
  const capY = obs.onTop ? obs.y : (obs.y + obs.h - capH);
  ctx.fillRect(obs.x - 4, capY, obs.w + 8, capH);
  ctx.strokeRect(obs.x - 4, capY, obs.w + 8, capH);

  const pulse = 0.75 + Math.sin(globalAngle * 3) * 0.25;
  ctx.shadowBlur = 16;
  ctx.shadowColor = '#ff0055';
  ctx.fillStyle = `rgba(255, 0, 85, ${pulse})`;
  ctx.fillRect(obs.x + 4, obs.y, obs.w - 8, obs.h);

  ctx.fillStyle = '#ffffff';
  ctx.fillRect(obs.x + 9, obs.y, obs.w - 18, obs.h);
  ctx.restore();
}

function drawFlyingPillar(obs) {
  ctx.save();
  ctx.fillStyle = '#1b0a33';
  ctx.fillRect(obs.x, obs.y, obs.w, obs.h);
  ctx.strokeStyle = '#ff44cc';
  ctx.lineWidth = 2.5;
  ctx.strokeRect(obs.x + 1, obs.y + 1, obs.w - 2, obs.h - 2);

  ctx.fillStyle = '#ff44cc';
  const tipY = obs.onTop ? (obs.y + obs.h - 10) : obs.y;
  ctx.fillRect(obs.x - 3, tipY, obs.w + 6, 10);
  ctx.restore();
}

function drawSpaceMine(obs) {
  const cx = obs.x + obs.w / 2;
  const cy = obs.y + obs.h / 2;
  const r = obs.w / 2;

  ctx.save();
  ctx.translate(cx, cy);
  ctx.rotate(-globalAngle * 1.4);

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

  ctx.fillStyle = '#0d071f';
  ctx.beginPath();
  ctx.arc(0, 0, r * 0.3, 0, Math.PI * 2);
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
  const stg = STAGES[stageIndex];
  const theme = THEMES[currentThemeIndex];
  const previewSkin = SKINS[skinIndex];
  const activeSkin = getActiveSkin();

  ctx.save();
  if (shakeTime > 0) {
    ctx.translate((Math.random() - 0.5) * 12, (Math.random() - 0.5) * 12);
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

  if (colorFlashAlpha > 0) {
    ctx.fillStyle = theme.neon;
    ctx.globalAlpha = colorFlashAlpha;
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);
    ctx.globalAlpha = 1.0;
  }

  ctx.fillStyle = theme.wall;
  ctx.fillRect(0, 0, canvas.width, CEIL_Y);
  ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);

  ctx.strokeStyle = isFlying && state === 'JEU' ? '#ff44cc' : theme.neon;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y);
  ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y);
  ctx.stroke();

  modePortals.forEach(mp => drawModePortal(mp));
  if (finishPortal) drawFinishPortal(finishPortal);

  turboPads.forEach(pad => {
    ctx.save();
    ctx.fillStyle = pad.used ? '#554422' : '#ff9900';
    ctx.shadowBlur = pad.used ? 0 : 12;
    ctx.shadowColor = '#ff9900';
    ctx.fillRect(pad.x, pad.y, pad.w, pad.h);
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1.5;
    ctx.strokeRect(pad.x, pad.y, pad.w, pad.h);
    ctx.restore();
  });

  if (state === 'JEU' || state === 'VICTORY') {
    player.trail.forEach((t, idx) => {
      const alpha = (idx / player.trail.length) * 0.38;
      ctx.fillStyle = (turboTimer > 0)
        ? `rgba(255, 153, 0, ${alpha})`
        : (isFlying ? `rgba(255, 68, 204, ${alpha})` : activeSkin.trail);
      ctx.globalAlpha = alpha;
      ctx.beginPath();
      ctx.arc(t.x + player.size / 2, t.y + player.size / 2, player.size * 0.44, 0, Math.PI * 2);
      ctx.fill();
    });
    ctx.globalAlpha = 1.0;

    drawStyledSkin(activeSkin, player.x, player.y, player.size, player.inverted, false);

    if (player.hasShield || turboTimer > 0) {
      ctx.strokeStyle = (turboTimer > 0) ? '#ff9900' : '#00f2ff';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.arc(player.x + player.size / 2, player.y + player.size / 2, player.size * 0.78, 0, Math.PI * 2);
      ctx.stroke();
    }
    if (magnetTimer > 0) {
      ctx.strokeStyle = 'rgba(179, 102, 255, 0.55)';
      ctx.lineWidth = 2;
      ctx.setLineDash([6, 6]);
      ctx.beginPath();
      ctx.arc(player.x + player.size / 2, player.y + player.size / 2, player.size * 1.15, globalAngle, globalAngle + Math.PI * 2);
      ctx.stroke();
      ctx.setLineDash([]);
    }
  }

  obstacles.forEach(obs => {
    if (obs.type === 'SPIKE') drawGeometrySpike(obs);
    else if (obs.type === 'LASER') drawLaserBarrier(obs);
    else if (obs.type === 'PILLAR') drawFlyingPillar(obs);
    else if (obs.type === 'MINE') drawSpaceMine(obs);
    else drawGeometryBlock(obs);
  });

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

  magnets.forEach(m => {
    drawPolygon(4, m.x, m.y, m.r, -globalAngle, '#b366ff', '#ffffff');
  });

  particles.forEach(p => {
    ctx.globalAlpha = Math.max(0, p.life);
    ctx.fillStyle = p.color;
    ctx.fillRect(p.x, p.y, p.size, p.size);
  });
  ctx.globalAlpha = 1.0;

  if (modeBannerTimer > 0 && state === 'JEU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.88)';
    ctx.strokeStyle = isFlying ? '#ff44cc' : theme.neon;
    ctx.lineWidth = 2;
    ctx.fillRect(canvas.width / 2 - 270, CEIL_Y + 12, 540, 36);
    ctx.strokeRect(canvas.width / 2 - 270, CEIL_Y + 12, 540, 36);

    ctx.textAlign = 'center';
    ctx.font = 'bold 15px Segoe UI, sans-serif';
    ctx.fillStyle = isFlying ? '#ff44cc' : theme.neon;
    ctx.fillText(modeBannerText, canvas.width / 2, CEIL_Y + 35);
  }

  if (unlockBannerTimer > 0) {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.92)';
    ctx.strokeStyle = '#ffd900';
    ctx.lineWidth = 2.5;
    ctx.fillRect(canvas.width / 2 - 235, FLOOR_Y + 10, 470, 44);
    ctx.strokeRect(canvas.width / 2 - 235, FLOOR_Y + 10, 470, 44);

    ctx.textAlign = 'center';
    ctx.font = 'bold 17px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`🔓 DÉBLOQUÉ : ${lastUnlockedSkinName} !`, canvas.width / 2, FLOOR_Y + 38);
  }

  ctx.textAlign = 'center';
  if (state === 'JEU') {
    const totalScore = getCurrentScore();
    const pct = getProgressPercent();

    ctx.textAlign = 'left';
    ctx.font = 'bold 17px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`SCORE : ${totalScore}`, 14, 38);

    ctx.fillStyle = '#ffd900';
    ctx.font = 'bold 13px Segoe UI, sans-serif';
    ctx.fillText(isVIP ? `👑 VIP ×2` : `⚡ ${totalXP} XP`, 135, 38);

    ctx.fillStyle = theme.neon;
    ctx.font = 'bold 13px Segoe UI, sans-serif';
    ctx.fillText(`🎨 ${secondsToNextColor}s`, 222, 38);

    if (pct !== null) {
      const barW = 110;
      const barH = 12;
      const barX = 278;
      const barY = 27;

      ctx.fillStyle = 'rgba(0, 0, 0, 0.55)';
      ctx.fillRect(barX, barY, barW, barH);
      ctx.strokeStyle = stg.color;
      ctx.lineWidth = 1.5;
      ctx.strokeRect(barX, barY, barW, barH);

      ctx.fillStyle = stg.color;
      ctx.fillRect(barX + 2, barY + 2, (barW - 4) * (pct / 100), barH - 4);

      ctx.fillStyle = '#ffffff';
      ctx.font = 'bold 12.5px Segoe UI, sans-serif';
      ctx.fillText(`${pct}%`, barX + barW + 6, 37);
    }
  } else if (state === 'MENU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.78)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.textAlign = 'left';
    ctx.font = 'bold 14px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    const vipTag = isVIP ? '  •  👑 VIP ACTIF' : '';
    ctx.fillText(`⚡ ${totalXP} XP  •  🎨 ${getUnlockedSkinCount()}/${SKINS.length}  •  🏆 ${getCompletedCount()}/10${vipTag}`, 14, 38);

    const isUnlocked = isSkinUnlocked(previewSkin);
    drawStyledSkin(previewSkin, canvas.width / 2 - 28, 84, 56, false, !isUnlocked);

    ctx.textAlign = 'center';
    ctx.font = 'bold 14px Segoe UI, sans-serif';
    ctx.fillStyle = isUnlocked ? previewSkin.color : '#ff7777';
    let skinStatus = '';
    if (isUnlocked) {
      skinStatus = `SKIN ${skinIndex + 1}/${SKINS.length} : ${previewSkin.name} (DÉBLOQUÉ)`;
    } else if (previewSkin.exclusive) {
      skinStatus = `🔒 EXCLUSIF : ${previewSkin.name} — Disponible dans la 🛒 BOUTIQUE (${previewSkin.shopLabel})`;
    } else {
      skinStatus = `🔒 SKIN ${skinIndex + 1}/${SKINS.length} : ${previewSkin.name} — Requis : ${previewSkin.xpReq} XP`;
    }
    ctx.fillText(skinStatus, canvas.width / 2, 162);

    ctx.font = 'bold 46px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('CYBER DASH', canvas.width / 2, 212);

    const goalText = stg.goalDist ? `${stg.goalDist} m (×${stg.mult} pts)` : `Survie illimitée (×${stg.mult} pts)`;
    ctx.font = 'bold 19px Segoe UI, sans-serif';
    ctx.fillStyle = stg.color;
    ctx.fillText(`${stg.icon} ${stg.label} — ${goalText}`, canvas.width / 2, 246);

    ctx.font = '15.5px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(stg.desc, canvas.width / 2, 278);

    const nextSkin = getNextLockedSkin();
    ctx.font = '14.5px Segoe UI, sans-serif';
    ctx.fillStyle = '#d0c4ff';
    if (nextSkin) {
      ctx.fillText(`Prochain skin XP : ${nextSkin.name} (${nextSkin.xpReq} XP)  •  Ouvre la 🛒 BOUTIQUE pour le Pass VIP !`, canvas.width / 2, 308);
    } else {
      ctx.fillText('🏆 Tous les skins XP sont débloqués ! Découvre les exclusivités dans la 🛒 BOUTIQUE.', canvas.width / 2, 308);
    }

    const bestInMode = records[stg.id] || 0;
    const statusBadge = completedLevels[stg.id] ? '⭐ TERMINÉE' : 'NON TERMINÉE';
    ctx.font = 'bold 18px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`RECORD : ${bestInMode}  •  STATUT : ${statusBadge}`, canvas.width / 2, 352);

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('▶ TOUCHE L’ÉCRAN / ESPACE POUR JOUER', canvas.width / 2, 412);

    if (window.innerHeight > window.innerWidth) {
      ctx.font = 'bold 13.5px Segoe UI, sans-serif';
      ctx.fillStyle = '#ff9900';
      ctx.fillText('📱 Astuce : tourne ton téléphone à l’horizontale pour un écran encore plus grand !', canvas.width / 2, 446);
    }

  } else if (state === 'GAMEOVER') {
    const finalScore = getCurrentScore();
    const bestInMode = records[stg.id] || 0;
    const pct = getProgressPercent();

    ctx.fillStyle = 'rgba(13, 7, 31, 0.78)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 44px Segoe UI, sans-serif';
    ctx.fillStyle = '#ff2666';
    ctx.fillText('CRASH !', canvas.width / 2, 175);

    if (pct !== null) {
      ctx.font = 'bold 22px Segoe UI, sans-serif';
      ctx.fillStyle = stg.color;
      ctx.fillText(`${stg.label} — Progression : ${pct}%`, canvas.width / 2, 215);
    }

    ctx.font = 'bold 24px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score : ${finalScore}   |   Record : ${bestInMode}`, canvas.width / 2, 260);

    const vipNote = isVIP ? ' (Bonus VIP ×2 inclus !)' : '';
    ctx.font = 'bold 20px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`⚡ +${lastEarnedXP} XP gagnés${vipNote} — Total : ${totalXP} XP`, canvas.width / 2, 302);

    if (isNewRecord) {
      ctx.font = 'bold 20px Segoe UI, sans-serif';
      ctx.fillStyle = '#00ff88';
      ctx.fillText('★ NOUVEAU RECORD ! ★', canvas.width / 2, 340);
    }

    ctx.font = 'bold 22px Segoe UI, sans-serif';
    ctx.fillStyle = '#00f2ff';
    ctx.fillText('↻ TOUCHE / ESPACE POUR RÉESSAYER', canvas.width / 2, 408);

  } else if (state === 'VICTORY') {
    const finalScore = getCurrentScore();
    const bestInMode = records[stg.id] || 0;

    ctx.fillStyle = 'rgba(4, 26, 20, 0.80)';
    ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);

    ctx.font = 'bold 44px Segoe UI, sans-serif';
    ctx.fillStyle = '#00ff88';
    ctx.fillText('🏆 ÉTAPE TERMINÉE ! 100%', canvas.width / 2, 170);

    ctx.font = 'bold 21px Segoe UI, sans-serif';
    ctx.fillStyle = stg.color;
    ctx.fillText(`${stg.label} COMPLÉTÉE (+350 pts bonus)`, canvas.width / 2, 212);

    ctx.font = 'bold 24px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffffff';
    ctx.fillText(`Score Final : ${finalScore}   |   Record : ${bestInMode}`, canvas.width / 2, 258);

    const vipNote = isVIP ? ' (VIP ×2 !)' : '';
    ctx.font = 'bold 21px Segoe UI, sans-serif';
    ctx.fillStyle = '#ffd900';
    ctx.fillText(`⚡ +${lastEarnedXP} XP GAGNÉS${vipNote} ! (Total : ${totalXP} XP)`, canvas.width / 2, 302);

    const nextLabel = (stageIndex < STAGES.length - 1)
      ? `▶ TOUCHE POUR PASSER À : ${STAGES[stageIndex + 1].label}`
      : '▶ TOUCHE POUR JOUER EN MODE INFINI';

    ctx.font = 'bold 21px Segoe UI, sans-serif';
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
# 3. AFFICHAGE PLEIN ÉCRAN DANS STREAMLIT
# ==============================================================================
components.html(GAME_HTML, height=800, scrolling=False)
