import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = 'DejaVu Sans'
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="AI Demand Forecasting",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --bg: #05070f;
    --s1: #080d1a;
    --s2: #0d1425;
    --cyan: #00f5ff;
    --pink: #ff2d78;
    --purple: #8b2fff;
    --gold: #ffd700;
    --green: #00ff9d;
    --text: #e8f0ff;
    --muted: #5a6a8a;
    --border: #1a2540;
}

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [class*="css"], .main, .block-container {
    background: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Rajdhani', sans-serif !important;
}
#MainMenu, footer, header { visibility: hidden !important; }
[data-testid="stSidebar"] { display: none !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }

/* ── CURSOR ── */
#cur   { width:10px;height:10px;background:var(--cyan);border-radius:50%;position:fixed;pointer-events:none;z-index:99999;transform:translate(-50%,-50%);box-shadow:0 0 12px var(--cyan),0 0 24px rgba(0,245,255,0.4);transition:transform 0.08s; }
#cur-r { width:32px;height:32px;border:1.5px solid rgba(0,245,255,0.4);border-radius:50%;position:fixed;pointer-events:none;z-index:99998;transform:translate(-50%,-50%);transition:all 0.12s; }
#cur-t { width:5px;height:5px;background:var(--pink);border-radius:50%;position:fixed;pointer-events:none;z-index:99997;transform:translate(-50%,-50%);transition:all 0.25s;opacity:0.7; }

/* ── ANIMATED BG GRID ── */
.bg-grid {
    position:fixed;top:0;left:0;width:100vw;height:100vh;
    background-image:linear-gradient(rgba(0,245,255,0.025) 1px,transparent 1px),
                     linear-gradient(90deg,rgba(0,245,255,0.025) 1px,transparent 1px);
    background-size:50px 50px;pointer-events:none;z-index:0;
    animation:gridmove 20s linear infinite;
}
@keyframes gridmove { from{transform:translateY(0);}to{transform:translateY(50px);} }

/* ── NETFLIX-STYLE TITLE REVEAL ── */
.netflix-reveal {
    position:fixed;top:0;left:0;width:100vw;height:100vh;
    background:#000;z-index:99000;display:flex;align-items:center;justify-content:center;
    animation:netflixFade 3.2s ease forwards;
    pointer-events:none;
}
@keyframes netflixFade {
    0%   {opacity:1;}
    60%  {opacity:1;}
    85%  {opacity:0;}
    100% {opacity:0;visibility:hidden;}
}
.netflix-logo {
    font-family:'Orbitron',monospace;font-size:clamp(3rem,8vw,7rem);font-weight:900;
    letter-spacing:12px;text-transform:uppercase;
    background:linear-gradient(135deg,var(--cyan),var(--purple),var(--pink));
    -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;
    animation:logoReveal 2.5s cubic-bezier(0.16,1,0.3,1) forwards;
    opacity:0;transform:scale(0.5);
}
@keyframes logoReveal {
    0%  {opacity:0;transform:scale(0.3) rotateX(90deg);}
    40% {opacity:1;transform:scale(1.15) rotateX(0deg);}
    70% {transform:scale(0.95);}
    100%{opacity:1;transform:scale(1);}
}
.netflix-grid-lines {
    position:absolute;top:0;left:0;width:100%;height:100%;
    background-image:linear-gradient(rgba(0,245,255,0.08) 1px,transparent 1px),
                     linear-gradient(90deg,rgba(0,245,255,0.08) 1px,transparent 1px);
    background-size:60px 60px;
    animation:gridReveal 2s ease forwards;opacity:0;
}
@keyframes gridReveal {
    0%  {opacity:0;transform:scale(2);}
    50% {opacity:1;transform:scale(1);}
    100%{opacity:0;}
}

/* ── ORBS ── */
.orbs{position:fixed;top:0;left:0;width:100vw;height:100vh;pointer-events:none;z-index:0;overflow:hidden;}
.o1{position:absolute;width:500px;height:500px;background:radial-gradient(circle,rgba(139,47,255,0.12),transparent 70%);top:-150px;right:-100px;animation:float 10s ease-in-out infinite;}
.o2{position:absolute;width:400px;height:400px;background:radial-gradient(circle,rgba(0,245,255,0.07),transparent 70%);bottom:0;left:-80px;animation:float 12s ease-in-out infinite 4s;}
.o3{position:absolute;width:300px;height:300px;background:radial-gradient(circle,rgba(255,45,120,0.06),transparent 70%);top:40%;left:50%;animation:float 8s ease-in-out infinite 7s;}
@keyframes float{0%,100%{transform:translateY(0) scale(1);}50%{transform:translateY(-30px) scale(1.04);}}

/* ── NAV ── */
.nav-outer {
    position:sticky;top:0;z-index:1000;
    background:rgba(5,7,15,0.97);backdrop-filter:blur(24px);
    border-bottom:1px solid var(--border);
    padding:0;
}
.nav-inner {
    display:flex;align-items:center;justify-content:space-between;
    height:64px;padding:0 48px;
}
.nav-logo {
    font-family:'Orbitron',monospace;font-size:1.1rem;font-weight:900;
    letter-spacing:5px;text-decoration:none;
    white-space:nowrap;flex-shrink:0;
}
.nav-logo .c{color:var(--cyan);text-shadow:0 0 20px rgba(0,245,255,0.6);}
.nav-logo .w{color:var(--text);}

/* Nav pill buttons — uniform size */
.stButton>button {
    font-family:'Orbitron',monospace !important;
    font-size:0.65rem !important;
    font-weight:700 !important;
    letter-spacing:2px !important;
    text-transform:uppercase !important;
    background:transparent !important;
    color:var(--muted) !important;
    border:1px solid var(--border) !important;
    border-radius:8px !important;
    padding:10px 0 !important;
    width:100% !important;
    height:40px !important;
    white-space:nowrap !important;
    overflow:hidden !important;
    transition:all 0.3s cubic-bezier(0.34,1.56,0.64,1) !important;
    box-shadow:none !important;
}
.stButton>button:hover {
    color:var(--cyan) !important;
    border-color:rgba(0,245,255,0.5) !important;
    background:rgba(0,245,255,0.07) !important;
    transform:translateY(-4px) scale(1.06) !important;
    box-shadow:0 8px 24px rgba(0,245,255,0.2),0 0 0 1px rgba(0,245,255,0.15) !important;
}
.stButton>button:active {
    transform:translateY(-1px) scale(0.98) !important;
}

/* active nav override */
.nav-active .stButton>button {
    background:linear-gradient(135deg,var(--cyan),var(--purple)) !important;
    color:#05070f !important;
    border-color:transparent !important;
    box-shadow:0 0 20px rgba(0,245,255,0.4) !important;
}
.nav-active .stButton>button:hover {
    transform:translateY(-4px) scale(1.06) !important;
    box-shadow:0 12px 32px rgba(0,245,255,0.4) !important;
    color:#05070f !important;
}

/* BIG execute button override */
.exec-btn .stButton>button {
    background:linear-gradient(135deg,var(--cyan),var(--purple)) !important;
    color:var(--bg) !important;
    border:none !important;
    font-size:0.85rem !important;
    letter-spacing:4px !important;
    height:54px !important;
    border-radius:10px !important;
    box-shadow:0 0 30px rgba(0,245,255,0.2) !important;
}
.exec-btn .stButton>button:hover {
    transform:translateY(-4px) scale(1.02) !important;
    box-shadow:0 16px 40px rgba(0,245,255,0.35) !important;
    color:var(--bg) !important;
}

/* ── HERO ── */
.hero-wrap{padding:72px 64px 48px;position:relative;overflow:hidden;text-align:center;}
.hero-tag{font-family:'JetBrains Mono',monospace;font-size:0.7rem;letter-spacing:5px;color:var(--cyan);text-transform:uppercase;margin-bottom:20px;opacity:0;animation:slideup 0.6s ease forwards 3.4s;}
.hero-main{font-family:'Orbitron',monospace;font-size:clamp(2.2rem,4.5vw,4rem);font-weight:900;line-height:1.05;letter-spacing:3px;text-transform:uppercase;margin-bottom:14px;overflow:hidden;}
.hero-line1{display:block;color:var(--cyan);text-shadow:0 0 40px rgba(0,245,255,0.5);opacity:0;animation:reveal 0.8s cubic-bezier(0.16,1,0.3,1) forwards 3.6s;transform:translateY(100%);}
.hero-line2{display:block;color:var(--text);opacity:0;animation:reveal 0.8s cubic-bezier(0.16,1,0.3,1) forwards 3.85s;transform:translateY(100%);}
@keyframes reveal{to{opacity:1;transform:translateY(0);}}
.hero-sub{font-family:'Rajdhani',sans-serif;font-size:clamp(0.9rem,2vw,1.3rem);font-weight:500;letter-spacing:5px;text-transform:uppercase;color:var(--purple);margin-bottom:22px;opacity:0;animation:slideup 0.7s ease forwards 4.1s;}
.hero-accent{width:120px;height:2px;background:linear-gradient(90deg,transparent,var(--cyan),transparent);margin:0 auto 20px;opacity:0;animation:slideup 0.7s ease forwards 4.2s;}
.hero-desc{font-size:1rem;color:var(--muted);max-width:560px;line-height:1.8;opacity:0;animation:slideup 0.7s ease forwards 4.3s;margin:0 auto;}
@keyframes slideup{from{opacity:0;transform:translateY(20px);}to{opacity:1;transform:translateY(0);}}

