import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Cyber Dash - Geometry Dash Edition",
    page_icon="📐",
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
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<style>
  * {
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
    transition: border-color 0.4s ease, box-shadow 0.4s ease;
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
    gap: 4px;
    z-index: 10;
    max-width: 96%;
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
  .modalOverlay {
    display: none;
    position: absolute;
    inset: 0;
    background: rgba(9, 4, 24, 0.97);
    z-index: 25;
    padding: 10px 15px;
    flex-direction: column;
    justify-content: space-between;
    overflow-y: auto;
    gap: 6px;
  }
  .modalOverlay.open {
    display: flex;
  }
  .modalHeader {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid rgba(255, 217, 0, 0.35);
    padding-bottom: 5px;
    gap: 8px;
  }
  .modalTitle {
    font-size: 15px;
    font-weight: 800;
    color: #ffd900;
  }
  .closeModalBtn {
    background: #ff2666;
    color: #ffffff;
    border: none;
    border-radius: 7px;
    padding: 5px 11px;
    font-weight: bold;
    cursor: pointer;
    font-size: 11.5px;
    flex-shrink: 0;
  }
  .shopGrid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 7px;
    flex: 1;
  }
  .shopCard {
    background: rgba(28, 17, 64, 0.95);
    border: 1.5px solid #8c33ff;
    border-radius: 9px;
    padding: 7px 9px;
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
    margin-bottom: 2px;
  }
  .cardTitle {
    font-size: 12.5px;
    font-weight: bold;
    color: #ffffff;
  }
  .cardDesc {
    font-size: 10px;
    color: #cfc6f5;
    line-height: 1.2;
  }
  .buyBtn {
    margin-top: 5px;
    width: 100%;
    padding: 5px 0;
    border-radius: 6px;
    border: none;
    font-weight: 800;
    font-size: 11.5px;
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
  .actionBar {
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
  .textInput {
    background: #0d071f;
    border: 1px solid #8c33ff;
    border-radius: 6px;
    color: #ffffff;
    padding: 5px 8px;
    font-size: 11.5px;
    font-weight: bold;
    width: 130px;
    text-transform: uppercase;
    user-select: text;
    -webkit-user-select: text;
  }
  .actionBtn {
    background: #00f2ff;
    color: #090418;
    border: none;
    border-radius: 6px;
    padding: 5px 9px;
    font-weight: 800;
    font-size: 11px;
    cursor: pointer;
  }
  .duoBox {
    background: linear-gradient(135deg, rgba(16, 42, 56, 0.95), rgba(35, 14, 64, 0.95));
    border: 1.5px solid #00ff88;
    border-radius: 9px;
    padding: 8px 12px;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .duoRow {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 6px;
  }
  .duoCodeBadge {
    background: #0d071f;
    border: 1.5px dashed #ffd900;
    color: #ffd900;
    font-weight: 900;
    font-size: 12.5px;
    padding: 3px 9px;
    border-radius: 6px;
    letter-spacing: 1px;
  }
  .lbTable {
    width: 100%;
    border-collapse: collapse;
    font-size: 11.5px;
  }
  .lbTable th {
    text-align: left;
    padding: 4px 8px;
    color: #00f2ff;
    border-bottom: 1.5px solid #8c33ff;
    font-size: 10.5px;
  }
  .lbTable td {
    padding: 4px 8px;
    border-bottom: 1px solid rgba(140, 51, 255, 0.22);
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
    padding: 6px 12px;
    font-weight: 800;
    font-size: 11.5px;
    cursor: pointer;
  }
  .playDuoBtn {
    background: linear-gradient(90deg, #00ff88, #00ccff);
    color: #090418;
    border: none;
    border-radius: 7px;
    padding: 6px 12px;
    font-weight: 800;
    font-size: 11.5px;
    cursor: pointer;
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
      max-width: 96%;
    }
    .hudBtn {
      padding: 4px 6px;
      font-size: 10px;
    }
    .shopGrid {
      grid-template-columns: repeat(2, 1fr);
    }
  }
  @media (max-width: 520px) {
    .shopGrid {
      grid-template-columns: 1fr;
    }
  }
</style>
</head>
<body tabindex="0">

<div id="gameWrapper" tabindex="0">
  <div class="topControls">
    <button id="compBtn" class="hudBtn compBtnStyle" tabindex="-1">🏆 COMPÉTITION &amp; DUO</button>
    <button id="shopBtn" class="hudBtn shopBtnStyle" tabindex="-1">🛒 BOUTIQUE</button>
    <button id="diffBtn" class="hudBtn" tabindex="-1">🟢 ÉTAPE 1</button>
    <button id="skinBtn" class="hudBtn" tabindex="-1">🎨 SKIN 1/16</button>
    <button id="soundBtn" class="hudBtn" tabindex="-1">🔊</button>
  </div>

  <div id="compOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle" style="color:#ff44cc;">🏆 ARÈNE COMPÉTITION — DUEL 1v1 &amp; INVITATION DUO AMI</div>
      <button id="closeCompBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div class="duoBox">
      <div class="duoRow">
        <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
          <span style="font-size:12px; font-weight:800; color:#00ff88;">🤝 INVITER UN AMI :</span>
          <span id="myDuoCodeDisplay" class="duoCodeBadge">DUO-4821</span>
          <button id="newDuoCodeBtn" class="actionBtn" style="background:#2b224a; color:#ffd900; border:1px solid #ffd900;">↻ NOUVEAU</button>
          <button id="shareWhatsAppBtn" class="actionBtn" style="background:#25D366; color:#090418;">📲 WHATSAPP</button>
          <button id="copyInviteBtn" class="actionBtn" style="background:#00f2ff; color:#090418;">📋 COPIER LIEN</button>
        </div>
        <span id="inviteStatusMsg" style="font-size:11px; color:#ffd900; font-weight:bold;">Envoie ce lien à ton ami pour jouer en Duo !</span>
      </div>

      <div class="duoRow">
        <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
          <span style="font-size:11.5px; color:#ffffff; font-weight:bold;">👥 Ton Ami :</span>
          <input id="friendNameInput" class="textInput" style="width:110px;" type="text" maxlength="12" placeholder="PRÉNOM AMI">
          <input id="joinCodeInput" class="textInput" style="width:105px;" type="text" maxlength="10" placeholder="CODE REÇU">
          <button id="joinDuoBtn" class="actionBtn" style="background:#ffd900; color:#090418;">VALIDER</button>
        </div>
        <div style="display:flex; gap:6px; flex-wrap:wrap;">
          <button id="launchDuoLocalBtn" class="playDuoBtn">🎮 LANCER DUO AMI</button>
          <button id="launchComp1v1Btn" class="playCompBtn">⚔️ DUEL 1v1</button>
        </div>
      </div>
    </div>

    <div style="overflow-y:auto; flex:1;">
      <table class="lbTable">
        <thead>
          <tr>
            <th>RANG</th>
            <th>JOUEUR / ÉQUIPE DUO</th>
            <th>LIGUE</th>
            <th>RECORD</th>
          </tr>
        </thead>
        <tbody id="lbBody"></tbody>
      </table>
    </div>

    <div class="actionBar" style="border-color:#ff44cc;">
      <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
        <span style="font-size:11.5px; color:#ff44cc; font-weight:bold;">👤 Ton Pseudo :</span>
        <input id="playerNameInput" class="textInput" type="text" maxlength="14" placeholder="TON PSEUDO">
        <button id="saveNameBtn" class="actionBtn" style="background:#ff44cc; color:#fff;">ENREGISTRER</button>
      </div>
      <span id="playerStatsSummary" style="font-size:11px; color:#cfc6f5;"></span>
    </div>
  </div>

  <div id="shopOverlay" class="modalOverlay">
    <div class="modalHeader">
      <div class="modalTitle">🛒 BOUTIQUE VIP &amp; SKINS EXCLUSIFS</div>
      <button id="closeShopBtn" class="closeModalBtn">✕ FERMER</button>
    </div>

    <div id="shopGrid" class="shopGrid"></div>

    <div class="actionBar">
      <div style="display:flex; align-items:center; gap:6px;">
        <span style="font-size:11px; color:#00f2ff; font-weight:bold;">🔑 Code :</span>
        <input id="redeemInput" class="textInput" type="text" placeholder="VIP-OMEGA-2026">
        <button id="redeemBtn" class="actionBtn">OK</button>
      </div>
      <span id="redeemMsg" style="font-size:11px; font-weight:bold; color:#ffd900;">Entrez le code reçu après paiement</span>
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
const playerStatsSummary = document.getElementById('playerStatsSummary');

const myDuoCodeDisplay = document.getElementById('myDuoCodeDisplay');
const newDuoCodeBtn = document.getElementById('newDuoCodeBtn');
const shareWhatsAppBtn = document.getElementById('shareWhatsAppBtn');
const copyInviteBtn = document.getElementById('copyInviteBtn');
const inviteStatusMsg = document.getElementById('inviteStatusMsg');
const friendNameInput = document.getElementById('friendNameInput');
const joinCodeInput = document.getElementById('joinCodeInput');
const joinDuoBtn = document.getElementById('joinDuoBtn');
const launchDuoLocalBtn = document.getElementById('launchDuoLocalBtn');
const launchComp1v1Btn = document.getElementById('launchComp1v1Btn');

const shopBtn = document.getElementById('shopBtn');
const shopOverlay = document.getElementById('shopOverlay');
const closeShopBtn = document.getElementById('closeShopBtn');
const shopGrid = document.getElementById('shopGrid');
const redeemInput = document.getElementById('redeemInput');
const redeemBtn = document.getElementById('redeemBtn');
const redeemMsg = document.getElementById('redeemMsg');

const diffBtn = document.getElementById('diffBtn');
const skinBtn = document.getElementById('skinBtn');
const soundBtn = document.getElementById('soundBtn');

const WALL_H = 65;
const FLOOR_Y = canvas.height - WALL_H;
const CEIL_Y = WALL_H;

// Physique Geometry Dash (saut par impulsion + gravité continue)
const JUMP_VELOCITY = -13.2;
const GRAVITY = 0.68;
const MAX_FALL_SPEED = 14.5;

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

let rngSeed = 123456;
function setSeedFromCode(codeStr) {
  let h = 2166136261;
  for (let i = 0; i < codeStr.length; i++) {
    h ^= codeStr.charCodeAt(i);
    h = Math.imul(h, 16777619);
  }
  rngSeed = (h >>> 0) || 987654;
}
function nextRand() {
  rngSeed = (rngSeed * 1664525 + 1013904223) >>> 0;
  return rngSeed / 4294967296;
}

const COMP_RIVALS = [
  { name: 'NEO_ATLAS',    score: 4850, skill: 0.96, isBot: true },
  { name: 'SHADOW_RABAT', score: 3920, skill: 0.92, isBot: true },
  { name: 'VALKYRIE_X',   score: 3150, skill: 0.88, isBot: true },
  { name: 'CYBER_WOLF',   score: 2480, skill: 0.84, isBot: true },
  { name: 'NOVA_STRIKE',  score: 1920, skill: 0.79, isBot: true },
  { name: 'KIRA_PULSE',   score: 1450, skill: 0.74, isBot: true },
  { name: 'ZENITH_PRO',   score: 1050, skill: 0.68, isBot: true },
  { name: 'APEX_RUNNER',  score: 720,  skill: 0.62, isBot: true },
  { name: 'PIXEL_GHOST',  score: 450,  skill: 0.55, isBot: true }
];

let playerPseudo = localStorage.getItem('cyber_dash_pseudo_v1') || 'YAHYA';
let friendPseudo = localStorage.getItem('cyber_dash_friend_v1') || 'MON AMI';
let bestCompScore = parseInt(localStorage.getItem('cyber_dash_comp_best_v1') || '0', 10);
let bestDuoScore = parseInt(localStorage.getItem('cyber_dash_duo_best_v1') || '0', 10);

function generateDuoCode() {
  return 'DUO-' + Math.floor(1000 + Math.random() * 9000);
}

let activeDuoCode = localStorage.getItem('cyber_dash_duo_code_v1') || generateDuoCode();
localStorage.setItem('cyber_dash_duo_code_v1', activeDuoCode);

let receivedInviteHost = '';
try {
  const urlParams = new URLSearchParams(window.location.search);
  const invitedCode = urlParams.get('duo');
  const hostName = urlParams.get('host');
  if (invitedCode) {
    activeDuoCode = invitedCode.toUpperCase();
    localStorage.setItem('cyber_dash_duo_code_v1', activeDuoCode);
    if (hostName) {
      receivedInviteHost = hostName.toUpperCase();
      friendPseudo = receivedInviteHost;
      localStorage.setItem('cyber_dash_friend_v1', friendPseudo);
    }
  }
} catch (e) {}

function buildInviteShareText() {
  const inviteLink = `https://cyber-dash.streamlit.app/?duo=${encodeURIComponent(activeDuoCode)}&host=${encodeURIComponent(playerPseudo)}`;
  return `🚀 Salut ! ${playerPseudo} t'invite à jouer en DUO sur CYBER DASH !\n🔑 Code Salon : ${activeDuoCode}\n👉 Lien : ${inviteLink}`;
}

function getLeagueRank(score) {
  if (score >= 4500) return '👑 GRAND MAÎTRE';
  if (score >= 3000) return '💎 DIAMANT';
  if (score >= 1800) return '🥇 OR';
  if (score >= 900)  return '🥈 ARGENT';
  return '🥉 BRONZE';
}

function getCompetitionLeaderboard() {
  const list = COMP_RIVALS.map(r => ({ ...r }));
  list.push({ name: `${playerPseudo} (1v1)`, score: bestCompScore, isBot: false });
  if (bestDuoScore > 0) {
    list.push({ name: `🤝 ${playerPseudo} & ${friendPseudo}`, score: bestDuoScore, isBot: false });
  }
  list.sort((a, b) => b.score - a.score);
  return list.slice(0, 10);
}

function getPlayerCompPosition(scoreToTest = bestCompScore) {
  const list = COMP_RIVALS.map(r => r.score);
  list.push(scoreToTest);
  list.sort((a, b) => b - a);
  return list.indexOf(scoreToTest) + 1;
}

function renderCompetitionModal() {
  playerNameInput.value = playerPseudo;
  friendNameInput.value = friendPseudo;
  myDuoCodeDisplay.textContent = activeDuoCode;
  playerStatsSummary.textContent = `Parties jouées : ${totalRunsPlayed} • Sessions : ${sessionCount} • ~${getEstimatedOnlinePlayers()} en ligne (estim.)`;

  if (receivedInviteHost) {
    inviteStatusMsg.style.color = '#00ff88';
    inviteStatusMsg.textContent = `🎉 Invitation de ${receivedInviteHost} activée (${activeDuoCode}) !`;
  }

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

const SHOP_ITEMS = [
  {
    id: 'VIP_PASS', type: 'VIP', badge: '👑 OFFRE POPULAIRE', badgeBg: '#ffd900', badgeColor: '#090418',
    title: 'PASS VIP ÉTERNEL', desc: 'XP ×2 à vie + Bouclier au départ (hors Compétition) + Skin EMPÉREUR VIP !',
    priceLabel: '4,99 €', secretCode: 'VIP-OMEGA-2026', paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_TROU_NOIR', type: 'EXCLUSIVE_SKIN', skinId: 'TROU_NOIR', badge: '🌌 SKIN EXCLUSIF', badgeBg: '#b366ff', badgeColor: '#ffffff',
    title: 'TROU NOIR SUPRÊME', desc: 'Skin collector exclusif avec vortex gravitationnel animé.',
    priceLabel: '2,99 €', secretCode: 'BLACKHOLE-99', paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_ZEUS', type: 'EXCLUSIVE_SKIN', skinId: 'ZEUS_FOUDRE', badge: '⚡ SKIN EXCLUSIF', badgeBg: '#00f2ff', badgeColor: '#090418',
    title: 'ZEUS FOUDRE DIVINE', desc: 'Skin collector exclusif avec éclairs haute tension permanents.',
    priceLabel: '3,49 €', secretCode: 'ZEUS-BOLT-77', paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'SKIN_LEVIATHAN', type: 'EXCLUSIVE_SKIN', skinId: 'LEVIATHAN_OR', badge: '🐲 ÉDITION LIMITÉE', badgeBg: '#ff9900', badgeColor: '#090418',
    title: 'LÉVIATHAN D’OR PUR', desc: 'Dragon impérial forgé en or massif avec aura royale dorée.',
    priceLabel: '3,99 €', secretCode: 'DRAGON-GOLD-88', paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'XP_PACK_5000', type: 'XP_PACK', xpAmount: 5000, badge: '⚡ PACK DÉMARRAGE', badgeBg: '#00ff88', badgeColor: '#090418',
    title: '+5 000 XP INSTANTANÉS', desc: 'Débloque immédiatement plusieurs skins de la collection XP !',
    priceLabel: '1,99 €', secretCode: 'XP5000-BOOST', paymentUrl: 'https://gumroad.com'
  },
  {
    id: 'XP_PACK_15000', type: 'XP_PACK', xpAmount: 15000, badge: '🔥 MÉGA PACK XP', badgeBg: '#ff2666', badgeColor: '#ffffff',
    title: '+15 000 XP INSTANTANÉS', desc: 'Propulse ton compte vers les skins légendaires en un clic !',
    priceLabel: '4,49 €', secretCode: 'XP15000-MAX', paymentUrl: 'https://gumroad.com'
  }
];

const STAGES = [
  { id: 'ETAPE_1',     label: 'ÉTAPE 1 : GEOMETRY DASH',      shortLabel: 'ÉTAPE 1',     icon: '🟢', color: '#00ff88', baseSpeed: 6.8,  accel: 0.0008, spawnGap: 320, maxSpikes: 1, shieldRate: 0.20, turboRate: 0.25, laserRate: 0.00, magnetRate: 0.15, mult: 1.0, goalDist: 350,  flightMode: 'NONE',  isComp: false, isDuo: false, desc: 'Saute au-dessus des pics et blocs ! Maintiens Clic / ESPACE pour sauter en continu.' },
  { id: 'ETAPE_2',     label: 'ÉTAPE 2 : DOUBLE PICS',        shortLabel: 'ÉTAPE 2',     icon: '🟡', color: '#ffd900', baseSpeed: 7.3,  accel: 0.0010, spawnGap: 310, maxSpikes: 2, shieldRate: 0.18, turboRate: 0.25, laserRate: 0.00, magnetRate: 0.18, mult: 1.2, goalDist: 500,  flightMode: 'NONE',  isComp: false, isDuo: false, desc: 'Paires de pics, blocs et pads de saut.' },
  { id: 'ETAPE_3',     label: 'ÉTAPE 3 : TURBO & BLOCS',      shortLabel: 'ÉTAPE 3',     icon: '🟠', color: '#ff9900', baseSpeed: 7.7,  accel: 0.0011, spawnGap: 300, maxSpikes: 2, shieldRate: 0.16, turboRate: 0.35, laserRate: 0.00, magnetRate: 0.20, mult: 1.5, goalDist: 650,  flightMode: 'NONE',  isComp: false, isDuo: false, desc: 'Enchaîne les sauts sur les blocs et pads turbo.' },
  { id: 'ETAPE_4',     label: 'ÉTAPE 4 : TRIPLE PICS',        shortLabel: 'ÉTAPE 4',     icon: '🔴', color: '#ff2666', baseSpeed: 8.2,  accel: 0.0012, spawnGap: 295, maxSpikes: 3, shieldRate: 0.14, turboRate: 0.25, laserRate: 0.00, magnetRate: 0.22, mult: 1.8, goalDist: 800,  flightMode: 'NONE',  isComp: false, isDuo: false, desc: 'Séries de 3 pics — Timing Geometry Dash !' },
  { id: 'ETAPE_5',     label: 'ÉTAPE 5 : PORTAIL SHIP 🚀',    shortLabel: 'ÉTAPE 5',     icon: '🟣', color: '#b366ff', baseSpeed: 8.6,  accel: 0.0013, spawnGap: 290, maxSpikes: 2, shieldRate: 0.14, turboRate: 0.22, laserRate: 0.25, magnetRate: 0.20, mult: 2.1, goalDist: 950,  flightMode: 'MIXED', isComp: false, isDuo: false, desc: 'Cube + Portail SHIP 🚀 (Maintiens pour monter, relâche pour descendre).' },
  { id: 'ETAPE_6',     label: 'ÉTAPE 6 : ESCADRILLE SHIP 🚀', shortLabel: 'ÉTAPE 6',     icon: '🔵', color: '#00f2ff', baseSpeed: 8.9,  accel: 0.0014, spawnGap: 285, maxSpikes: 3, shieldRate: 0.14, turboRate: 0.20, laserRate: 0.00, magnetRate: 0.24, mult: 2.5, goalDist: 1150, flightMode: 'FULL',  isComp: false, isDuo: false, desc: 'Mode SHIP 🚀 + Aimant — Slalome entre les obstacles.' },
  { id: 'ETAPE_7',     label: 'ÉTAPE 7 : VAGUE SYNTH 🚀',     shortLabel: 'ÉTAPE 7',     icon: '🌪️', color: '#ff5588', baseSpeed: 9.3,  accel: 0.0015, spawnGap: 280, maxSpikes: 3, shieldRate: 0.12, turboRate: 0.35, laserRate: 0.20, magnetRate: 0.22, mult: 2.9, goalDist: 1350, flightMode: 'MIXED', isComp: false, isDuo: false, desc: 'Alternance Cube & SHIP 🚀 avec pads turbo.' },
  { id: 'ETAPE_8',     label: 'ÉTAPE 8 : TEMPÊTE NÉON 🚀',    shortLabel: 'ÉTAPE 8',     icon: '⚡', color: '#ff00ff', baseSpeed: 9.7,  accel: 0.0016, spawnGap: 275, maxSpikes: 3, shieldRate: 0.12, turboRate: 0.30, laserRate: 0.30, magnetRate: 0.24, mult: 3.3, goalDist: 1550, flightMode: 'MIXED', isComp: false, isDuo: false, desc: 'Obstacles rapides, triples pics et passages aériens.' },
  { id: 'ETAPE_9',     label: 'ÉTAPE 9 : CITADELLE CYBER 🚀', shortLabel: 'ÉTAPE 9',     icon: '💎', color: '#00ffcc', baseSpeed: 10.2, accel: 0.0018, spawnGap: 270, maxSpikes: 3, shieldRate: 0.11, turboRate: 0.35, laserRate: 0.00, magnetRate: 0.26, mult: 3.8, goalDist: 1800, flightMode: 'FULL',  isComp: false, isDuo: false, desc: 'Mode SHIP 🚀 (×3.8 pts) — Jackpot XP à l’arrivée.' },
  { id: 'ETAPE_10',    label: 'ÉTAPE 10 : LÉGENDE OMEGA 🚀',  shortLabel: 'ÉTAPE 10',    icon: '👑', color: '#ffd900', baseSpeed: 10.6, accel: 0.0020, spawnGap: 265, maxSpikes: 3, shieldRate: 0.10, turboRate: 0.40, laserRate: 0.30, magnetRate: 0.28, mult: 4.5, goalDist: 2100, flightMode: 'MIXED', isComp: false, isDuo: false, desc: 'Épreuve finale (×4.5 pts) — Sauts & Ship final.' },
  { id: 'INFINI',      label: 'MODE INFINI 🚀',               shortLabel: 'INFINI',      icon: '♾️', color: '#00ff88', baseSpeed: 8.5,  accel: 0.0015, spawnGap: 285, maxSpikes: 3, shieldRate: 0.13, turboRate: 0.28, laserRate: 0.25, magnetRate: 0.24, mult: 2.0, goalDist: null, flightMode: 'MIXED', isComp: false, isDuo: false, desc: 'Survie infinie — Sauts et portails SHIP.' },
  { id: 'COMPETITION', label: 'DUEL 1v1 COMPÉTITION ⚔️',      shortLabel: 'DUEL 1v1',    icon: '⚔️', color: '#ff44cc', baseSpeed: 8.8,  accel: 0.0018, spawnGap: 280, maxSpikes: 3, shieldRate: 0.00, turboRate: 0.25, laserRate: 0.25, magnetRate: 0.00, mult: 3.5, goalDist: null, flightMode: 'MIXED', isComp: true,  isDuo: false, desc: 'Affronte un rival en direct sur la piste.' },
  { id: 'DUO_AMI',     label: 'DUO COMPÉTITIF AMI 🤝',        shortLabel: 'DUO AMI',     icon: '🤝', color: '#00ff88', baseSpeed: 8.4,  accel: 0.0015, spawnGap: 295, maxSpikes: 2, shieldRate: 0.10, turboRate: 0.25, laserRate: 0.20, magnetRate: 0.00, mult: 3.0, goalDist: null, flightMode: 'MIXED', isComp: true,  isDuo: true,  desc: 'Toi = Clic Souris/Écran • Ton Ami = ESPACE.' }
];

const COMP_STAGE_INDEX = STAGES.findIndex(s => s.id === 'COMPETITION');
const DUO_STAGE_INDEX = STAGES.findIndex(s => s.id === 'DUO_AMI');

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
if (skinIndex < 0 || skinIndex >= SKINS.length) skinIndex = 0;

let records = JSON.parse(localStorage.getItem('cyber_dash_10stages_rec') || '{}');
let completedLevels = JSON.parse(localStorage.getItem('cyber_dash_10stages_win') || '{}');

let stageIndex = receivedInviteHost ? DUO_STAGE_INDEX : 0;
let soundOn = true;
let state = 'MENU';

let scoreBonus = 0, distance = 0, speed = 6.8, gridX = 0, shakeTime = 0, isNewRecord = false;
let globalAngle = 0, spawnTimer = 0, lastEarnedXP = 0, lastCompRank = 10;
let unlockBannerTimer = 0, lastUnlockedSkinName = '', finishPortal = null;
let currentThemeIndex = 0, colorFlashAlpha = 0, secondsToNextColor = 30;

let isFlying = false, isHoldingMouse = false, isHoldingSpace = false;
let modeBannerTimer = 0, modeBannerText = '', nextPortalDist = 0, turboTimer = 0, magnetTimer = 0;

const player = {
  x: 135, y: FLOOR_Y - 40, vy: 0, size: 40,
  grounded: true, rotation: 0, hasShield: false, alive: true, trail: []
};
const player2 = {
  x: 190, y: FLOOR_Y - 38, vy: 0, size: 38,
  grounded: true, rotation: 0, alive: true, trail: []
};
const rival = { active: false, name: 'NEO_ATLAS', x: 165, y: FLOOR_Y - 38, size: 38, score: 0, alive: true, skill: 0.85 };

let obstacles = [], modePortals = [], turboPads = [], crystals = [], shields = [], magnets = [], particles = [];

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
  return shopOverlay.classList.contains('open') || compOverlay.classList.contains('open');
}

compBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  isHoldingMouse = isHoldingSpace = false;
  shopOverlay.classList.remove('open');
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

newDuoCodeBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  activeDuoCode = generateDuoCode();
  localStorage.setItem('cyber_dash_duo_code_v1', activeDuoCode);
  myDuoCodeDisplay.textContent = activeDuoCode;
  inviteStatusMsg.style.color = '#ffd900';
  inviteStatusMsg.textContent = `Nouveau salon : ${activeDuoCode} !`;
  playTone(550, 880, 0.1, 'triangle', 0.12);
});

shareWhatsAppBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const msgText = buildInviteShareText();
  navigator.clipboard?.writeText(msgText).catch(() => {});
  window.open(`https://api.whatsapp.com/send?text=${encodeURIComponent(msgText)}`, '_blank');
  inviteStatusMsg.style.color = '#00ff88';
  inviteStatusMsg.textContent = `📲 WhatsApp ouvert (${activeDuoCode}) !`;
  playTone(660, 990, 0.14, 'sine', 0.15);
});

copyInviteBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const msgText = buildInviteShareText();
  navigator.clipboard?.writeText(msgText).catch(() => {});
  inviteStatusMsg.style.color = '#00ff88';
  inviteStatusMsg.textContent = `✅ Lien copié (${activeDuoCode}) !`;
  playTone(660, 990, 0.14, 'sine', 0.15);
});

joinDuoBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const fName = friendNameInput.value.trim().toUpperCase();
  const codeIn = joinCodeInput.value.trim().toUpperCase();
  if (fName.length >= 2) { friendPseudo = fName; localStorage.setItem('cyber_dash_friend_v1', friendPseudo); }
  if (codeIn.length >= 3) { activeDuoCode = codeIn; localStorage.setItem('cyber_dash_duo_code_v1', activeDuoCode); myDuoCodeDisplay.textContent = activeDuoCode; }
  inviteStatusMsg.style.color = '#00ff88';
  inviteStatusMsg.textContent = `✅ Duo prêt avec ${friendPseudo} (${activeDuoCode}) !`;
  renderCompetitionModal();
  playTone(580, 920, 0.12, 'triangle', 0.15);
});

launchDuoLocalBtn.addEventListener('click', (e) => {
  e.stopPropagation();
  const fName = friendNameInput.value.trim().toUpperCase();
  if (fName.length >= 2) { friendPseudo = fName; localStorage.setItem('cyber_dash_friend_v1', friendPseudo); }
  compOverlay.classList.remove('open');
  stageIndex = DUO_STAGE_INDEX;
  updateDiffButtonUI();
  startGame();
  ensureGameFocus();
});