/* Hero on inner pages — smaller, no delay */
.hero-sm{padding:40px 64px 32px;text-align:center;}
.hero-sm .hero-tag{animation:slideup 0.5s ease forwards 0.1s;}
.hero-sm .hero-line1{animation:reveal 0.6s cubic-bezier(0.16,1,0.3,1) forwards 0.2s;font-size:clamp(1.5rem,3vw,2.8rem);}
.hero-sm .hero-line2{animation:reveal 0.6s cubic-bezier(0.16,1,0.3,1) forwards 0.35s;font-size:clamp(1.5rem,3vw,2.8rem);}
.hero-sm .hero-sub{animation:slideup 0.5s ease forwards 0.5s;}
.hero-sm .hero-accent{animation:slideup 0.5s ease forwards 0.55s;}

/* ── DIVIDER ── */
.dv{height:1px;background:linear-gradient(90deg,transparent,var(--border),transparent);margin:32px 0;}

/* ── PAGE BODY ── */
.pb{padding:32px 64px;position:relative;z-index:1;}

/* ── SECTION LABELS ── */
.slbl{font-family:'JetBrains Mono',monospace;font-size:0.7rem;letter-spacing:5px;color:var(--cyan);text-transform:uppercase;margin-bottom:6px;opacity:0.85;text-align:center;}
.sttl{font-family:'Orbitron',monospace;font-size:1.4rem;font-weight:700;letter-spacing:2px;color:var(--text);margin-bottom:28px;text-transform:uppercase;text-align:center;}

/* ── STAT GRID — equal height cards ── */
.sg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:32px;}
.sc{
    background:var(--s1);border:1px solid var(--border);border-radius:14px;
    padding:28px 20px;text-align:center;
    min-height:160px;display:flex;flex-direction:column;align-items:center;justify-content:center;
    transition:all 0.4s cubic-bezier(0.34,1.56,0.64,1);
    opacity:0;animation:cardIn 0.5s ease forwards;cursor:default;
    position:relative;overflow:hidden;
}
.sc::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,var(--card-color,#00f5ff),transparent);opacity:0.6;}
.sc::after{content:'';position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,var(--card-glow,rgba(0,245,255,0.06)),transparent 70%);pointer-events:none;}
.sc:hover{transform:translateY(-10px) scale(1.04);}
.sc:nth-child(1){animation-delay:0.1s;border-top:2px solid var(--cyan);--card-color:#00f5ff;--card-glow:rgba(0,245,255,0.08);}
.sc:nth-child(1):hover{box-shadow:0 20px 50px rgba(0,245,255,0.2),0 0 0 1px rgba(0,245,255,0.1);}
.sc:nth-child(2){animation-delay:0.2s;border-top:2px solid var(--purple);--card-color:#8b2fff;--card-glow:rgba(139,47,255,0.08);}
.sc:nth-child(2):hover{box-shadow:0 20px 50px rgba(139,47,255,0.2);}
.sc:nth-child(3){animation-delay:0.3s;border-top:2px solid var(--pink);--card-color:#ff2d78;--card-glow:rgba(255,45,120,0.08);}
.sc:nth-child(3):hover{box-shadow:0 20px 50px rgba(255,45,120,0.2);}
.sc:nth-child(4){animation-delay:0.4s;border-top:2px solid var(--green);--card-color:#00ff9d;--card-glow:rgba(0,255,157,0.08);}
.sc:nth-child(4):hover{box-shadow:0 20px 50px rgba(0,255,157,0.2);}
@keyframes cardIn{from{opacity:0;transform:translateY(24px);}to{opacity:1;transform:translateY(0);}}
.sv{font-family:'Orbitron',monospace;font-size:2.1rem;font-weight:900;margin-bottom:8px;line-height:1;}
.sl{font-size:0.7rem;letter-spacing:2.5px;text-transform:uppercase;color:var(--muted);}
.si{font-size:2rem;margin-bottom:10px;line-height:1;filter:drop-shadow(0 0 8px currentColor);}

/* ── PIPELINE STATUS CARDS (M1/M2/M3 results) ── */
.status-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:16px 0 24px;}
.status-grid-4{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:16px 0 24px;}
.scard{
    border-radius:14px;padding:22px 18px;text-align:center;
    min-height:110px;display:flex;flex-direction:column;align-items:center;justify-content:center;
    position:relative;overflow:hidden;
    opacity:0;animation:cardIn 0.5s ease forwards;
    transition:all 0.35s cubic-bezier(0.34,1.56,0.64,1);
}
.scard:hover{transform:translateY(-6px) scale(1.03);}
.scard-cyan  {background:linear-gradient(135deg,rgba(0,245,255,0.12),rgba(0,245,255,0.04));border:1px solid rgba(0,245,255,0.3);box-shadow:0 4px 20px rgba(0,245,255,0.08);}
.scard-cyan:hover{box-shadow:0 16px 40px rgba(0,245,255,0.2);}
.scard-purple{background:linear-gradient(135deg,rgba(139,47,255,0.12),rgba(139,47,255,0.04));border:1px solid rgba(139,47,255,0.3);box-shadow:0 4px 20px rgba(139,47,255,0.08);}
.scard-purple:hover{box-shadow:0 16px 40px rgba(139,47,255,0.2);}
.scard-green {background:linear-gradient(135deg,rgba(0,255,157,0.12),rgba(0,255,157,0.04));border:1px solid rgba(0,255,157,0.3);box-shadow:0 4px 20px rgba(0,255,157,0.08);}
.scard-green:hover{box-shadow:0 16px 40px rgba(0,255,157,0.2);}
.scard-pink  {background:linear-gradient(135deg,rgba(255,45,120,0.12),rgba(255,45,120,0.04));border:1px solid rgba(255,45,120,0.3);box-shadow:0 4px 20px rgba(255,45,120,0.08);}
.scard-pink:hover{box-shadow:0 16px 40px rgba(255,45,120,0.2);}
.scard-gold  {background:linear-gradient(135deg,rgba(255,215,0,0.12),rgba(255,215,0,0.04));border:1px solid rgba(255,215,0,0.3);box-shadow:0 4px 20px rgba(255,215,0,0.08);}
.scard-gold:hover{box-shadow:0 16px 40px rgba(255,215,0,0.2);}
.scard-icon{font-size:1.8rem;margin-bottom:8px;line-height:1;}
.scard-val{font-family:'Orbitron',monospace;font-size:1.6rem;font-weight:900;margin-bottom:6px;line-height:1;}
.scard-lbl{font-size:0.65rem;letter-spacing:2px;text-transform:uppercase;color:var(--muted);}

/* ── ANIMATED PIPELINE STEP BANNER ── */
.pipe-step{
    display:flex;align-items:center;gap:16px;
    background:linear-gradient(135deg,rgba(8,13,26,0.9),rgba(13,20,37,0.9));
    border:1px solid var(--border);border-radius:14px;
    padding:20px 28px;margin:20px 0 16px;
    animation:stepSlide 0.5s cubic-bezier(0.34,1.56,0.64,1) forwards;
    opacity:0;
}
@keyframes stepSlide{from{opacity:0;transform:translateX(-30px);}to{opacity:1;transform:translateX(0);}}
.pipe-step-m1{border-left:4px solid var(--cyan);box-shadow:0 0 30px rgba(0,245,255,0.08),-4px 0 20px rgba(0,245,255,0.15);}
.pipe-step-m2{border-left:4px solid var(--purple);box-shadow:0 0 30px rgba(139,47,255,0.08),-4px 0 20px rgba(139,47,255,0.15);}
.pipe-step-m3{border-left:4px solid var(--pink);box-shadow:0 0 30px rgba(255,45,120,0.08),-4px 0 20px rgba(255,45,120,0.15);}
.pipe-step-icon{font-size:2.2rem;flex-shrink:0;}
.pipe-step-content{flex:1;}
.pipe-step-tag{font-family:'JetBrains Mono',monospace;font-size:0.62rem;letter-spacing:4px;text-transform:uppercase;margin-bottom:4px;opacity:0.8;}
.pipe-step-title{font-family:'Orbitron',monospace;font-size:1.2rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;}
.pipe-step-pulse{
    width:12px;height:12px;border-radius:50%;flex-shrink:0;
    animation:pulse 1.2s ease-in-out infinite;
}
@keyframes pulse{0%,100%{transform:scale(1);opacity:1;}50%{transform:scale(1.5);opacity:0.5;}}

/* ── PIPELINE CARDS ── */
.pipe-grid{display:grid;grid-template-columns:1fr 48px 1fr 48px 1fr;align-items:center;gap:0;margin:28px 0;}
.pc{
    background:var(--s1);border:1px solid var(--border);border-radius:16px;
    padding:40px 28px;text-align:center;
    min-height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;
    transition:all 0.4s cubic-bezier(0.34,1.56,0.64,1);
    opacity:0;animation:cardIn 0.5s ease forwards;cursor:default;
}
.pc:nth-child(1){animation-delay:0.1s;}
.pc:nth-child(1):hover{transform:translateY(-10px);border-color:var(--cyan);box-shadow:0 20px 50px rgba(0,245,255,0.15);}
.pc:nth-child(3){animation-delay:0.25s;}
.pc:nth-child(3):hover{transform:translateY(-10px);border-color:var(--purple);box-shadow:0 20px 50px rgba(139,47,255,0.15);}
.pc:nth-child(5){animation-delay:0.4s;}
.pc:nth-child(5):hover{transform:translateY(-10px);border-color:var(--pink);box-shadow:0 20px 50px rgba(255,45,120,0.15);}
.pc-icon{font-size:2.8rem;margin-bottom:16px;line-height:1;}
.pc-num{font-family:'JetBrains Mono',monospace;font-size:0.68rem;letter-spacing:4px;margin-bottom:8px;text-transform:uppercase;}
.pc-name{font-family:'Orbitron',monospace;font-size:1rem;font-weight:700;margin-bottom:12px;letter-spacing:1px;}
.pc-desc{font-size:0.85rem;color:var(--muted);line-height:1.7;text-align:center;}
.pipe-arr{font-size:1.8rem;color:var(--border);text-align:center;animation:arrowpulse 2.5s ease-in-out infinite;}
@keyframes arrowpulse{0%,100%{color:var(--border);}50%{color:var(--cyan);text-shadow:0 0 12px var(--cyan);}}

/* ── UPLOAD AREA ── */
.upload-area{background:var(--s1);border:2px dashed var(--border);border-radius:18px;padding:56px 40px;text-align:center;margin-bottom:28px;transition:all 0.4s ease;opacity:0;animation:cardIn 0.6s ease forwards 0.3s;}
.upload-area:hover{border-color:rgba(0,245,255,0.4);background:rgba(0,245,255,0.02);box-shadow:0 0 60px rgba(0,245,255,0.06);}

/* ── CHART SECTIONS — centered headings ── */
.chart-section{text-align:center;margin-bottom:8px;}
.chart-section .slbl{text-align:center;}
.chart-section .sttl{text-align:center;font-size:1.3rem;}

/* ── RESULT CARDS ── */
.rc{background:var(--s1);border:1px solid var(--border);border-radius:14px;padding:28px;margin-bottom:14px;transition:all 0.4s cubic-bezier(0.34,1.56,0.64,1);opacity:0;animation:cardIn 0.5s ease forwards;cursor:default;}
.rc:hover{transform:translateY(-5px);box-shadow:0 16px 40px rgba(0,0,0,0.4);}
.ms-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:18px;}
.ms{background:rgba(255,255,255,0.03);border-radius:10px;padding:16px 10px;text-align:center;min-height:80px;display:flex;flex-direction:column;align-items:center;justify-content:center;transition:all 0.35s ease;}
.ms:hover{background:rgba(255,255,255,0.06);transform:translateY(-2px);}
.mv{font-family:'Orbitron',monospace;font-size:1.2rem;font-weight:700;margin-bottom:6px;line-height:1;}
.ml{font-size:0.65rem;letter-spacing:1.5px;color:var(--muted);text-transform:uppercase;}

/* ── BADGES ── */
.badge{display:inline-block;padding:6px 16px;border-radius:20px;font-family:'JetBrains Mono',monospace;font-size:0.7rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;}
.b-reorder  {background:rgba(255,45,120,0.12);color:#ff2d78;border:1px solid rgba(255,45,120,0.35);}
.b-clearance{background:rgba(255,215,0,0.12);color:#ffd700;border:1px solid rgba(255,215,0,0.35);}
.b-ok       {background:rgba(0,255,157,0.12);color:#00ff9d;border:1px solid rgba(0,255,157,0.35);}

/* ── NOTIFICATION TOAST ── */
.toast-wrap{position:fixed;top:80px;right:24px;z-index:9000;display:flex;flex-direction:column;gap:10px;pointer-events:none;width:360px;}
.toast{
    background:rgba(6,9,20,0.98);backdrop-filter:blur(20px);
    border-radius:14px;padding:0;overflow:hidden;
    display:flex;flex-direction:column;
    animation:toastIn 0.6s cubic-bezier(0.34,1.56,0.64,1) forwards;
    pointer-events:auto;cursor:default;
    box-shadow:0 16px 48px rgba(0,0,0,0.5);
}
@keyframes toastIn{
    0%  {opacity:0;transform:translateX(80px) scale(0.85);}
    60% {transform:translateX(-6px) scale(1.02);}
    100%{opacity:1;transform:translateX(0) scale(1);}
}
.toast-body{display:flex;align-items:flex-start;gap:14px;padding:16px 18px 12px;}
.toast-progress{height:3px;width:100%;transform-origin:left;animation:toastBar var(--dur,4s) linear forwards;}
@keyframes toastBar{from{transform:scaleX(1);}to{transform:scaleX(0);}}
.toast.success{border:1px solid rgba(0,255,157,0.25);}
.toast.success .toast-progress{background:linear-gradient(90deg,var(--green),rgba(0,255,157,0.3));}
.toast.warning{border:1px solid rgba(255,215,0,0.25);}
.toast.warning .toast-progress{background:linear-gradient(90deg,var(--gold),rgba(255,215,0,0.3));}
.toast.error{border:1px solid rgba(255,45,120,0.25);}
.toast.error .toast-progress{background:linear-gradient(90deg,var(--pink),rgba(255,45,120,0.3));}
.toast.info{border:1px solid rgba(0,245,255,0.25);}
.toast.info .toast-progress{background:linear-gradient(90deg,var(--cyan),rgba(0,245,255,0.3));}
.toast.loading{border:1px solid rgba(139,47,255,0.35);}
.toast.loading .toast-progress{background:linear-gradient(90deg,var(--purple),var(--cyan));animation:toastBarLoop 1.5s ease-in-out infinite;}
@keyframes toastBarLoop{0%{transform:translateX(-100%) scaleX(0.5);}50%{transform:translateX(0%) scaleX(1);}100%{transform:translateX(100%) scaleX(0.5);}}
.toast-icon-wrap{width:38px;height:38px;border-radius:10px;flex-shrink:0;display:flex;align-items:center;justify-content:center;font-size:1.3rem;}
.toast.success .toast-icon-wrap{background:rgba(0,255,157,0.12);}
.toast.warning .toast-icon-wrap{background:rgba(255,215,0,0.12);}
.toast.error   .toast-icon-wrap{background:rgba(255,45,120,0.12);}
.toast.info    .toast-icon-wrap{background:rgba(0,245,255,0.12);}
.toast.loading .toast-icon-wrap{background:rgba(139,47,255,0.12);}
.toast-content{flex:1;}
.toast-title{font-family:'Orbitron',monospace;font-size:0.7rem;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:3px;}
.toast.success .toast-title{color:var(--green);}
.toast.warning .toast-title{color:var(--gold);}
.toast.error   .toast-title{color:var(--pink);}
.toast.info    .toast-title{color:var(--cyan);}
.toast.loading .toast-title{color:var(--purple);}
.toast-msg{font-size:0.82rem;color:#a0b0cc;font-family:'Rajdhani',sans-serif;font-weight:500;line-height:1.4;}
.toast-close{font-size:0.9rem;color:var(--muted);cursor:pointer;padding:2px 4px;flex-shrink:0;transition:color 0.2s;}
.toast-close:hover{color:var(--text);}
.spin{display:inline-block;width:18px;height:18px;border:2px solid rgba(139,47,255,0.2);border-top-color:var(--purple);border-radius:50%;animation:spin 0.8s linear infinite;}
@keyframes spin{to{transform:rotate(360deg);}}

/* ── TOP DROP BANNER ── */
#top-banner-wrap{position:fixed;top:0;left:0;width:100vw;z-index:99500;display:flex;flex-direction:column;align-items:center;pointer-events:none;}
.top-banner{
    width:100%;background:rgba(5,7,15,0.97);backdrop-filter:blur(28px);
    border-bottom:2px solid var(--banner-color,#00f5ff);
    box-shadow:0 6px 40px var(--banner-glow,rgba(0,245,255,0.3));
    padding:0 48px;display:flex;align-items:center;gap:20px;
    height:0;overflow:hidden;opacity:0;position:relative;
    animation:bannerDrop 0.7s cubic-bezier(0.34,1.56,0.64,1) forwards;
    pointer-events:auto;
}
@keyframes bannerDrop{
    0%  {height:0;opacity:0;transform:translateY(-100%);}
    60% {height:72px;opacity:1;transform:translateY(4px);}
    100%{height:64px;opacity:1;transform:translateY(0);}
}
.top-banner.hide{animation:bannerUp 0.5s ease forwards!important;}
@keyframes bannerUp{from{height:64px;opacity:1;}to{height:0;opacity:0;transform:translateY(-100%);}}
.banner-module-badge{font-family:'Orbitron',monospace;font-size:0.62rem;font-weight:900;letter-spacing:3px;text-transform:uppercase;padding:5px 14px;border-radius:6px;background:var(--banner-bg,rgba(0,245,255,0.12));color:var(--banner-color,#00f5ff);border:1px solid var(--banner-color,#00f5ff);white-space:nowrap;flex-shrink:0;}
.banner-icon{font-size:1.6rem;flex-shrink:0;}
.banner-title{font-family:'Orbitron',monospace;font-size:0.85rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--banner-color,#00f5ff);}
.banner-sub{font-family:'Rajdhani',sans-serif;font-size:0.82rem;color:#a0b0cc;letter-spacing:0.5px;}
.banner-spinner{width:22px;height:22px;border:2px solid rgba(255,255,255,0.1);border-top-color:var(--banner-color,#00f5ff);border-radius:50%;animation:spin 0.7s linear infinite;flex-shrink:0;}
.banner-status{font-family:'JetBrains Mono',monospace;font-size:0.7rem;color:var(--banner-color,#00f5ff);letter-spacing:2px;text-transform:uppercase;opacity:0.8;}
.banner-scan{position:absolute;bottom:0;left:0;height:2px;width:40%;background:linear-gradient(90deg,transparent,var(--banner-color,#00f5ff),transparent);animation:scan 1.8s ease-in-out infinite;}
@keyframes scan{0%{left:-40%;opacity:0;}20%{opacity:1;}80%{opacity:1;}100%{left:100%;opacity:0;}}

/* ── EMPTY STATE ── */
.empty{background:var(--s1);border:2px dashed var(--border);border-radius:16px;padding:80px 40px;text-align:center;}

/* ── STREAMLIT OVERRIDES ── */
.stTextInput>div>div>input{background:var(--s1)!important;border:1px solid var(--border)!important;border-radius:10px!important;color:var(--text)!important;font-family:'Rajdhani',sans-serif!important;font-size:1.05rem!important;padding:14px 20px!important;transition:all 0.3s!important;}
.stTextInput>div>div>input:focus{border-color:var(--cyan)!important;box-shadow:0 0 24px rgba(0,245,255,0.14)!important;outline:none!important;}
.stProgress>div>div>div{background:linear-gradient(90deg,var(--cyan),var(--purple))!important;border-radius:4px!important;box-shadow:0 0 12px rgba(0,245,255,0.35)!important;}
[data-testid="metric-container"]{background:var(--s1)!important;border:1px solid var(--border)!important;border-radius:12px!important;padding:20px!important;}
[data-testid="stMetricValue"]{font-family:'Orbitron',monospace!important;color:var(--cyan)!important;font-size:1.7rem!important;}
[data-testid="stMetricLabel"]{color:var(--muted)!important;font-size:0.65rem!important;letter-spacing:2px!important;text-transform:uppercase!important;}
.stSuccess{background:rgba(0,255,157,0.06)!important;border-left:3px solid var(--green)!important;border-radius:8px!important;}
.stWarning{background:rgba(255,215,0,0.06)!important;border-left:3px solid var(--gold)!important;border-radius:8px!important;}
.stError  {background:rgba(255,45,120,0.06)!important;border-left:3px solid var(--pink)!important;border-radius:8px!important;}
.stInfo   {background:rgba(0,245,255,0.06)!important;border-left:3px solid var(--cyan)!important;border-radius:8px!important;}
[data-testid="stFileUploader"]{background:transparent!important;border:none!important;}
[data-testid="stDataFrame"]{border:1px solid var(--border)!important;border-radius:12px!important;overflow:hidden!important;}
[data-testid="stMultiSelect"]>div{background:var(--s1)!important;border-color:var(--border)!important;border-radius:8px!important;}
::-webkit-scrollbar{width:4px;}
::-webkit-scrollbar-track{background:var(--bg);}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:4px;}
::-webkit-scrollbar-thumb:hover{background:var(--cyan);}

/* Download button */
[data-testid="stDownloadButton"]>button{
    font-family:'Orbitron',monospace!important;font-size:0.65rem!important;font-weight:700!important;
    letter-spacing:2px!important;text-transform:uppercase!important;
    background:rgba(0,245,255,0.08)!important;color:var(--cyan)!important;
    border:1px solid rgba(0,245,255,0.3)!important;border-radius:8px!important;
    padding:10px 20px!important;height:40px!important;width:100%!important;
    transition:all 0.3s ease!important;
}
[data-testid="stDownloadButton"]>button:hover{
    background:rgba(0,245,255,0.15)!important;
    transform:translateY(-3px)!important;
    box-shadow:0 8px 20px rgba(0,245,255,0.2)!important;
}
</style>

<!-- BACKGROUND LAYERS -->
<div class="bg-grid"></div>
<div class="orbs"><div class="o1"></div><div class="o2"></div><div class="o3"></div></div>

<!-- CUSTOM CURSOR -->
<div id="cur"></div><div id="cur-r"></div><div id="cur-t"></div>

<!-- NETFLIX-STYLE INTRO (only on first load) -->
<div class="netflix-reveal" id="nfx">
    <div class="netflix-grid-lines"></div>
    <div class="netflix-logo">BOOK&nbsp;AI</div>
</div>

<!-- TOAST CONTAINER -->
<div class="toast-wrap" id="toast-wrap"></div>

<!-- TOP DROP BANNER CONTAINER -->
<div id="top-banner-wrap"></div>

<script>
// Cursor
const c=document.getElementById('cur'),r=document.getElementById('cur-r'),t=document.getElementById('cur-t');
function mv(e){
    c.style.left=e.clientX+'px';c.style.top=e.clientY+'px';
    r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';
    setTimeout(()=>{t.style.left=e.clientX+'px';t.style.top=e.clientY+'px';},80);
}
document.addEventListener('mousemove',mv);
document.addEventListener('mousedown',()=>{c.style.transform='translate(-50%,-50%) scale(0.5)';r.style.borderColor='rgba(255,45,120,0.8)';r.style.transform='translate(-50%,-50%) scale(1.5)';});
document.addEventListener('mouseup',()=>{c.style.transform='translate(-50%,-50%) scale(1)';r.style.borderColor='rgba(0,245,255,0.4)';r.style.transform='translate(-50%,-50%) scale(1)';});

// Netflix intro
if(sessionStorage.getItem('nfx_done')){
    const n=document.getElementById('nfx');
    if(n){n.style.display='none';}
} else {
    sessionStorage.setItem('nfx_done','1');
}

// ── TOP DROP BANNER ──
function showBanner(title, sub, icon, color, glow, bg){
    const wrap = document.getElementById('top-banner-wrap');
    if(!wrap) return;
    // remove existing
    wrap.innerHTML = '';
    const b = document.createElement('div');
    b.className = 'top-banner';
    b.style.setProperty('--banner-color', color);
    b.style.setProperty('--banner-glow', glow);
    b.style.setProperty('--banner-bg', bg);
    b.innerHTML = `
        <div class="banner-module-badge">${icon}</div>
        <div style="flex:1;">
            <div class="banner-title">${title}</div>
            <div class="banner-sub">${sub}</div>
        </div>
        <div class="banner-spinner"></div>
        <div class="banner-status">RUNNING</div>
        <div class="banner-scan"></div>
    `;
    wrap.appendChild(b);
}
function hideBanner(successMsg){
    const wrap = document.getElementById('top-banner-wrap');
    if(!wrap) return;
    const b = wrap.querySelector('.top-banner');
    if(b){
        // flash green on complete
        b.style.setProperty('--banner-color','#00ff9d');
        b.style.setProperty('--banner-glow','rgba(0,255,157,0.3)');
        b.querySelector('.banner-spinner').style.display='none';
        b.querySelector('.banner-status').textContent = '✅ DONE';
        b.querySelector('.banner-title').style.color = '#00ff9d';
        if(successMsg) b.querySelector('.banner-sub').textContent = successMsg;
        setTimeout(()=>{
            b.classList.add('hide');
            setTimeout(()=>wrap.innerHTML='', 600);
        }, 2200);
    }
}
window.showBanner = showBanner;
window.hideBanner = hideBanner;

// Rich Toast notification system
function showToast(msg, type='info', duration=4500, title=''){
    const icons={'success':'✅','warning':'⚠️','error':'❌','info':'ℹ️','loading':'<div class="spin"></div>'};
    const titles={'success':'Success','warning':'Warning','error':'Error','info':'Info','loading':'Processing...'};
    const wrap=document.getElementById('toast-wrap');
    if(!wrap) return null;
    const d=document.createElement('div');
    d.className=`toast ${type}`;
    const dur = type==='loading' ? 99999 : duration;
    const t = title || titles[type] || 'Notice';
    d.innerHTML=`
      <div class="toast-body">
        <div class="toast-icon-wrap">${icons[type]||'ℹ️'}</div>
        <div class="toast-content">
          <div class="toast-title">${t}</div>
          <div class="toast-msg">${msg}</div>
        </div>
        <span class="toast-close" onclick="this.closest('.toast').remove()">✕</span>
      </div>
      <div class="toast-progress" style="--dur:${dur/1000}s;"></div>
    `;
    wrap.appendChild(d);
    if(type!=='loading'){
        setTimeout(()=>{
            d.style.transition='all 0.4s ease';
            d.style.opacity='0';d.style.transform='translateX(60px) scale(0.9)';
            setTimeout(()=>d.remove(),400);
        },dur);
    }
    return d;
}
function dismissToast(d){ if(d){d.style.transition='all 0.3s ease';d.style.opacity='0';d.style.transform='translateX(60px)';setTimeout(()=>d&&d.remove(),300);} }
window.showToast=showToast;
window.dismissToast=dismissToast;
</script>
""", unsafe_allow_html=True)

# ── Session state ──
if 'page' not in st.session_state:
    st.session_state.page = 'Dashboard'

# ── NAV BAR ──
nav_items = [
    ('Dashboard',       '📊  Dashboard',     '#00f5ff', 'rgba(0,245,255,0.25)'),
    ('Pipeline',        '⚙️  Pipeline',       '#8b2fff', 'rgba(139,47,255,0.25)'),
    ('Search',          '🔍  Search',         '#ff2d78', 'rgba(255,45,120,0.25)'),
    ('Recommendations', '📋  Recommendations','#00ff9d', 'rgba(0,255,157,0.25)'),
]
pg = st.session_state.page
active_idx = [k for k,_,_,_ in nav_items].index(pg) if pg in [k for k,_,_,_ in nav_items] else 0
active_color = nav_items[active_idx][2]
active_glow  = nav_items[active_idx][3]

# Inject active color for the current page's button (columns 2–5 = nav buttons)
st.markdown(f"""
<style>
div[data-testid="column"]:nth-child({active_idx + 2}) .stButton>button {{
    background: linear-gradient(135deg, {active_color}cc, {active_color}66) !important;
    color: #05070f !important;
    border-color: {active_color} !important;
    box-shadow: 0 0 24px {active_glow}, 0 4px 16px {active_glow} !important;
    font-weight: 900 !important;
}}
div[data-testid="column"]:nth-child({active_idx + 2}) .stButton>button:hover {{
    transform: translateY(-4px) scale(1.06) !important;
    box-shadow: 0 12px 36px {active_glow} !important;
    color: #05070f !important;
}}
</style>
""", unsafe_allow_html=True)

logo_col, *nav_cols, spacer = st.columns([1.8, 1, 1, 1, 1, 0.5])
with logo_col:
    st.markdown('<div style="padding:12px 0 0 48px;"><span style="font-family:Orbitron,monospace;font-size:1.1rem;font-weight:900;letter-spacing:5px;"><span style="color:#00f5ff;text-shadow:0 0 20px rgba(0,245,255,0.6);">BOOK</span><span style="color:#e8f0ff;">AI</span></span></div>', unsafe_allow_html=True)

for col, (key, label, color, glow) in zip(nav_cols, nav_items):
    with col:
        if st.button(label, key=f"nav_{key}", use_container_width=True):
            st.session_state.page = key
            st.rerun()

st.markdown('<div class="dv" style="margin:0;"></div>', unsafe_allow_html=True)

# ── HELPERS ──
def hero(small=False):
    cls = "hero-sm" if small else "hero-wrap"
    st.markdown(f"""
    <div class="{cls}">
        <div class="hero-tag">◈ &nbsp; Circular Economy &nbsp;·&nbsp; Machine Learning &nbsp;·&nbsp; Inventory Intelligence</div>
        <div class="hero-main">
            <span class="hero-line1">AI Powered</span>
            <span class="hero-line2">Demand Forecasting</span>
        </div>
        <div class="hero-sub">System for Circular Economy Book Retailers</div>
        <div class="hero-accent"></div>
        {"" if small else '<div class="hero-desc">Upload your books dataset and let the AI pipeline predict demand, analyze inventory gaps and generate smart REORDER · CLEARANCE · OK recommendations.</div>'}
    </div>
    """, unsafe_allow_html=True)

def stat_grid(cards):
    """cards = list of (icon, value, label, color)"""
    colors = ['#00f5ff','#8b2fff','#ff2d78','#00ff9d']
    borders = ['var(--cyan)','var(--purple)','var(--pink)','var(--green)']
    shadows = ['rgba(0,245,255,0.15)','rgba(139,47,255,0.15)','rgba(255,45,120,0.15)','rgba(0,255,157,0.15)']
    html = '<div class="sg">'
    for i, (icon, val, lbl, col) in enumerate(cards):
        c = colors[i % len(colors)]
        b = borders[i % len(borders)]
        s = shadows[i % len(shadows)]
        html += f'''
        <div class="sc" style="border-top:2px solid {b};"
             onmouseenter="this.style.boxShadow='0 20px 50px {s},0 0 0 1px rgba(255,255,255,0.05)'"
             onmouseleave="this.style.boxShadow='none'">
            <div class="si">{icon}</div>
            <div class="sv" style="color:{c};">{val}</div>
            <div class="sl">{lbl}</div>
        </div>'''
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def toast_js(msg, typ='info'):
    st.markdown(f"<script>window.showToast('{msg}','{typ}');</script>", unsafe_allow_html=True)

def load_backend():
    try:
        from backend import DataPreprocessor, DemandForecastingModel, InventoryRecommender
        return DataPreprocessor, DemandForecastingModel, InventoryRecommender, True
    except:
        return None, None, None, False

# ══════════════════════════════════════════════
# PAGE 1 — DASHBOARD
# ══════════════════════════════════════════════
if st.session_state.page == 'Dashboard':
    hero(small=False)
    st.markdown('<div class="pb">', unsafe_allow_html=True)

    st.markdown("""
    <div class="upload-area">
        <div style="font-size:3.2rem;margin-bottom:16px;">📂</div>
        <div style="font-family:'Orbitron',monospace;font-size:1rem;letter-spacing:2px;color:#e8f0ff;margin-bottom:8px;">UPLOAD DATASET</div>
        <div style="font-size:0.88rem;color:#5a6a8a;">Drop your Books_data.csv here to begin</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader("", type=["csv"], label_visibility="collapsed")

    if uploaded:
        df = pd.read_csv(uploaded)
        st.session_state['df'] = df

        # Toast notification
        st.markdown(f"<script>window.showToast('Dataset loaded — {df.shape[0]:,} books · {df.shape[1]} columns','success');</script>", unsafe_allow_html=True)
        st.success(f"✅  Dataset loaded — {df.shape[0]:,} books · {df.shape[1]} columns")

        avg_p = df['sale price'].mean() if 'sale price' in df.columns else 0
        avg_u = df['units sold'].mean() if 'units sold' in df.columns else 0
        tot_r = df['gross sales'].sum() if 'gross sales' in df.columns else 0

        stat_grid([
            ('📚', f'{df.shape[0]:,}', 'Total Books', '#00f5ff'),
            ('💰', f'₹{avg_p:,.0f}', 'Avg Sale Price', '#8b2fff'),
            ('📦', f'{avg_u:,.0f}', 'Avg Units Sold', '#ff2d78'),
            ('📈', f'₹{tot_r/1e6:.1f}M', 'Total Revenue', '#00ff9d'),
        ])

        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="chart-section"><div class="slbl">◈ ANALYTICS</div><div class="sttl">Units Sold by Genre</div></div>', unsafe_allow_html=True)
            if 'genre' in df.columns and 'units sold' in df.columns:
                g = df.groupby('genre')['units sold'].mean().sort_values(ascending=False).head(8)
                fig, ax = plt.subplots(figsize=(7, 4.5))
                fig.patch.set_facecolor('#080d1a')
                ax.set_facecolor('#080d1a')
                colors = ['#00f5ff','#7b4fff','#ff2d78','#00e5a0','#ffd700','#3a4560','#3a4560','#3a4560']
                ax.barh(range(len(g)), g.values, color=colors[:len(g)], height=0.55)
                ax.set_yticks(range(len(g)))
                ax.set_yticklabels(g.index, color='#a0b0cc', fontsize=10)
                ax.tick_params(axis='x', colors='#5a6a8a', labelsize=9)
                for sp in ax.spines.values(): sp.set_color('#1a2540')
                ax.set_xlabel('Avg Units Sold', color='#5a6a8a', fontsize=9, labelpad=8)
                for i, val in enumerate(g.values):
                    ax.text(val + max(g.values)*0.01, i, f' {val:.0f}', va='center', color='#a0b0cc', fontsize=9, fontweight='bold')
                fig.tight_layout(pad=1.5)
                st.pyplot(fig); plt.close()

        with col2:
            st.markdown('<div class="chart-section"><div class="slbl">◈ DISTRIBUTION</div><div class="sttl">Sale Price Range</div></div>', unsafe_allow_html=True)
            if 'sale price' in df.columns:
                fig, ax = plt.subplots(figsize=(7, 4.5))
                fig.patch.set_facecolor('#080d1a')
                ax.set_facecolor('#080d1a')
                p = df['sale price'].dropna()
                n_bins, bins, patches = ax.hist(p, bins=28, edgecolor='#05070f', linewidth=0.5)
                for i, patch in enumerate(patches):
                    t2 = i / len(patches)
                    rv = int(0 + t2*139); gv = int(245 - t2*190); bv = int(255 - t2*80)
                    patch.set_facecolor(f'#{max(0,min(255,rv)):02x}{max(0,min(255,gv)):02x}{max(0,min(255,bv)):02x}')
                ax.axvline(p.mean(), color='#ff2d78', lw=1.5, linestyle='--', label=f'Mean  ₹{p.mean():,.0f}')
                ax.tick_params(colors='#5a6a8a', labelsize=9)
                for sp in ax.spines.values(): sp.set_color('#1a2540')
                ax.set_xlabel('Sale Price (₹)', color='#5a6a8a', fontsize=9, labelpad=8)
                ax.legend(facecolor='#080d1a', edgecolor='#1a2540', labelcolor='#a0b0cc', fontsize=9)
                fig.tight_layout(pad=1.5)
                st.pyplot(fig); plt.close()

        st.markdown('<div class="dv"></div>', unsafe_allow_html=True)
        st.markdown('<div class="slbl">◈ PREVIEW</div><div class="sttl">Sample Records</div>', unsafe_allow_html=True)
        st.dataframe(df.head(10), use_container_width=True, hide_index=True)
    else:
        st.markdown("""
        <div class="empty">
            <div style="font-size:4rem;margin-bottom:20px;">📚</div>
            <div style="font-family:'Orbitron',monospace;font-size:1rem;letter-spacing:3px;color:#e8f0ff;margin-bottom:10px;text-transform:uppercase;">No Dataset Loaded</div>
            <div style="color:#5a6a8a;font-size:0.92rem;">Upload Books_data.csv above to see analytics and run the AI pipeline</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════
# PAGE 2 — PIPELINE
# ══════════════════════════════════════════════
elif st.session_state.page == 'Pipeline':
    hero(small=True)
    st.markdown('<div class="pb">', unsafe_allow_html=True)
    st.markdown('<div class="slbl">◈ EXECUTION</div><div class="sttl">AI Pipeline — M1 → M2 → M3</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="pipe-grid">
        <div class="pc">
            <div class="pc-icon">🧹</div>
            <div class="pc-num" style="color:#00f5ff;">MODULE  01</div>
            <div class="pc-name" style="color:#00f5ff;">DataPreprocessor</div>
            <div class="pc-desc">Clean · Encode · Normalize<br>Feature Engineering</div>
        </div>
        <div class="pipe-arr" style="text-align:center;">──▶</div>
        <div class="pc">
            <div class="pc-icon">🤖</div>
            <div class="pc-num" style="color:#8b2fff;">MODULE  02</div>
            <div class="pc-name" style="color:#8b2fff;">Demand Forecasting</div>
            <div class="pc-desc">Random Forest · Gradient Boosting<br>5-Fold Cross Validation</div>
        </div>
        <div class="pipe-arr" style="text-align:center;">──▶</div>
        <div class="pc">
            <div class="pc-icon">📋</div>
            <div class="pc-num" style="color:#ff2d78;">MODULE  03</div>
            <div class="pc-name" style="color:#ff2d78;">Inventory Recommender</div>
            <div class="pc-desc">REORDER · CLEARANCE · OK<br>Priority Flagging · CSV Export</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if 'df' not in st.session_state:
        st.markdown("<script>window.showToast('Please load a dataset first from the Dashboard!','warning');</script>", unsafe_allow_html=True)
        st.warning("⚠️  Please load a dataset first from the Dashboard page!")
    else:
        df = st.session_state['df']
        st.markdown('<div class="exec-btn">', unsafe_allow_html=True)
        run = st.button("⚡   EXECUTE FULL PIPELINE", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

        if run:
            DP, DFM, IR, ok = load_backend()
            if not ok:
                st.markdown("<script>window.showToast('backend.py not found! Place it in the same folder.','error');</script>", unsafe_allow_html=True)
                st.error("❌  backend.py not found! Make sure it is in the same folder as app.py")
            else:
                # ── PERSISTENT BANNER PLACEHOLDER (top of pipeline output) ──
                banner = st.empty()

                def show_banner(module, title, subtitle, icon, color, glow):
                    banner.markdown(f"""
                    <div style="
                        position:fixed;top:0;left:0;width:100vw;z-index:99500;
                        background:rgba(5,7,15,0.97);backdrop-filter:blur(28px);
                        border-bottom:3px solid {color};
                        box-shadow:0 6px 50px {glow};
                        padding:0 48px;height:68px;
                        display:flex;align-items:center;gap:20px;
                        animation:bannerIn 0.6s cubic-bezier(0.34,1.56,0.64,1) forwards;
                        overflow:hidden;
                    ">
                        <style>
                        @keyframes bannerIn{{from{{transform:translateY(-100%);opacity:0;}}60%{{transform:translateY(5px);opacity:1;}}to{{transform:translateY(0);opacity:1;}}}}
                        @keyframes scanLine{{0%{{left:-40%;opacity:0;}}20%{{opacity:1;}}80%{{opacity:1;}}100%{{left:110%;opacity:0;}}}}
                        @keyframes pulseRing{{0%,100%{{transform:scale(1);opacity:1;}}50%{{transform:scale(1.6);opacity:0.4;}}}}
                        @keyframes spinMe{{to{{transform:rotate(360deg);}}}}
                        </style>
                        <!-- pulse dot -->
                        <div style="position:relative;width:14px;height:14px;flex-shrink:0;">
                            <div style="position:absolute;inset:0;border-radius:50%;background:{color};animation:pulseRing 1.2s ease-in-out infinite;"></div>
                            <div style="position:absolute;inset:2px;border-radius:50%;background:{color};"></div>
                        </div>
                        <!-- module badge -->
                        <div style="font-family:'Orbitron',monospace;font-size:0.6rem;font-weight:900;letter-spacing:3px;text-transform:uppercase;padding:4px 12px;border-radius:6px;background:{'rgba(0,245,255,0.1)' if color=='#00f5ff' else 'rgba(139,47,255,0.1)' if color=='#8b2fff' else 'rgba(255,45,120,0.1)' if color=='#ff2d78' else 'rgba(255,215,0,0.1)'};color:{color};border:1px solid {color};white-space:nowrap;flex-shrink:0;">{module}</div>
                        <!-- icon -->
                        <div style="font-size:1.7rem;flex-shrink:0;">{icon}</div>
                        <!-- text -->
                        <div style="flex:1;">
                            <div style="font-family:'Orbitron',monospace;font-size:0.85rem;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:{color};margin-bottom:2px;">{title}</div>
                            <div style="font-family:'Rajdhani',sans-serif;font-size:0.82rem;color:#a0b0cc;letter-spacing:0.5px;">{subtitle}</div>
                        </div>
                        <!-- spinner -->
                        <div style="width:22px;height:22px;border:2px solid rgba(255,255,255,0.1);border-top-color:{color};border-radius:50%;animation:spinMe 0.7s linear infinite;flex-shrink:0;"></div>
                        <!-- status -->
                        <div style="font-family:'JetBrains Mono',monospace;font-size:0.7rem;color:{color};letter-spacing:2px;text-transform:uppercase;opacity:0.85;">⬤ RUNNING</div>
                        <!-- scan line -->
                        <div style="position:absolute;bottom:0;left:0;height:2px;width:35%;background:linear-gradient(90deg,transparent,{color},transparent);animation:scanLine 1.8s ease-in-out infinite;"></div>
                    </div>
                    <!-- spacer so content isn't hidden behind banner -->
                    <div style="height:68px;"></div>
                    """, unsafe_allow_html=True)

                def done_banner(module, title, result_text, color):
                    banner.markdown(f"""
                    <div style="
                        position:fixed;top:0;left:0;width:100vw;z-index:99500;
                        background:rgba(5,7,15,0.97);backdrop-filter:blur(28px);
                        border-bottom:3px solid #00ff9d;
                        box-shadow:0 6px 50px rgba(0,255,157,0.35);
                        padding:0 48px;height:68px;
                        display:flex;align-items:center;gap:20px;
                        animation:bannerDone 0.4s ease forwards;
                    ">
                        <style>
                        @keyframes bannerDone{{from{{border-bottom-color:{color};}}to{{border-bottom-color:#00ff9d;}}}}
                        @keyframes bannerOut{{0%{{transform:translateY(0);opacity:1;}}100%{{transform:translateY(-100%);opacity:0;}}}}
                        </style>
                        <div style="font-size:1.6rem;">✅</div>
                        <div style="font-family:'Orbitron',monospace;font-size:0.65rem;font-weight:900;letter-spacing:3px;padding:4px 12px;border-radius:6px;background:rgba(0,255,157,0.1);color:#00ff9d;border:1px solid #00ff9d;flex-shrink:0;">{module}</div>
                        <div style="flex:1;">
                            <div style="font-family:'Orbitron',monospace;font-size:0.85rem;font-weight:700;letter-spacing:2px;color:#00ff9d;margin-bottom:2px;">{title} — COMPLETE</div>
                            <div style="font-family:'Rajdhani',sans-serif;font-size:0.82rem;color:#a0b0cc;">{result_text}</div>
                        </div>
                        <div style="font-family:'JetBrains Mono',monospace;font-size:0.75rem;color:#00ff9d;letter-spacing:2px;">✅ DONE</div>
                    </div>
                    <div style="height:68px;"></div>
                    """, unsafe_allow_html=True)

                def clear_banner():
                    banner.empty()

                # ── M1 ──
                st.markdown("""
                <div class="pipe-step pipe-step-m1" style="animation-delay:0s;">
                    <div class="pipe-step-icon">🧹</div>
                    <div class="pipe-step-content">
                        <div class="pipe-step-tag" style="color:#00f5ff;">◈ &nbsp; MODULE 01</div>
                        <div class="pipe-step-title" style="color:#00f5ff;">Data Preprocessing</div>
                    </div>
                    <div class="pipe-step-pulse" style="background:#00f5ff;box-shadow:0 0 10px #00f5ff;"></div>
                </div>
                """, unsafe_allow_html=True)

                show_banner("M1","Data Preprocessing","Cleaning · Encoding · Normalizing · Feature Engineering","🧹","#00f5ff","rgba(0,245,255,0.3)")
                p1 = st.progress(0); l1 = st.empty()
                l1.info("⚙️  Initializing DataPreprocessor...")
                preprocessor = DP(df); p1.progress(15)
                l1.info("🔢  Converting ratings to numbers...")
                df_c = preprocessor.convert_ratings_to_numbers(); p1.progress(30)
                l1.info("🩹  Handling missing values with median imputation...")
                df_c = preprocessor.handle_missing_values(); p1.progress(50)
                l1.info("🏷️  Label encoding categorical columns...")
                df_c = preprocessor.encode_categories(); p1.progress(68)
                l1.info("🔧  Engineering new features (Book_Age, popularity_score...)...")
                df_c = preprocessor.create_features(); p1.progress(82)
                l1.info("⚖️  Normalizing features with MinMaxScaler...")
                X, y = preprocessor.prepare_features(); p1.progress(100)
                l1.success(f"✅  M1 Complete — {X.shape[1]} features · {X.shape[0]} samples")
                done_banner("M1","Data Preprocessing",f"{X.shape[1]} features prepared · {X.shape[0]} samples cleaned · MinMaxScaler applied","#00f5ff")
                import time; time.sleep(1.8); clear_banner()

                st.markdown(f"""
                <div class="status-grid">
                    <div class="scard scard-cyan" style="animation-delay:0.1s;">
                        <div class="scard-icon">⚡</div>
                        <div class="scard-val" style="color:#00f5ff;">{X.shape[1]}</div>
                        <div class="scard-lbl">Features Created</div>
                    </div>
                    <div class="scard scard-purple" style="animation-delay:0.2s;">
                        <div class="scard-icon">📊</div>
                        <div class="scard-val" style="color:#8b2fff;">{X.shape[0]:,}</div>
                        <div class="scard-lbl">Total Samples</div>
                    </div>
                    <div class="scard scard-green" style="animation-delay:0.3s;">
                        <div class="scard-icon">✅</div>
                        <div class="scard-val" style="color:#00ff9d;">CLEAN</div>
                        <div class="scard-lbl">Data Status</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ── M2 ── Random Forest
                st.markdown("""
                <div class="pipe-step pipe-step-m2" style="animation-delay:0.1s;">
                    <div class="pipe-step-icon">🤖</div>
                    <div class="pipe-step-content">
                        <div class="pipe-step-tag" style="color:#8b2fff;">◈ &nbsp; MODULE 02</div>
                        <div class="pipe-step-title" style="color:#8b2fff;">Demand Forecasting</div>
                    </div>
                    <div class="pipe-step-pulse" style="background:#8b2fff;box-shadow:0 0 10px #8b2fff;"></div>
                </div>
                """, unsafe_allow_html=True)

                show_banner("M2 · RANDOM FOREST","Training Random Forest Regressor","n_estimators=100 · max_depth=15 · min_samples_split=5 · 80/20 Train-Test Split","🌲","#8b2fff","rgba(139,47,255,0.3)")
                p2 = st.progress(0); l2 = st.empty()
                l2.info("🌲  Fitting Random Forest — 100 trees, max_depth=15...")
                p2.progress(15)
                model = DFM()
                results = model.train_and_evaluate(X, y)
                p2.progress(55)

                # Switch banner to Gradient Boosting
                show_banner("M2 · GRADIENT BOOSTING","Training Gradient Boosting Regressor","n_estimators=100 · learning_rate=0.1 · max_depth=5 · 5-Fold Cross Validation","🤖","#ff2d78","rgba(255,45,120,0.3)")
                l2.info("🤖  Fitting Gradient Boosting — learning_rate=0.1, 5-Fold CV...")
                p2.progress(78)
                l2.info("🔮  Generating predictions for all books...")
                preds = model.best_model.predict(X).tolist()
                p2.progress(100)
                l2.success(f"✅  M2 Complete — Best Model: {model.best_model_name}")

                r2_val = f"{results[model.best_model_name]['r2']:.4f}"
                best_name = model.best_model_name
                done_banner("M2","Demand Forecasting",f"Best: {best_name} · R²={r2_val} · Predictions generated for {len(preds):,} books","#8b2fff")
                time.sleep(1.8); clear_banner()

                best = results[model.best_model_name]
                st.markdown(f"""
                <div class="status-grid-4">
                    <div class="scard scard-purple" style="animation-delay:0.1s;">
                        <div class="scard-icon">🏆</div>
                        <div class="scard-val" style="color:#8b2fff;font-size:1.1rem;">{model.best_model_name.split()[0]}</div>
                        <div class="scard-lbl">Best Model</div>
                    </div>
                    <div class="scard scard-cyan" style="animation-delay:0.2s;">
                        <div class="scard-icon">📈</div>
                        <div class="scard-val" style="color:#00f5ff;">{best['r2']:.4f}</div>
                        <div class="scard-lbl">R² Score</div>
                    </div>
                    <div class="scard scard-gold" style="animation-delay:0.3s;">
                        <div class="scard-icon">🎯</div>
                        <div class="scard-val" style="color:#ffd700;">{best['mae']:.1f}</div>
                        <div class="scard-lbl">MAE</div>
                    </div>
                    <div class="scard scard-pink" style="animation-delay:0.4s;">
                        <div class="scard-icon">📉</div>
                        <div class="scard-val" style="color:#ff2d78;">{best['rmse']:.1f}</div>
                        <div class="scard-lbl">RMSE</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # Model comparison chart
                st.markdown('<div class="slbl" style="margin-top:28px;text-align:center;">◈ MODEL COMPARISON</div>', unsafe_allow_html=True)
                fig, axes = plt.subplots(1, 3, figsize=(14, 5))
                fig.patch.set_facecolor('#080d1a')
                plt.subplots_adjust(wspace=0.45)
                metrics = ['r2','mae','rmse']
                labels  = ['R²  Score','MAE','RMSE']
                bar_clrs = ['#00f5ff','#8b2fff']
                for ax, metric, lbl in zip(axes, metrics, labels):
                    ax.set_facecolor('#080d1a')
                    vals  = [results[k][metric] for k in results]
                    bars  = ax.bar(range(len(results)), vals, color=bar_clrs, width=0.45, zorder=3)
                    ax.set_xticks(range(len(results)))
                    ax.set_xticklabels(['Random\nForest','Gradient\nBoosting'], color='#a0b0cc', fontsize=10)
                    ax.set_title(lbl, color='#e8f0ff', fontsize=11, pad=14, fontweight='bold')
                    ax.tick_params(axis='y', colors='#5a6a8a', labelsize=9)
                    ax.grid(axis='y', color='#1a2540', linewidth=0.5, zorder=0)
                    for sp in ax.spines.values(): sp.set_color('#1a2540')
                    for bar, val in zip(bars, vals):
                        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+max(vals)*0.03,
                                f'{val:.3f}', ha='center', va='bottom', color='#e8f0ff', fontsize=10, fontweight='bold')
                fig.tight_layout(pad=2.5)
                st.pyplot(fig); plt.close()

                # ── M3 ──
                st.markdown("""
                <div class="pipe-step pipe-step-m3" style="animation-delay:0.2s;">
                    <div class="pipe-step-icon">📋</div>
                    <div class="pipe-step-content">
                        <div class="pipe-step-tag" style="color:#ff2d78;">◈ &nbsp; MODULE 03</div>
                        <div class="pipe-step-title" style="color:#ff2d78;">Inventory Recommender</div>
                    </div>
                    <div class="pipe-step-pulse" style="background:#ff2d78;box-shadow:0 0 10px #ff2d78;"></div>
                </div>
                """, unsafe_allow_html=True)

                show_banner("M3","Inventory Recommender","Comparing predicted demand vs stock · Flagging REORDER · CLEARANCE · OK","📋","#ffd700","rgba(255,215,0,0.3)")
                p3 = st.progress(0); l3 = st.empty()
                l3.info("🏷️  Generating REORDER / CLEARANCE / OK flags...")
                p3.progress(40)
                recommender = IR()
                recs = recommender.generate_recommendations(df_c, preds)
                p3.progress(100)
                l3.success(f"✅  M3 Complete — {len(recs):,} recommendations generated!")

                st.session_state['recommendations'] = recs
                ro   = len(recs[recs['Action'] == 'REORDER'])
                cl   = len(recs[recs['Action'] == 'CLEARANCE'])
                ok2  = len(recs[recs['Action'] == 'OK'])

                done_banner("M3","Inventory Recommender",f"{ro} REORDER · {cl} CLEARANCE · {ok2} OK · {len(recs):,} books processed","#ffd700")
                time.sleep(1.8); clear_banner()

                st.markdown(f"""
                <div class="status-grid-4">
                    <div class="scard scard-pink" style="animation-delay:0.1s;">
                        <div class="scard-icon">🔴</div>
                        <div class="scard-val" style="color:#ff2d78;">{ro}</div>
                        <div class="scard-lbl">Reorder</div>
                    </div>
                    <div class="scard scard-gold" style="animation-delay:0.2s;">
                        <div class="scard-icon">🟡</div>
                        <div class="scard-val" style="color:#ffd700;">{cl}</div>
                        <div class="scard-lbl">Clearance</div>
                    </div>
                    <div class="scard scard-green" style="animation-delay:0.3s;">
                        <div class="scard-icon">🟢</div>
                        <div class="scard-val" style="color:#00ff9d;">{ok2}</div>
                        <div class="scard-lbl">OK</div>
                    </div>
                    <div class="scard scard-cyan" style="animation-delay:0.4s;">
                        <div class="scard-icon">📚</div>
                        <div class="scard-val" style="color:#00f5ff;">{len(recs):,}</div>
                        <div class="scard-lbl">Total Books</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.balloons()
                st.success("🎉  Pipeline complete! Go to Search or Recommendations to explore results.")

    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════
# PAGE 3 — SEARCH
# ══════════════════════════════════════════════
elif st.session_state.page == 'Search':
    hero(small=True)
    st.markdown('<div class="pb">', unsafe_allow_html=True)
    st.markdown('<div class="slbl">◈ SEARCH</div><div class="sttl">Find Any Book</div>', unsafe_allow_html=True)

    if 'recommendations' not in st.session_state:
        st.markdown("<script>window.showToast('Run the pipeline first from the Pipeline page!','warning');</script>", unsafe_allow_html=True)
        st.warning("⚠️  Please run the pipeline first from the Pipeline page!")
    else:
        recs = st.session_state['recommendations']
        query = st.text_input("", "", placeholder="🔍   Type a book name to search...", label_visibility="collapsed")

        if query:
            mask = recs['Book Name'].fillna('').astype(str).str.contains(query, case=False, na=False)
            res  = recs[mask]
            st.markdown(f'<div style="color:#5a6a8a;font-size:0.85rem;margin:10px 0 22px;letter-spacing:1px;text-align:center;">{len(res)} result(s) found for &nbsp;<span style="color:#00f5ff;font-family:JetBrains Mono,monospace;">"{query}"</span></div>', unsafe_allow_html=True)

            if len(res) > 0:
                for idx, (_, book) in enumerate(res.iterrows()):
                    action = book['Action']
                    accent = {'REORDER':'#ff2d78','CLEARANCE':'#ffd700','OK':'#00ff9d'}.get(action,'#5a6a8a')
                    bcls   = {'REORDER':'b-reorder','CLEARANCE':'b-clearance','OK':'b-ok'}.get(action,'')
                    st.markdown(f"""
                    <div class="rc" style="border-left:3px solid {accent};animation-delay:{idx*0.08}s;">
                        <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                            <div>
                                <div style="font-family:'Orbitron',monospace;font-size:1rem;letter-spacing:1px;color:#e8f0ff;margin-bottom:6px;">📖 &nbsp;{book['Book Name']}</div>
                                <div style="color:#5a6a8a;font-size:0.85rem;letter-spacing:1px;">✍ &nbsp;{book.get('Author','Unknown')} &nbsp;&nbsp;·&nbsp;&nbsp; 📂 &nbsp;{book.get('Genre','Unknown')}</div>
                            </div>
                            <span class="badge {bcls}">{action}</span>
                        </div>
                        <div class="ms-grid">
                            <div class="ms"><div class="mv" style="color:#e8f0ff;">{int(book['Current Stock'])}</div><div class="ml">Current Stock</div></div>
                            <div class="ms"><div class="mv" style="color:#00f5ff;">{float(book['Predicted Demand']):.0f}</div><div class="ml">Predicted Demand</div></div>
                            <div class="ms"><div class="mv" style="color:#8b2fff;">{int(book['Recommended Stock'])}</div><div class="ml">Recommended Stock</div></div>
                            <div class="ms"><div class="mv" style="color:{accent};">{int(book['Order Quantity'])} / {book['Priority']}</div><div class="ml">Order Qty / Priority</div></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="empty">
                    <div style="font-size:3.5rem;margin-bottom:16px;">🔍</div>
                    <div style="font-family:'Orbitron',monospace;font-size:1rem;letter-spacing:3px;color:#e8f0ff;margin-bottom:8px;text-transform:uppercase;">No Results Found</div>
                    <div style="color:#5a6a8a;font-size:0.9rem;">No books matching "{query}"</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style="background:#080d1a;border:1px solid #1a2540;border-radius:12px;padding:48px;text-align:center;margin-top:16px;">
                <div style="font-size:2.8rem;margin-bottom:16px;">🔍</div>
                <div style="color:#5a6a8a;font-size:0.95rem;letter-spacing:1px;">Search from &nbsp;<span style="color:#00f5ff;font-family:Orbitron,monospace;">{len(recs):,}</span>&nbsp; books</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════
# PAGE 4 — RECOMMENDATIONS
# ══════════════════════════════════════════════
elif st.session_state.page == 'Recommendations':
    hero(small=True)
    st.markdown('<div class="pb">', unsafe_allow_html=True)
    st.markdown('<div class="slbl">◈ RESULTS</div><div class="sttl">All Inventory Recommendations</div>', unsafe_allow_html=True)

    if 'recommendations' not in st.session_state:
        st.markdown("<script>window.showToast('Run the pipeline first from the Pipeline page!','warning');</script>", unsafe_allow_html=True)
        st.warning("⚠️  Please run the pipeline first from the Pipeline page!")
    else:
        recs = st.session_state['recommendations']

        c1, c2, c3 = st.columns([2,2,1])
        with c1:
            af = st.multiselect("Filter by Action",   ["REORDER","CLEARANCE","OK"],     default=["REORDER","CLEARANCE","OK"])
        with c2:
            pf = st.multiselect("Filter by Priority", ["HIGH","MEDIUM","LOW"],           default=["HIGH","MEDIUM","LOW"])
        with c3:
            st.markdown("<br>", unsafe_allow_html=True)
            csv_d = recs.to_csv(index=False).encode('utf-8')
            st.download_button("⬇  Export CSV", csv_d, "inventory_recommendations.csv", "text/csv", use_container_width=True)

        filtered = recs[recs['Action'].isin(af) & recs['Priority'].isin(pf)]
        ro  = len(filtered[filtered['Action']=='REORDER'])
        cl  = len(filtered[filtered['Action']=='CLEARANCE'])
        ok2 = len(filtered[filtered['Action']=='OK'])

        stat_grid([
            ('📊', f'{len(filtered):,}', 'Showing', '#00f5ff'),
            ('🔴', str(ro),  'Reorder',   '#ff2d78'),
            ('🟡', str(cl),  'Clearance', '#ffd700'),
            ('🟢', str(ok2), 'OK',        '#00ff9d'),
        ])

        if len(filtered) == 0:
            st.markdown("""
            <div class="empty" style="margin-top:20px;">
                <div style="font-size:3rem;margin-bottom:16px;">🔎</div>
                <div style="font-family:'Orbitron',monospace;font-size:0.95rem;letter-spacing:3px;color:#e8f0ff;margin-bottom:8px;text-transform:uppercase;">No Matching Records</div>
                <div style="color:#5a6a8a;font-size:0.9rem;">Try adjusting the filters above</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("<br>", unsafe_allow_html=True)
            st.dataframe(
                filtered, use_container_width=True, hide_index=True,
                column_config={
                    "Book Name":         st.column_config.TextColumn("Book Name",       width="large"),
                    "Author":            st.column_config.TextColumn("Author",          width="medium"),
                    "Genre":             st.column_config.TextColumn("Genre",           width="small"),
                    "Current Stock":     st.column_config.NumberColumn("Current Stock", format="%d"),
                    "Predicted Demand":  st.column_config.NumberColumn("Predicted Demand", format="%.1f"),
                    "Recommended Stock": st.column_config.NumberColumn("Rec. Stock",    format="%d"),
                    "Action":            st.column_config.TextColumn("Action",          width="small"),
                    "Order Quantity":    st.column_config.NumberColumn("Order Qty",     format="%d"),
                    "Priority":          st.column_config.TextColumn("Priority",        width="small"),
                }
            )

    st.markdown('</div>', unsafe_allow_html=True)