launchComp1v1Btn.addEventListener('click', (e) => {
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
    let isOwned = (item.type === 'VIP' && isVIP) || (item.type === 'EXCLUSIVE_SKIN' && ownedExclusiveSkins[item.skinId]);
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
    isVIP = true; localStorage.setItem('cyber_dash_vip_v1', 'true');
    ownedExclusiveSkins['EMPEREUR_VIP'] = true; localStorage.setItem('cyber_dash_excl_skins_v1', JSON.stringify(ownedExclusiveSkins));
    skinIndex = SKINS.findIndex(s => s.id === 'EMPEREUR_VIP'); localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex);
    lastUnlockedSkinName = 'PASS VIP + EMPÉREUR VIP 👑'; unlockBannerTimer = 220;
  } else if (matched.type === 'EXCLUSIVE_SKIN') {
    ownedExclusiveSkins[matched.skinId] = true; localStorage.setItem('cyber_dash_excl_skins_v1', JSON.stringify(ownedExclusiveSkins));
    const idx = SKINS.findIndex(s => s.id === matched.skinId);
    if (idx !== -1) { skinIndex = idx; localStorage.setItem('cyber_dash_selected_skin_v2', skinIndex); lastUnlockedSkinName = SKINS[idx].name; unlockBannerTimer = 220; }
  } else if (matched.type === 'XP_PACK') {
    usedCodes[code] = true; localStorage.setItem('cyber_dash_used_codes_v1', JSON.stringify(usedCodes));
    addXP(matched.xpAmount, true);
    lastUnlockedSkinName = `+${matched.xpAmount} XP AJOUTÉS !`; unlockBannerTimer = 200;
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
  isHoldingMouse = isHoldingSpace = false;
  compOverlay.classList.remove('open');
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

function isMobileScreen() { return window.innerWidth <= 900; }

function updateDiffButtonUI() {
  const s = STAGES[stageIndex];
  const star = completedLevels[s.id] ? ' ⭐' : '';
  diffBtn.textContent = `${s.icon} ${isMobileScreen() ? s.shortLabel : s.label}${star}`;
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

window.addEventListener('resize', () => { updateDiffButtonUI(); updateSkinButtonUI(); });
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
  for (let i = SKINS.length - 1; i >= 0; i--) if (isSkinUnlocked(SKINS[i])) return SKINS[i];
  return SKINS[0];
}

function tryJump(ent, color) {
  if (!ent.alive || isFlying) return;
  if (ent.grounded) {
    ent.vy = JUMP_VELOCITY;
    ent.grounded = false;
    spawnParticles(ent.x + ent.size / 2, ent.y + ent.size, color, 8);
    playTone(340, 680, 0.11, 'sine', 0.12);
  }
}

function handleInputDown(source) {
  if (isAnyModalOpen()) return;
  ensureGameFocus();
  if (source === 'MOUSE' || source === 'SPACE') ensureAudioContext();

  if (source === 'MOUSE') isHoldingMouse = true;
  if (source === 'SPACE') isHoldingSpace = true;

  if (!isSkinUnlocked(SKINS[skinIndex])) {
    for (let i = SKINS.length - 1; i >= 0; i--) {
      if (isSkinUnlocked(SKINS[i])) { skinIndex = i; updateSkinButtonUI(); break; }
    }
  }

  if (state === 'VICTORY') {
    if (stageIndex < STAGES.length - 1) { stageIndex++; updateDiffButtonUI(); }
    startGame();
    return;
  }
  if (state === 'MENU' || state === 'GAMEOVER') {
    startGame();
    return;
  }

  const stg = STAGES[stageIndex];
  if (state === 'JEU' && !isFlying) {
    if (stg.isDuo) {
      if (source === 'MOUSE') tryJump(player, getActiveSkin().color);
      else if (source === 'SPACE') tryJump(player2, '#00ff88');
    } else {
      tryJump(player, getActiveSkin().color);
    }
  }
}

function handleInputUp(source) {
  if (source === 'MOUSE') isHoldingMouse = false;
  if (source === 'SPACE') isHoldingSpace = false;
}

canvas.addEventListener('pointerdown', (e) => { e.preventDefault(); handleInputDown('MOUSE'); });
window.addEventListener('pointerup', () => handleInputUp('MOUSE'));
window.addEventListener('pointercancel', () => handleInputUp('MOUSE'));

function isActionKey(e) {
  return e.code === 'Space' || e.key === ' ' || e.keyCode === 32 || e.code === 'ArrowUp' || e.code === 'ArrowDown' || e.code === 'KeyW' || e.code === 'KeyZ';
}

document.addEventListener('keydown', (e) => {
  if (isAnyModalOpen()) return;
  if (isActionKey(e)) {
    e.preventDefault(); e.stopPropagation();
    if (!e.repeat) handleInputDown('SPACE');
    isHoldingSpace = true;
  }
}, { capture: true });

document.addEventListener('keyup', (e) => {
  if (isActionKey(e)) { e.preventDefault(); handleInputUp('SPACE'); }
}, { capture: true });

function getCurrentScore() {
  const stg = STAGES[stageIndex];
  const aliveBonus = (stg.isDuo && player.alive && player2.alive) ? 1.25 : 1.0;
  return Math.floor((distance + scoreBonus) * stg.mult * aliveBonus);
}

function getProgressPercent() {
  const stg = STAGES[stageIndex];
  if (!stg.goalDist) return null;
  return Math.min(100, Math.floor((distance / stg.goalDist) * 100));
}

function spawnParticles(x, y, color, count = 14) {
  for (let i = 0; i < count; i++) {
    particles.push({ x, y, vx: (Math.random() - 0.5) * 11, vy: (Math.random() - 0.5) * 11, life: 1.0, color, size: Math.random() * 6 + 3 });
  }
}

function startGame() {
  const stg = STAGES[stageIndex];
  totalRunsPlayed += 1;
  localStorage.setItem('cyber_dash_runs_v1', String(totalRunsPlayed));

  state = 'JEU';
  scoreBonus = distance = isNewRecord = spawnTimer = finishPortal = lastEarnedXP = turboTimer = magnetTimer = 0;
  speed = stg.baseSpeed;
  isHoldingMouse = isHoldingSpace = false;

  if (stg.isDuo) setSeedFromCode(activeDuoCode);
  else rngSeed = Math.floor(Math.random() * 999999) + 1;

  isFlying = (stg.flightMode === 'FULL');
  player.vy = 0; player.rotation = 0; player.grounded = !isFlying; player.alive = true; player.trail = [];
  player.y = isFlying ? ((CEIL_Y + FLOOR_Y) / 2 - player.size / 2) : (FLOOR_Y - player.size);
  player.hasShield = stg.isComp ? false : isVIP;

  player2.vy = 0; player2.rotation = 0; player2.grounded = !isFlying; player2.alive = stg.isDuo; player2.trail = [];
  player2.y = isFlying ? ((CEIL_Y + FLOOR_Y) / 2 + 12) : (FLOOR_Y - player2.size);

  if (stg.isComp && !stg.isDuo) {
    const picked = COMP_RIVALS[Math.floor(Math.random() * COMP_RIVALS.length)];
    rival.active = rival.alive = true;
    rival.name = picked.name; rival.skill = picked.skill; rival.score = 0; rival.y = FLOOR_Y - rival.size;
  } else {
    rival.active = rival.alive = false;
  }

  nextPortalDist = stg.goalDist ? Math.floor(stg.goalDist * 0.4) : 340;
  obstacles = modePortals = turboPads = crystals = shields = magnets = particles = [];

  if (isFlying) {
    const gapH = 190;
    const topH = 95;
    obstacles.push(
      { type: 'PILLAR', x: canvas.width - 140, y: CEIL_Y, w: 48, h: topH },
      { type: 'PILLAR', x: canvas.width - 140, y: CEIL_Y + topH + gapH, w: 48, h: FLOOR_Y - (CEIL_Y + topH + gapH) }
    );
    modeBannerText = '🚀 MODE SHIP — MAINTIENS POUR MONTER, RELÂCHE POUR DESCENDRE';
    modeBannerTimer = 150;
  } else {
    obstacles.push(
      { type: 'SPIKE', x: canvas.width - 130, y: FLOOR_Y - 46, w: 42, h: 46 }
    );
    modeBannerText = '📐 MODE GEOMETRY DASH — SAUTE AU-DESSUS DES PICS & BLOCS !';
    modeBannerTimer = 140;
  }

  playTone(300, 700, 0.18, 'triangle', 0.15);
}

function spawnWave() {
  const stg = STAGES[stageIndex];
  if (stg.goalDist && distance >= stg.goalDist - 45) return;
  if (modePortals.some(p => p.x > canvas.width - 140)) return;
  const startX = canvas.width + 50;

  if (isFlying) {
    if (nextRand() < 0.68) {
      const gapH = Math.max(162, 212 - stageIndex * 4);
      const minTopH = 40;
      const maxTopH = Math.max(minTopH + 20, (FLOOR_Y - CEIL_Y) - gapH - 40);
      const topH = Math.floor(nextRand() * (maxTopH - minTopH)) + minTopH;
      const botY = CEIL_Y + topH + gapH;
      obstacles.push({ type: 'PILLAR', x: startX, y: CEIL_Y, w: 48, h: topH });
      obstacles.push({ type: 'PILLAR', x: startX, y: botY, w: 48, h: Math.max(20, FLOOR_Y - botY) });
      const midY = CEIL_Y + topH + gapH / 2;
      if (!player.hasShield && nextRand() < stg.shieldRate) shields.push({ x: startX + 24, y: midY, r: 15 });
      else if (stg.magnetRate > 0 && magnetTimer <= 0 && nextRand() < stg.magnetRate) magnets.push({ x: startX + 24, y: midY, r: 15 });
      else crystals.push({ x: startX + 24, y: midY, r: 12 });
    } else {
      const y1 = CEIL_Y + 65 + nextRand() * 90;
      const y2 = FLOOR_Y - 65 - nextRand() * 90;
      obstacles.push({ type: 'MINE', x: startX, y: y1, w: 44, h: 44 });
      if (stageIndex >= 5) obstacles.push({ type: 'MINE', x: startX + 130, y: y2, w: 44, h: 44 });
      crystals.push({ x: startX + 22, y: (y1 + y2) / 2, r: 12 });
    }
    return;
  }

  // Mode Geometry Dash au sol : pics simples/doubles/triples, blocs (solides sur le dessus), pads turbo
  const spikeW = 42, spikeH = 46, roll = nextRand();
  let totalWidth = spikeW;

  if (roll < 0.62) {
    const count = Math.floor(nextRand() * stg.maxSpikes) + 1;
    for (let i = 0; i < count; i++) {
      obstacles.push({ type: 'SPIKE', x: startX + i * spikeW, y: FLOOR_Y - spikeH, w: spikeW, h: spikeH });
    }
    totalWidth = count * spikeW;
  } else {
    // Bloc / plateforme Geometry Dash : atterrissable par le haut, mortel si heurté de face
    const blockH = 46;
    const blockW = 54;
    obstacles.push({ type: 'BLOCK', x: startX, y: FLOOR_Y - blockH, w: blockW, h: blockH });
    if (nextRand() < 0.45) {
      obstacles.push({ type: 'SPIKE', x: startX + blockW + 46, y: FLOOR_Y - spikeH, w: spikeW, h: spikeH });
      totalWidth = blockW + 46 + spikeW;
    } else {
      totalWidth = blockW;
    }
  }

  const itemX = startX + Math.min(totalWidth, 90) / 2;
  const itemY = FLOOR_Y - 105;

  if (stg.turboRate > 0 && nextRand() < stg.turboRate) {
    turboPads.push({ x: startX + totalWidth + 36, y: FLOOR_Y - 14, w: 60, h: 14, used: false });
  } else if (!player.hasShield && nextRand() < stg.shieldRate) {
    shields.push({ x: itemX, y: itemY, r: 15 });
  } else if (stg.magnetRate > 0 && magnetTimer <= 0 && nextRand() < stg.magnetRate) {
    magnets.push({ x: itemX, y: itemY, r: 15 });
  } else if (nextRand() < 0.85) {
    crystals.push({ x: itemX, y: itemY, r: 12 });
  }
}

function rectsCollide(ax, ay, aw, ah, bx, by, bw, bh) { return ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by; }

function hitSpike(px, py, pw, ph, obs) {
  return rectsCollide(
    px + 5, py + 5, pw - 10, ph - 8,
    obs.x + obs.w * 0.24, obs.y + obs.h * 0.24,
    obs.w * 0.52, obs.h * 0.76
  );
}

function stepEntityPhysics(ent, holdActive, prevY) {
  if (!ent.alive) return;
  if (isFlying) {
    ent.vy += holdActive ? -0.66 : 0.56;
    ent.vy = Math.max(-7.8, Math.min(7.8, ent.vy));
    ent.y = Math.max(CEIL_Y, Math.min(FLOOR_Y - ent.size, ent.y + ent.vy));
    ent.rotation = ent.vy * 0.055;
  } else {
    if (holdActive && ent.grounded) {
      ent.vy = JUMP_VELOCITY;
      ent.grounded = false;
    }
    ent.vy = Math.min(MAX_FALL_SPEED, ent.vy + GRAVITY);
    ent.y += ent.vy;

    if (!ent.grounded) {
      ent.rotation += 0.14;
    } else {
      ent.rotation = Math.round(ent.rotation / (Math.PI / 2)) * (Math.PI / 2);
    }

    if (ent.y >= FLOOR_Y - ent.size) {
      ent.y = FLOOR_Y - ent.size;
      ent.vy = 0;
      ent.grounded = true;
      ent.rotation = Math.round(ent.rotation / (Math.PI / 2)) * (Math.PI / 2);
    } else if (ent.y < CEIL_Y) {
      ent.y = CEIL_Y;
      ent.vy = 0;
    }
  }
}

function resolveBlockLanding(ent, obs, prevY) {
  const prevBottom = prevY + ent.size;
  const currBottom = ent.y + ent.size;
  const overlapX = (ent.x + ent.size - 5 > obs.x) && (ent.x + 5 < obs.x + obs.w);
  // Atterrissage propre par le dessus du bloc (style Geometry Dash)
  if (overlapX && ent.vy >= 0 && prevBottom <= obs.y + 12 && currBottom >= obs.y) {
    ent.y = obs.y - ent.size;
    ent.vy = 0;
    ent.grounded = true;
    ent.rotation = Math.round(ent.rotation / (Math.PI / 2)) * (Math.PI / 2);
    return 'LANDED';
  }
  // Collision frontale ou latérale avec le bloc
  if (rectsCollide(ent.x + 4, ent.y + 4, ent.size - 8, ent.size - 8, obs.x + 2, obs.y + 4, obs.w - 4, obs.h - 4)) {
    return 'CRASH';
  }
  return 'NONE';
}

function saveRecordIfBest(finalScore) {
  const stg = STAGES[stageIndex];
  if (finalScore > (records[stg.id] || 0)) { records[stg.id] = finalScore; localStorage.setItem('cyber_dash_10stages_rec', JSON.stringify(records)); isNewRecord = true; }
  if (stg.isDuo && finalScore > bestDuoScore) { bestDuoScore = finalScore; localStorage.setItem('cyber_dash_duo_best_v1', bestDuoScore); }
  else if (stg.isComp && !stg.isDuo && finalScore > bestCompScore) { bestCompScore = finalScore; localStorage.setItem('cyber_dash_comp_best_v1', bestCompScore); }
}

function triggerGameOver(finalScore) {
  const stg = STAGES[stageIndex];
  state = 'GAMEOVER'; shakeTime = 16;
  playTone(220, 55, 0.45, 'sawtooth', 0.22);
  saveRecordIfBest(finalScore);
  let podiumBonusXP = 0;
  if (stg.isComp) {
    const refBest = stg.isDuo ? Math.max(finalScore, bestDuoScore) : Math.max(finalScore, bestCompScore);
    lastCompRank = getPlayerCompPosition(refBest);
    if (lastCompRank === 1) podiumBonusXP = 500;
    else if (lastCompRank === 2) podiumBonusXP = 300;
    else if (lastCompRank === 3) podiumBonusXP = 150;
  }
  lastEarnedXP = addXP(Math.max(25, Math.floor(finalScore * 0.75)) + podiumBonusXP);
}

function triggerVictory(finalScore) {
  const stg = STAGES[stageIndex];
  state = 'VICTORY'; scoreBonus += 350;
  const finalTotal = getCurrentScore();
  completedLevels[stg.id] = true; localStorage.setItem('cyber_dash_10stages_win', JSON.stringify(completedLevels));
  updateDiffButtonUI(); saveRecordIfBest(finalTotal); playVictoryFanfare();
  lastEarnedXP = addXP(Math.floor(finalTotal * 1.25) + 250 + stageIndex * 90);
}

function update() {
  const nowMs = performance.now();
  const newThemeIdx = Math.floor(nowMs / 30000) % THEMES.length;
  secondsToNextColor = 30 - Math.floor((nowMs % 30000) / 1000);
  if (newThemeIdx !== currentThemeIndex) {
    currentThemeIndex = newThemeIdx; colorFlashAlpha = 0.42;
    const t = THEMES[currentThemeIndex];
    gameWrapper.style.borderColor = t.neon; gameWrapper.style.boxShadow = `0 0 28px ${t.neon}80`;
    playTone(440, 660, 0.14, 'sine', 0.08);
  }
  if (colorFlashAlpha > 0) colorFlashAlpha = Math.max(0, colorFlashAlpha - 0.018);

  const stg = STAGES[stageIndex];
  const activeSpeed = (state === 'JEU') ? (turboTimer > 0 ? speed * 1.25 : speed) : 2.5;
  gridX = (gridX - activeSpeed) % 60;
  globalAngle += 0.09;
  if (shakeTime > 0) shakeTime--;
  if (unlockBannerTimer > 0) unlockBannerTimer--;
  if (modeBannerTimer > 0) modeBannerTimer--;
  if (turboTimer > 0) turboTimer--;
  if (magnetTimer > 0) magnetTimer--;

  for (let i = particles.length - 1; i >= 0; i--) {
    particles[i].x += particles[i].vx; particles[i].y += particles[i].vy; particles[i].life -= 0.03;
    if (particles[i].life <= 0) particles.splice(i, 1);
  }

  if (state !== 'JEU') return;
  speed += stg.accel; distance += activeSpeed * 0.05;
  const totalScore = getCurrentScore();

  if (stg.goalDist && !finishPortal && distance >= stg.goalDist - 35) finishPortal = { x: canvas.width + 60, w: 64 };
  if (finishPortal) { finishPortal.x -= activeSpeed; if (player.x + player.size >= finishPortal.x + 15) { triggerVictory(totalScore); return; } }

  if (stg.flightMode === 'MIXED' && distance >= nextPortalDist && (!stg.goalDist || distance < stg.goalDist - 95)) {
    modePortals.push({ x: canvas.width + 60, w: 54, targetFlying: !isFlying, passed: false });
    nextPortalDist += stg.goalDist ? Math.floor(stg.goalDist * 0.42) : 340;
  }

  for (let i = modePortals.length - 1; i >= 0; i--) {
    const mp = modePortals[i]; mp.x -= activeSpeed;
    if (!mp.passed && player.x + player.size >= mp.x + 12) {
      mp.passed = true; isFlying = mp.targetFlying;
      player.vy = player2.vy = 0; player.rotation = player2.rotation = 0; obstacles = [];
      if (!isFlying) {
        player.y = FLOOR_Y - player.size; player.grounded = true;
        player2.y = FLOOR_Y - player2.size; player2.grounded = true;
      } else {
        player.grounded = player2.grounded = false;
      }
      modeBannerText = isFlying ? '🚀 PORTAIL SHIP ! MAINTIENS POUR VOLER' : '📐 RETOUR CUBES — SAUTE PAR-DESSUS LES PICS !';
      modeBannerTimer = 145;
      playTone(isFlying ? 320 : 680, isFlying ? 880 : 340, 0.25, 'triangle', 0.2);
    }
    if (mp.x + mp.w < 0) modePortals.splice(i, 1);
  }

  if (rival.active && rival.alive) {
    rival.score = Math.floor((distance + scoreBonus * 0.85) * stg.mult * (0.92 + rival.skill * 0.15));
    const aheadObs = obstacles.find(o => o.x > rival.x - 10 && o.x < rival.x + 150);
    if (aheadObs) rival.y += ((FLOOR_Y - rival.size - 56) - rival.y) * 0.25;
    else rival.y += ((FLOOR_Y - rival.size) - rival.y) * 0.22;
    if (rival.score > rival.skill * 4600 && Math.random() < 0.015) rival.alive = false;
  }

  const prevY1 = player.y;
  const prevY2 = player2.y;
  const p1Hold = stg.isDuo ? isHoldingMouse : (isHoldingMouse || isHoldingSpace);
  stepEntityPhysics(player, p1Hold, prevY1);
  if (stg.isDuo) stepEntityPhysics(player2, isHoldingSpace, prevY2);

  if (!isFlying && player.alive) {
    // Si le joueur était posé sur un bloc qui vient de passer sous ses pieds, il redevient aérien
    const stillOnBlock = obstacles.some(o => o.type === 'BLOCK' && (player.x + player.size - 5 > o.x) && (player.x + 5 < o.x + o.w) && Math.abs((player.y + player.size) - o.y) <= 3);
    if (player.y < FLOOR_Y - player.size && !stillOnBlock) {
      player.grounded = false;
    }
  }

  if (player.alive) {
    player.trail.push({ x: player.x, y: player.y });
    if (player.trail.length > 9) player.trail.shift();
    player.trail.forEach(t => t.x -= activeSpeed * 0.8);
  }
  if (stg.isDuo && player2.alive) {
    player2.trail.push({ x: player2.x, y: player2.y });
    if (player2.trail.length > 9) player2.trail.shift();
    player2.trail.forEach(t => t.x -= activeSpeed * 0.8);
  }

  spawnTimer += activeSpeed;
  if (spawnTimer > stg.spawnGap) { spawnWave(); spawnTimer = 0; }

  for (let i = turboPads.length - 1; i >= 0; i--) {
    const pad = turboPads[i]; pad.x -= activeSpeed;
    if (!pad.used && player.alive && rectsCollide(player.x, player.y, player.size, player.size, pad.x, pad.y - 8, pad.w, pad.h + 14)) {
      pad.used = true;
      if (!isFlying) {
        player.vy = JUMP_VELOCITY * 1.25;
        player.grounded = false;
      }
      turboTimer = 85;
      scoreBonus += 50;
      playTone(420, 1150, 0.22, 'sawtooth', 0.16);
    }
    if (pad.x + pad.w < 0) turboPads.splice(i, 1);
  }

  for (let i = obstacles.length - 1; i >= 0; i--) {
    const obs = obstacles[i]; obs.x -= activeSpeed;

    if (obs.type === 'BLOCK' && !isFlying && player.alive) {
      const res = resolveBlockLanding(player, obs, prevY1);
      if (res === 'CRASH') {
        if (player.hasShield || turboTimer > 0) { if (turboTimer <= 0) player.hasShield = false; obstacles.splice(i, 1); continue; }
        player.alive = false; spawnParticles(player.x + 20, player.y + 20, '#ff2666', 35);
        if (!stg.isDuo || !player2.alive) { triggerGameOver(totalScore); break; }
      }
    } else if (player.alive) {
      const hit = (obs.type === 'SPIKE')
        ? hitSpike(player.x, player.y, player.size, player.size, obs)
        : rectsCollide(player.x + 5, player.y + 5, player.size - 10, player.size - 10, obs.x + 4, obs.y + 4, obs.w - 8, obs.h - 8);
      if (hit) {
        if (player.hasShield || turboTimer > 0) { if (turboTimer <= 0) player.hasShield = false; obstacles.splice(i, 1); continue; }
        player.alive = false; spawnParticles(player.x + 20, player.y + 20, '#ff2666', 35);
        if (!stg.isDuo || !player2.alive) { triggerGameOver(totalScore); break; }
      }
    }

    if (stg.isDuo && player2.alive) {
      const hit2 = (obs.type === 'SPIKE')
        ? hitSpike(player2.x, player2.y, player2.size, player2.size, obs)
        : rectsCollide(player2.x + 4, player2.y + 4, player2.size - 8, player2.size - 8, obs.x + 3, obs.y + 3, obs.w - 6, obs.h - 6);
      if (hit2) {
        if (turboTimer > 0) { obstacles.splice(i, 1); continue; }
        player2.alive = false; spawnParticles(player2.x + 19, player2.y + 19, '#00ff88', 35);
        if (!player.alive) { triggerGameOver(totalScore); break; }
      }
    }

    if (obs.x + obs.w < 0) obstacles.splice(i, 1);
  }

  for (let i = crystals.length - 1; i >= 0; i--) {
    const c = crystals[i]; c.x -= activeSpeed;
    if (magnetTimer > 0 && player.alive && c.x < player.x + 340) { c.x += ((player.x + 20) - c.x) * 0.16; c.y += ((player.y + 20) - c.y) * 0.16; }
    if (player.alive && rectsCollide(player.x, player.y, player.size, player.size, c.x - c.r, c.y - c.r, c.r * 2, c.r * 2)) {
      scoreBonus += 25; playTone(650, 1200, 0.12, 'sine', 0.14); crystals.splice(i, 1);
    } else if (c.x + c.r < 0) crystals.splice(i, 1);
  }

  for (let i = shields.length - 1; i >= 0; i--) {
    const s = shields[i]; s.x -= activeSpeed;
    if (player.alive && rectsCollide(player.x, player.y, player.size, player.size, s.x - s.r, s.y - s.r, s.r * 2, s.r * 2)) {
      player.hasShield = true; playTone(400, 950, 0.22, 'triangle', 0.16); shields.splice(i, 1);
    } else if (s.x + s.r < 0) shields.splice(i, 1);
  }

  for (let i = magnets.length - 1; i >= 0; i--) {
    const m = magnets[i]; m.x -= activeSpeed;
    if (player.alive && rectsCollide(player.x, player.y, player.size, player.size, m.x - m.r, m.y - m.r, m.r * 2, m.r * 2)) {
      magnetTimer = 360; playTone(500, 1100, 0.22, 'sine', 0.16); magnets.splice(i, 1);
    } else if (m.x + m.r < 0) magnets.splice(i, 1);
  }
}

function drawStyledSkin(skin, x, y, size, rot = 0, isLockedPreview = false) {
  const cx = x + size / 2, cy = y + size / 2, r = size / 2;
  ctx.save(); ctx.translate(cx, cy);
  if (isLockedPreview) ctx.globalAlpha = 0.45;
  if (!isLockedPreview) ctx.rotate(rot);
  ctx.shadowBlur = 14; ctx.shadowColor = (turboTimer > 0 && state === 'JEU') ? '#ff9900' : skin.color;

  if (isFlying && !isLockedPreview) {
    ctx.fillStyle = '#ff44cc'; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2;
    ctx.beginPath(); ctx.moveTo(-r * 1.15, r * 0.25); ctx.lineTo(r * 1.25, r * 0.45); ctx.lineTo(r * 0.65, r * 0.95); ctx.lineTo(-r * 0.95, r * 0.95); ctx.closePath(); ctx.fill(); ctx.stroke();
  }

  const drawSize = isFlying && !isLockedPreview ? size * 0.76 : size, dr = drawSize / 2;
  if (isFlying && !isLockedPreview) ctx.translate(0, -r * 0.15);

  ctx.fillStyle = skin.color; ctx.strokeStyle = skin.accent; ctx.lineWidth = 2.2;
  if (skin.id === 'ORBE_PLASMA' || skin.id === 'TROU_NOIR') {
    ctx.beginPath(); ctx.arc(0, 0, dr * 0.85, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
  } else if (skin.id === 'FLECHE_SUP' || skin.id === 'ZEUS_FOUDRE') {
    ctx.beginPath(); ctx.moveTo(dr * 1.05, 0); ctx.lineTo(-dr * 0.9, -dr * 0.85); ctx.lineTo(-dr * 0.45, 0); ctx.lineTo(-dr * 0.9, dr * 0.85); ctx.closePath(); ctx.fill(); ctx.stroke();
  } else if (skin.id === 'CRISTAL_PRISM' || skin.id === 'EMPEREUR_VIP') {
    ctx.beginPath(); ctx.moveTo(0, -dr * 1.05); ctx.lineTo(dr * 0.85, 0); ctx.lineTo(0, dr * 1.05); ctx.lineTo(-dr * 0.85, 0); ctx.closePath(); ctx.fill(); ctx.stroke();
  } else {
    ctx.fillRect(-dr, -dr, drawSize, drawSize); ctx.strokeRect(-dr, -dr, drawSize, drawSize);
    ctx.shadowBlur = 0; ctx.fillStyle = '#0d071f';
    ctx.fillRect(-dr * 0.55, -dr * 0.45, dr * 0.35, dr * 0.35);
    ctx.fillRect(dr * 0.2, -dr * 0.45, dr * 0.35, dr * 0.35);
  }
  ctx.restore();
}

function draw() {
  const stg = STAGES[stageIndex], theme = THEMES[currentThemeIndex], previewSkin = SKINS[skinIndex], activeSkin = getActiveSkin();
  ctx.save();
  if (shakeTime > 0) ctx.translate((Math.random() - 0.5) * 12, (Math.random() - 0.5) * 12);

  ctx.fillStyle = theme.bg; ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.strokeStyle = theme.grid; ctx.lineWidth = 1;
  for (let gx = gridX; gx < canvas.width; gx += 60) { ctx.beginPath(); ctx.moveTo(gx, CEIL_Y); ctx.lineTo(gx, FLOOR_Y); ctx.stroke(); }

  if (colorFlashAlpha > 0) { ctx.fillStyle = theme.neon; ctx.globalAlpha = colorFlashAlpha; ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y); ctx.globalAlpha = 1.0; }

  ctx.fillStyle = theme.wall; ctx.fillRect(0, 0, canvas.width, CEIL_Y); ctx.fillRect(0, FLOOR_Y, canvas.width, WALL_H);
  ctx.strokeStyle = isFlying && state === 'JEU' ? '#ff44cc' : theme.neon; ctx.lineWidth = 3;
  ctx.beginPath(); ctx.moveTo(0, CEIL_Y); ctx.lineTo(canvas.width, CEIL_Y); ctx.moveTo(0, FLOOR_Y); ctx.lineTo(canvas.width, FLOOR_Y); ctx.stroke();

  modePortals.forEach(mp => {
    ctx.save();
    ctx.strokeStyle = mp.targetFlying ? '#ff44cc' : '#00f2ff'; ctx.lineWidth = 3.5;
    ctx.strokeRect(mp.x + 10, CEIL_Y + 6, mp.w - 20, FLOOR_Y - CEIL_Y - 12);
    ctx.restore();
  });

  if (finishPortal) {
    ctx.save(); ctx.fillStyle = 'rgba(0, 255, 136, 0.55)'; ctx.fillRect(finishPortal.x, CEIL_Y, finishPortal.w, FLOOR_Y - CEIL_Y); ctx.restore();
  }

  turboPads.forEach(pad => { ctx.fillStyle = pad.used ? '#554422' : '#ff9900'; ctx.fillRect(pad.x, pad.y, pad.w, pad.h); });

  if (state === 'JEU' || state === 'VICTORY') {
    if (rival.active && rival.alive) {
      ctx.save(); ctx.globalAlpha = 0.65; ctx.strokeStyle = '#ff44cc'; ctx.fillStyle = 'rgba(255, 68, 204, 0.28)'; ctx.lineWidth = 2;
      ctx.fillRect(rival.x, rival.y, rival.size, rival.size); ctx.strokeRect(rival.x, rival.y, rival.size, rival.size);
      ctx.font = 'bold 11px Arial'; ctx.fillStyle = '#ff44cc'; ctx.textAlign = 'center'; ctx.fillText(`⚔️ ${rival.name}`, rival.x + 19, rival.y - 6); ctx.restore();
    }
    if (player.alive) {
      player.trail.forEach((t, idx) => { ctx.fillStyle = activeSkin.trail; ctx.globalAlpha = (idx / player.trail.length) * 0.35; ctx.beginPath(); ctx.arc(t.x + 20, t.y + 20, 15, 0, Math.PI * 2); ctx.fill(); });
      ctx.globalAlpha = 1.0;
      drawStyledSkin(activeSkin, player.x, player.y, player.size, player.rotation, false);
      if (stg.isDuo) { ctx.font = 'bold 11px Arial'; ctx.fillStyle = '#00f2ff'; ctx.textAlign = 'center'; ctx.fillText(playerPseudo, player.x + 20, player.y - 6); }
      if (player.hasShield || turboTimer > 0) { ctx.strokeStyle = turboTimer > 0 ? '#ff9900' : '#00f2ff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(player.x + 20, player.y + 20, 30, 0, Math.PI * 2); ctx.stroke(); }
    }
    if (stg.isDuo && player2.alive) {
      ctx.save(); ctx.translate(player2.x + player2.size / 2, player2.y + player2.size / 2); ctx.rotate(player2.rotation);
      ctx.fillStyle = '#00ff88'; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2;
      ctx.fillRect(-player2.size / 2, -player2.size / 2, player2.size, player2.size); ctx.strokeRect(-player2.size / 2, -player2.size / 2, player2.size, player2.size);
      ctx.restore();
      ctx.font = 'bold 11px Arial'; ctx.fillStyle = '#00ff88'; ctx.textAlign = 'center'; ctx.fillText(friendPseudo, player2.x + 19, player2.y - 6);
    }
  }

  obstacles.forEach(obs => {
    const x = Number(obs.x) || 0;
    const w = Number(obs.w) || 42;
    const y = Number(obs.y) || (FLOOR_Y - 46);
    const h = Number(obs.h) || 46;
    if (y < CEIL_Y - 2) return;

    if (obs.type === 'SPIKE') {
      const cx = x + w / 2, topY = y, baseY = y + h;
      if (!Number.isFinite(x) || !Number.isFinite(baseY) || !Number.isFinite(topY)) return;
      const grad = ctx.createLinearGradient(x, baseY, x, topY);
      grad.addColorStop(0, '#14051a'); grad.addColorStop(0.65, '#8a0e37'); grad.addColorStop(1, '#ff2666');
      ctx.fillStyle = grad; ctx.strokeStyle = '#ffffff'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(cx, topY); ctx.lineTo(x + w, baseY); ctx.lineTo(x, baseY); ctx.closePath(); ctx.fill(); ctx.stroke();
    } else if (obs.type === 'PILLAR') {
      ctx.fillStyle = '#1b0a33'; ctx.strokeStyle = '#ff44cc'; ctx.lineWidth = 2.5; ctx.fillRect(x, y, w, h); ctx.strokeRect(x, y, w, h);
    } else if (obs.type === 'MINE') {
      ctx.fillStyle = '#ff2666'; ctx.beginPath(); ctx.arc(x + w / 2, y + h / 2, Math.min(w, h) * 0.42, 0, Math.PI * 2); ctx.fill();
    } else {
      // Bloc plateforme Geometry Dash
      ctx.fillStyle = '#1b0e36'; ctx.strokeStyle = '#00f2ff'; ctx.lineWidth = 2.5;
      ctx.fillRect(x, y, w, h); ctx.strokeRect(x, y, w, h);
      ctx.strokeStyle = 'rgba(0, 242, 255, 0.35)'; ctx.lineWidth = 1.5;
      ctx.strokeRect(x + 6, y + 6, w - 12, h - 12);
    }
  });

  crystals.forEach(c => { ctx.fillStyle = '#ffd900'; ctx.beginPath(); ctx.arc(c.x, c.y, c.r, 0, Math.PI * 2); ctx.fill(); });
  shields.forEach(s => { ctx.strokeStyle = '#00f2ff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.stroke(); });
  magnets.forEach(m => { ctx.fillStyle = '#b366ff'; ctx.fillRect(m.x - 12, m.y - 12, 24, 24); });

  particles.forEach(p => { ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = p.color; ctx.fillRect(p.x, p.y, p.size, p.size); });
  ctx.globalAlpha = 1.0;

  if (modeBannerTimer > 0 && state === 'JEU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.88)'; ctx.strokeStyle = isFlying ? '#ff44cc' : theme.neon; ctx.lineWidth = 2;
    ctx.fillRect(canvas.width / 2 - 280, CEIL_Y + 12, 560, 36); ctx.strokeRect(canvas.width / 2 - 280, CEIL_Y + 12, 560, 36);
    ctx.textAlign = 'center'; ctx.font = 'bold 14.5px Arial'; ctx.fillStyle = isFlying ? '#ff44cc' : theme.neon;
    ctx.fillText(modeBannerText, canvas.width / 2, CEIL_Y + 35);
  }

  ctx.textAlign = 'left'; ctx.font = 'bold 16px Arial'; ctx.fillStyle = '#ffffff';
  ctx.fillText(`SCORE : ${getCurrentScore()}`, 14, 38);
  ctx.fillStyle = '#ffd900'; ctx.font = 'bold 12.5px Arial';
  ctx.fillText(isVIP ? `👑 VIP ×2` : `⚡ ${totalXP} XP`, 135, 38);
  ctx.fillStyle = '#00ff88';
  ctx.fillText(`👥 ${totalRunsPlayed}p • ~${getEstimatedOnlinePlayers()}`, 215, 38);
  ctx.fillStyle = theme.neon;
  ctx.fillText(`🎨 ${secondsToNextColor}s`, 325, 38);

  const pct = getProgressPercent();
  if (state === 'JEU' && pct !== null) {
    const barX = 380, barY = 27, barW = 90, barH = 12;
    ctx.fillStyle = 'rgba(0,0,0,0.55)'; ctx.fillRect(barX, barY, barW, barH);
    ctx.strokeStyle = stg.color; ctx.lineWidth = 1.5; ctx.strokeRect(barX, barY, barW, barH);
    ctx.fillStyle = stg.color; ctx.fillRect(barX + 2, barY + 2, (barW - 4) * (pct / 100), barH - 4);
    ctx.textAlign = 'left'; ctx.font = 'bold 12.5px Arial'; ctx.fillStyle = '#ffffff';
    ctx.fillText(`${pct}%`, barX + barW + 12, 37);
  }

  if (state !== 'JEU') {
    ctx.fillStyle = 'rgba(13, 7, 31, 0.78)'; ctx.fillRect(0, CEIL_Y, canvas.width, FLOOR_Y - CEIL_Y);
    if (state === 'MENU') {
      drawStyledSkin(previewSkin, canvas.width / 2 - 28, 84, 56, 0, !isSkinUnlocked(previewSkin));
      ctx.textAlign = 'center'; ctx.font = 'bold 44px Arial'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('CYBER DASH', canvas.width / 2, 208);
      ctx.font = 'bold 18px Arial'; ctx.fillStyle = stg.color;
      ctx.fillText(`${stg.icon} ${stg.label}`, canvas.width / 2, 242);
      ctx.font = '15px Arial'; ctx.fillStyle = '#ffffff';
      ctx.fillText(stg.desc, canvas.width / 2, 274);
      ctx.font = 'bold 16px Arial'; ctx.fillStyle = '#ffd900';
      ctx.fillText(`RECORD : ${records[stg.id] || 0}  •  PARTIES : ${totalRunsPlayed}  •  ~${getEstimatedOnlinePlayers()} EN LIGNE (ESTIM.)`, canvas.width / 2, 325);
      ctx.font = 'bold 21px Arial'; ctx.fillStyle = '#00ff88';
      ctx.fillText('▶ TOUCHE L’ÉCRAN / ESPACE POUR SAUTER', canvas.width / 2, 385);
    } else if (state === 'GAMEOVER') {
      ctx.textAlign = 'center'; ctx.font = 'bold 42px Arial'; ctx.fillStyle = '#ff2666';
      ctx.fillText('CRASH !', canvas.width / 2, 185);
      ctx.font = 'bold 22px Arial'; ctx.fillStyle = '#ffffff';
      ctx.fillText(`Score : ${getCurrentScore()}  •  +${lastEarnedXP} XP`, canvas.width / 2, 240);
      ctx.font = 'bold 20px Arial'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('↻ TOUCHE / ESPACE POUR REJOUER', canvas.width / 2, 330);
    } else if (state === 'VICTORY') {
      ctx.textAlign = 'center'; ctx.font = 'bold 42px Arial'; ctx.fillStyle = '#00ff88';
      ctx.fillText('🏆 ÉTAPE TERMINÉE ! 100%', canvas.width / 2, 185);
      ctx.font = 'bold 22px Arial'; ctx.fillStyle = '#ffd900';
      ctx.fillText(`Score : ${getCurrentScore()}  •  +${lastEarnedXP} XP`, canvas.width / 2, 240);
      ctx.font = 'bold 20px Arial'; ctx.fillStyle = '#00f2ff';
      ctx.fillText('▶ TOUCHE POUR PASSER À LA SUITE', canvas.width / 2, 330);
    }
  }
  ctx.restore();
}

function loop() { update(); draw(); requestAnimationFrame(loop); }
loop();
</script>
</body>
</html>
"""

components.html(GAME_HTML, height=800, scrolling=False)
