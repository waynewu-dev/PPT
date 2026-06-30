#!/usr/bin/env python3
"""Build Guangqi WorkBuddy PPT using Fluid Intelligence Design System."""

import os

OUTPUT = r"C:\Users\Administrator\WorkBuddy\2026-06-26-15-06-06\广汽集团WorkBuddy解决方案-Fluid.html"

def build():
    parts = []

    # ============================================================
    # HEAD — DOCTYPE, fonts, slide engine CSS, custom CSS
    # ============================================================
    parts.append(r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>WorkBuddy x 广汽集团 — 汽车门店AI经营助手</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;600;700;800&family=Inter:wght@400;500&family=Geist:wght@400;500;600&family=Noto+Sans+SC:wght@300;400;500;700&family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet">
<script>
tailwind.config = {
  theme: {
    extend: {
      colors: {
        'tencent-blue': '#0052d9',
        'product-orange': '#f37142',
        'business-blue': '#308eef',
        'strategy-green': '#2ba471',
        'primary': '#0052d9',
        'primary-container': '#0050cb',
        'secondary': '#00ccf9',
        'secondary-container': '#e0f2fe',
        'surface': '#faf8ff',
        'on-surface': '#131b2e',
        'on-surface-variant': '#5a6480',
        'outline': '#8895b5',
        'outline-variant': '#c5ccde',
        'on-primary': '#ffffff'
      }
    }
  }
}
</script>
<style>
/* ---- Slide Engine CSS ---- */
html, body { margin:0; padding:0; width:100%; height:100%; overflow:hidden; font-family:'Noto Sans SC','Inter',sans-serif; background:#000; }
.slides-container { width:100vw; height:100vh; overflow:hidden; position:relative; background:#faf8ff; }
.slide { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; width:100vw; height:100vh; transition:transform 0.6s cubic-bezier(0.4,0,0.2,1); will-change:transform; }
.slide.active { transform:translateY(0); }
.slide.above { transform:translateY(-100vh); }
.slide.below { transform:translateY(100vh); }
.nav-dots { position:fixed; right:24px; top:50%; transform:translateY(-50%); display:flex; flex-direction:column; gap:12px; z-index:1000; }
.nav-dot { width:10px; height:10px; border-radius:50%; background:rgba(0,82,217,0.25); cursor:pointer; transition:all 0.3s ease; border:2px solid transparent; }
.nav-dot:hover { background:rgba(0,82,217,0.5); transform:scale(1.3); }
.nav-dot.active { background:#0052D9; border-color:rgba(255,255,255,0.8); box-shadow:0 0 8px rgba(0,82,217,0.4); }
.slide-counter { position:fixed; bottom:24px; left:50%; transform:translateX(-50%); background:rgba(255,255,255,0.8); backdrop-filter:blur(8px); border-radius:20px; padding:6px 20px; font-size:13px; color:#0052D9; font-weight:600; z-index:1000; box-shadow:0 2px 12px rgba(0,0,0,0.08); letter-spacing:0.05em; }
.instruction-hint { position:fixed; bottom:60px; left:50%; transform:translateX(-50%); color:rgba(0,82,217,0.5); font-size:13px; z-index:1000; pointer-events:none; transition:opacity 0.8s ease; }
.instruction-hint.fade { opacity:0; }

/* ---- Fluid Shared Styles ---- */
.glass-card { background:rgba(255,255,255,0.7); backdrop-filter:blur(10px); border:1px solid rgba(255,255,255,0.3); }
.glass-card-hover { background:rgba(255,255,255,.65); backdrop-filter:blur(24px); border:1px solid rgba(255,255,255,.4); transition:all .3s cubic-bezier(.4,0,.2,1); }
.glass-card-hover:hover { background:rgba(255,255,255,.85); transform:translateY(-4px); box-shadow:0 12px 32px -8px rgba(0,80,203,.12); }
.card-shadow { box-shadow:0 10px 30px -10px rgba(0,0,0,0.05); }
.industry-icon-bg { background:linear-gradient(135deg,#0066ff 0%,#0040a4 100%); }
.header-gradient-text { background:linear-gradient(90deg,#0050cb 0%,#00ccf9 100%); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.tencent-blue { color:#0052d9; }
.bg-tencent-blue { background-color:#0052d9; }
.product-orange { color:#f37142; }
.business-blue { color:#308eef; }
.strategy-green { color:#2ba471; }
.border-l-product-orange { border-left-color:#f37142; }
.border-l-business-blue { border-left-color:#308eef; }
.border-l-strategy-green { border-left-color:#2ba471; }
.text-tencent-blue { color:#0052d9; }
.text-product-orange { color:#f37142; }
.text-business-blue { color:#308eef; }
.text-strategy-green { color:#2ba471; }
.bg-mesh { background-color:#faf8ff; background-image:radial-gradient(at 0% 0%,rgba(0,80,203,.05) 0px,transparent 50%),radial-gradient(at 100% 0%,rgba(0,204,249,.08) 0px,transparent 50%),radial-gradient(at 50% 100%,rgba(67,69,209,.05) 0px,transparent 50%); }
.glass-container { background:rgba(255,255,255,0.7); backdrop-filter:blur(32px); border:1px solid rgba(255,255,255,0.3); }
.parallelogram { clip-path:polygon(25% 0%,100% 0%,75% 100%,0% 100%); }
.vertical-text { writing-mode:vertical-rl; text-orientation:mixed; }

/* Cover */
.aspect-16-9-container { aspect-ratio:16/9; width:100vw; max-height:100vh; margin:auto; position:relative; overflow:hidden; }
.diagonal-overlay { position:absolute; top:0; left:0; width:78%; height:100%; background-color:#0052D9; clip-path:polygon(0 0,100% 0,82% 100%,0 100%); z-index:10; }
.main-title { font-size:5.5vw; line-height:1.2; letter-spacing:-0.02em; }
.sub-title { font-size:2.2vw; opacity:0.9; }
.footer-text { font-size:1.8vw; letter-spacing:0.05em; }

/* TOC */
.gradient-mesh { background-color:#faf8ff; background-image:radial-gradient(at 0% 0%,hsla(217,100%,90%,1) 0px,transparent 50%),radial-gradient(at 50% 0%,hsla(217,100%,95%,1) 0px,transparent 50%),radial-gradient(at 0% 50%,hsla(217,100%,98%,1) 0px,transparent 50%); }
.toc-item { transition:transform 0.2s cubic-bezier(0.4,0,0.2,1); }
.toc-item:hover { transform:translateX(8px); }
.toc-number { font-size:44px; line-height:1; color:#0050cb; font-style:italic; font-weight:bold; opacity:0.3; transition:opacity 0.2s; }
.toc-item:hover .toc-number { opacity:1; }

/* Case */
.section-accent-left { border-left:4px solid #0066ff; }
.section-accent-orange { border-left:4px solid #ff6b35; }
.section-accent-green { border-left:4px solid #34a853; }

/* Timeline */
.timeline-line { height:1px; background:#00ccf9; width:100%; position:absolute; top:50%; }
.timeline-dot { width:24px; height:24px; background:#0050cb; border-radius:50%; z-index:10; }
.timeline-connect-up { width:1px; background:#00ccf9; position:absolute; bottom:24px; left:50%; }
.timeline-connect-down { width:1px; background:#00ccf9; position:absolute; top:24px; left:50%; }
.milestone-marker { width:16px; height:16px; background:#0050cb; border-radius:50%; position:absolute; left:-7px; z-index:10; border:3px solid #fff; box-shadow:0 0 0 2px rgba(0,80,203,0.3); }
.connector-line { width:2px; position:absolute; }

/* Architecture */
.tier-solutions { background-color:#00b5d1; }
.tier-platform { background-color:#0066ff; }
.tier-infra { background-color:#0052cc; }
.tier-data { background-color:#7c3aed; }

/* Ending */
.thank-you-text { font-family:'Noto Sans SC',sans-serif; font-style:italic; letter-spacing:0.05em; text-shadow:2px 2px 4px rgba(0,0,0,0.1); }
</style>
</head>
<body>
<div class="slides-container">
''')

    # ============================================================
    # SLIDE 1: COVER
    # ============================================================
    parts.append(r'''
<section class="slide active" data-slide-type="cover">
  <main class="aspect-16-9-container bg-white flex">
    <div class="absolute inset-0 w-full h-full z-0">
      <img alt="Background" class="w-full h-full object-cover object-right" src="" onerror="this.parentElement.style.background='linear-gradient(135deg, #e8f0fe 0%, #d2e3fc 30%, #c5d9f8 60%, #e8f0fe 100%)';this.style.display='none'">
    </div>
    <div class="diagonal-overlay flex flex-col justify-between p-[6%] text-white">
      <header class="flex items-center space-x-12">
        <span class="text-3xl font-black tracking-wider">悦智 · AI</span>
      </header>
      <section class="mt-[-4%]">
        <h1 class="main-title font-bold mb-4">WorkBuddy x 广汽集团</h1>
        <p class="sub-title font-medium">汽车门店AI经营助手 · 4大AI员工 x 16个业务场景</p>
      </section>
      <footer>
        <p class="footer-text font-medium">悦智 WorkBuddy 团队</p>
      </footer>
    </div>
    <div class="absolute right-[3%] top-1/2 -translate-y-1/2 z-15" style="width:42%;max-width:620px;">
      <img src="userEcol-section-bg.jpg" class="w-full h-auto object-contain rounded-2xl shadow-2xl" alt="广汽汽车">
    </div>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 2: TOC
    # ============================================================
    toc_items = [
        ("01", "行业挑战与机遇"),
        ("02", "WorkBuddy 产品定位"),
        ("03", "四大AI员工概览"),
        ("04", "为什么叫AI员工"),
        ("05", "16个核心业务场景"),
        ("06", "场景优先级矩阵"),
        ("07", "产品技术架构"),
        ("08", "四阶段实施路线图"),
        ("09", "投资回报 ROI 分析"),
        ("10", "总结与合作模式"),
    ]
    toc_html = ""
    for num, title in toc_items:
        toc_html += f'''          <div class="toc-item flex items-center gap-6 group">
            <span class="toc-number">{num}</span>
            <span class="text-xl font-bold text-on-surface tracking-wide" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">{title}</span>
          </div>
'''

    parts.append(f'''
<section class="slide" data-slide-type="toc">
  <div class="w-full h-full flex flex-row overflow-hidden gradient-mesh">
    <div class="w-[35%] h-full relative overflow-hidden flex items-center justify-center p-12">
      <div class="relative w-full h-[80%] flex items-center justify-center">
        <div class="absolute w-[120%] h-[120%] bg-primary/5 rounded-full blur-[120px]"></div>
        <div class="relative w-full aspect-square max-w-md">
          <div class="absolute inset-0 bg-white/40 backdrop-blur-3xl rounded-[3rem] border border-white/30 shadow-2xl overflow-hidden group" style="background:linear-gradient(135deg,#e0e7ff,#dae2fd);">
            <svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:100%;">
              <circle cx="200" cy="160" r="100" fill="none" stroke="#0050cb" stroke-width="2" opacity="0.15"/>
              <circle cx="200" cy="160" r="65" fill="none" stroke="#308eef" stroke-width="2.5" opacity="0.2"/>
              <circle cx="200" cy="160" r="30" fill="#0052d9" opacity="0.1"/>
              <rect x="80" y="240" width="70" height="70" rx="14" fill="none" stroke="#0052d9" stroke-width="2" opacity="0.12" transform="rotate(15 115 275)"/>
              <rect x="270" y="230" width="85" height="85" rx="17" fill="none" stroke="#308eef" stroke-width="1.5" opacity="0.1" transform="rotate(-10 312 272)"/>
              <line x1="200" y1="160" x2="115" y2="275" stroke="#0050cb" stroke-width="0.8" opacity="0.12"/>
              <line x1="200" y1="160" x2="312" y2="272" stroke="#308eef" stroke-width="0.8" opacity="0.1"/>
              <circle cx="115" cy="275" r="4" fill="#0050cb" opacity="0.3"/>
              <circle cx="312" cy="272" r="3.5" fill="#308eef" opacity="0.25"/>
              <path d="M 0 340 Q 100 300 200 340 Q 300 380 400 340" fill="none" stroke="#0050cb" stroke-width="1.5" opacity="0.08"/>
            </svg>
          </div>
          <div class="absolute -top-8 -right-8 w-24 h-24 bg-[#00ccf9]/30 backdrop-blur-lg rounded-full border border-white/40 shadow-lg"></div>
          <div class="absolute -bottom-12 left-1/4 w-40 h-40 bg-primary/10 backdrop-blur-md rounded-full border border-white/20 shadow-xl"></div>
        </div>
      </div>
    </div>
    <div class="w-[65%] h-full flex items-center bg-white/40 backdrop-blur-sm px-24">
      <div class="max-w-4xl w-full">
        <div class="mb-16">
          <h1 class="text-6xl font-black italic text-primary tracking-tight mb-4" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">目录</h1>
          <div class="w-24 h-1.5 bg-primary rounded-full"></div>
        </div>
        <div class="grid grid-cols-2 gap-x-24 gap-y-8">
{toc_html}
        </div>
        <div class="mt-20 flex items-center gap-3 text-outline opacity-40">
          <span class="text-xs uppercase tracking-widest" style="font-family:'Geist',sans-serif;">WorkBuddy GAC SOLUTION</span>
          <div class="w-8 h-px bg-outline"></div>
          <span class="text-xs" style="font-family:'Geist',sans-serif;">V3.0</span>
        </div>
      </div>
    </div>
  </div>
</section>
''')

    # ============================================================
    # SLIDE 3: Ch01 — Why GAC needs AI (Layout C: Mixed)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-mixed">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden">
    <header class="mb-6 flex-shrink-0">
      <div class="flex items-center gap-3 mb-2">
        <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
        <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">行业挑战与机遇</h1>
      </div>
      <p class="text-lg text-on-surface-variant mt-1">当前汽车经销商面临的三大核心困境 · WorkBuddy如何破局</p>
    </header>
    <section class="grid grid-cols-12 gap-10 flex-grow min-h-0">
      <div class="col-span-7 flex flex-col">
        <div class="flex items-center gap-3 mb-6">
          <span class="material-symbols-outlined text-product-orange text-3xl">warning</span>
          <h4 class="text-2xl font-bold text-slate-800">门店经营三大困境</h4>
        </div>
        <div class="space-y-4 flex-grow">
          <div class="flex items-center bg-white/70 p-5 rounded-xl border border-slate-100 shadow-sm backdrop-blur-sm">
            <div class="w-14 h-14 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-2xl mr-6 shrink-0">1</div>
            <div>
              <p class="text-xl text-slate-800 font-bold">销售效率低下</p>
              <p class="text-base text-slate-500 mt-1">人工接待忙时排队<span class="text-red-500 font-bold">30分钟+</span>，报价出单<span class="text-red-500 font-bold">手工30分钟</span>，试驾转化率仅<span class="text-red-500 font-bold">15%</span></p>
            </div>
          </div>
          <div class="flex items-center bg-white/70 p-5 rounded-xl border border-slate-100 shadow-sm backdrop-blur-sm">
            <div class="w-14 h-14 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-2xl mr-6 shrink-0">2</div>
            <div>
              <p class="text-xl text-slate-800 font-bold">售后服务质量参差不齐</p>
              <p class="text-base text-slate-500 mt-1">维修知识<span class="text-red-500 font-bold">依赖老师傅经验</span>，接车<span class="text-red-500 font-bold">80%文档处理</span>耗时，回访覆盖率不足<span class="text-red-500 font-bold">30%</span></p>
            </div>
          </div>
          <div class="flex items-center bg-white/70 p-5 rounded-xl border border-slate-100 shadow-sm backdrop-blur-sm">
            <div class="w-14 h-14 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-2xl mr-6 shrink-0">3</div>
            <div>
              <p class="text-xl text-slate-800 font-bold">经营决策数字化缺失</p>
              <p class="text-base text-slate-500 mt-1">经营报表<span class="text-red-500 font-bold">手工制作3天</span>出不来，客户画像模糊导致<span class="text-red-500 font-bold">30%客户流失</span>，培训成本高且效果<span class="text-red-500 font-bold">难以考核</span></p>
            </div>
          </div>
        </div>
      </div>
      <div class="col-span-5 flex flex-col">
        <div class="flex items-center gap-3 mb-6">
          <span class="material-symbols-outlined text-tencent-blue text-3xl">smart_toy</span>
          <h4 class="text-2xl font-bold text-slate-800">WorkBuddy 解决方案</h4>
        </div>
        <div class="grid grid-cols-1 gap-4 flex-grow content-start">
          <div class="glass-card rounded-xl p-6 border-l-4 border-l-[#34a853]">
            <div class="flex items-center gap-3 mb-3">
              <span class="material-symbols-outlined text-green-600 text-3xl">rocket_launch</span>
              <h3 class="text-lg font-bold text-slate-800">销售效率 x3</h3>
            </div>
            <p class="text-slate-600">AI接待即时响应，智能报价<span class="text-green-600 font-bold">3分钟</span>出单，AI辅助试驾提升<span class="text-green-600 font-bold">转化率到35%</span></p>
          </div>
          <div class="glass-card rounded-xl p-6 border-l-4 border-l-[#308eef]">
            <div class="flex items-center gap-3 mb-3">
              <span class="material-symbols-outlined text-blue-500 text-3xl">build</span>
              <h3 class="text-lg font-bold text-slate-800">服务质量 100%</h3>
            </div>
            <p class="text-slate-600">AI辅助诊断维修，<span class="text-blue-500 font-bold">-95%</span>接车文档时间，自动回访<span class="text-blue-500 font-bold">100%覆盖</span></p>
          </div>
          <div class="glass-card rounded-xl p-6 border-l-4 border-l-[#9333ea]">
            <div class="flex items-center gap-3 mb-3">
              <span class="material-symbols-outlined text-purple-600 text-3xl">analytics</span>
              <h3 class="text-lg font-bold text-slate-800">经营决策 实时</h3>
            </div>
            <p class="text-slate-600">AI报表<span class="text-purple-600 font-bold">实时自动生成</span>，客户画像精准营销，<span class="text-purple-600 font-bold">-50%</span>流失预警</p>
          </div>
        </div>
      </div>
    </section>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 4: Ch02 — Product Positioning (Layout L: Product Intro)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-text-intro">
  <main class="w-full h-screen flex flex-col p-8 lg:px-14 lg:py-10 max-w-[1920px] mx-auto overflow-hidden">
    <header class="flex justify-between items-start mb-5 flex-shrink-0">
      <div>
        <div class="flex items-center gap-3 mb-1">
          <div class="w-4 h-8 bg-tencent-blue rounded-sm -skew-x-12"></div>
          <h1 class="text-3xl font-bold italic text-tencent-blue tracking-tight">WorkBuddy 产品定位</h1>
        </div>
        <h2 class="text-4xl font-extrabold text-tencent-blue mt-2">汽车门店AI经营助手</h2>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-tencent-blue/40 font-medium text-xs uppercase tracking-widest">终身学习 · 持续进化</span>
      </div>
    </header>
    <section class="grid grid-cols-1 md:grid-cols-3 gap-5 mb-5 flex-shrink-0">
      <div class="relative glass-card rounded-xl p-5 border-l-4 border-l-product-orange card-shadow overflow-hidden">
        <div class="absolute right-[-20px] top-[-10px] opacity-5 pointer-events-none">
          <svg class="w-36 h-36" fill="currentColor" viewBox="0 0 24 24"><path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-10 h-10 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-3">
            <svg class="w-5 h-5 text-tencent-blue" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
          </div>
          <h3 class="text-xl font-bold text-slate-800 mb-2 tracking-wide">AI原生</h3>
          <p class="text-slate-600 leading-relaxed text-sm">不是自动化工具，而是真正的数字员工。从客户接待、产品销售到售后管理，全程AI驱动，自主学习门店知识与流程。</p>
        </div>
      </div>
      <div class="relative glass-card rounded-xl p-5 border-l-4 border-l-business-blue card-shadow overflow-hidden">
        <div class="absolute right-[10px] top-[-10px] opacity-5 pointer-events-none">
          <svg class="w-32 h-32" fill="currentColor" viewBox="0 0 24 24"><path d="M19.14 12.94c.04-.3.06-.61.06-.94 0-.32-.02-.64-.07-.94l2.03-1.58a.49.49 0 00.12-.61l-1.92-3.32a.488.488 0 00-.59-.22l-2.39.96c-.5-.38-1.03-.7-1.62-.94L14.4 2.81a.484.484 0 00-.41-.3h-3.84a.49.49 0 00-.43.29l-.72 2.54c-.59.24-1.13.57-1.62.94l-2.39-.96a.488.488 0 00-.59.22L2.74 8.87c-.12.21-.08.47.12.61l2.03 1.58c-.05.3-.07.62-.07.94s.02.64.07.94l-2.03 1.58a.49.49 0 00-.12.61l1.92 3.32c.12.22.37.29.59.22l2.39-.96c.5.38 1.03.7 1.62.94l.72 2.54c.06.18.23.31.43.31h3.84c.2 0 .38-.12.43-.31l.72-2.54c.59-.24 1.13-.56 1.62-.94l2.39.96c.22.08.47 0 .59-.22l1.92-3.32c.12-.22.07-.47-.12-.61l-2.01-1.58zM12 15.6c-1.98 0-3.6-1.62-3.6-3.6s1.62-3.6 3.6-3.6 3.6 1.62 3.6 3.6-1.62 3.6-3.6 3.6z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-10 h-10 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-3">
            <svg class="w-5 h-5 text-business-blue" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path d="M13 10V3L4 14h7v7l9-11h-7z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
          </div>
          <h3 class="text-xl font-bold text-slate-800 mb-2 tracking-wide">场景闭环</h3>
          <p class="text-slate-600 leading-relaxed text-sm">从门店流量获客 → 销售转化 → 售后服务 → 客户运营，全链路16个核心场景AI覆盖，每个场景可量化ROI。</p>
        </div>
      </div>
      <div class="relative glass-card rounded-xl p-5 border-l-4 border-l-strategy-green card-shadow overflow-hidden">
        <div class="absolute right-[-10px] top-[10px] opacity-5 pointer-events-none">
          <svg class="w-36 h-36" fill="currentColor" viewBox="0 0 24 24"><path d="M3.5 18.49l6-6.01 4 4L22 6.92l-1.41-1.41-7.09 7.97-4-4L2 16.99z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-10 h-10 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-3">
            <svg class="w-5 h-5 text-strategy-green" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path d="M12 20V10m6 0V4M6 20v-6" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
          </div>
          <h3 class="text-xl font-bold text-slate-800 mb-2 tracking-wide">持续进化</h3>
          <p class="text-slate-600 leading-relaxed text-sm">WorkBuddy终身学习机制：每天吸收门店新数据，持续优化AI模型。用得越久越聪明，门店know-how永不流失。</p>
        </div>
      </div>
    </section>
    <section class="grid grid-cols-12 gap-8 flex-1 min-h-0">
      <div class="col-span-7 flex flex-col min-h-0">
        <div class="flex items-center gap-2 mb-3 flex-shrink-0">
          <span class="material-symbols-outlined text-product-orange text-2xl">star</span>
          <h4 class="text-xl font-bold text-slate-800">核心3句话</h4>
        </div>
        <div class="space-y-2 flex-1 flex flex-col justify-center">
          <div class="flex items-center bg-white/60 p-3 rounded-xl border border-slate-100 shadow-sm">
            <div class="w-8 h-8 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-base mr-4 shrink-0">1</div>
            <p class="text-base text-slate-700 font-medium">WorkBuddy不是信息化系统，是<span class="text-tencent-blue font-bold italic">能独立完成任务的AI数字员工</span></p>
          </div>
          <div class="flex items-center bg-white/60 p-3 rounded-xl border border-slate-100 shadow-sm">
            <div class="w-8 h-8 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-base mr-4 shrink-0">2</div>
            <p class="text-base text-slate-700 font-medium">覆盖<span class="text-tencent-blue font-bold italic">门店经营全链路</span>：获客→销售→售后→运营，16场景可量化可追踪</p>
          </div>
          <div class="flex items-center bg-white/60 p-3 rounded-xl border border-slate-100 shadow-sm">
            <div class="w-8 h-8 rounded-full bg-product-orange text-white flex items-center justify-center font-bold text-base mr-4 shrink-0">3</div>
            <p class="text-base text-slate-700 font-medium"><span class="text-tencent-blue font-bold italic">首年ROI 320%</span>，50万投入年省160万，无需更换现有系统</p>
          </div>
        </div>
      </div>
      <div class="col-span-5 flex flex-col min-h-0">
        <div class="flex items-center gap-2 mb-3 flex-shrink-0">
          <span class="material-symbols-outlined text-tencent-blue text-2xl">grid_view</span>
          <h4 class="text-xl font-bold text-slate-800">产品形态</h4>
        </div>
        <div class="grid grid-cols-2 gap-3 flex-1">
          <div class="bg-white/40 border border-white/60 rounded-xl p-4 flex flex-col items-center justify-center shadow-sm">
            <div class="w-12 h-12 rounded-full bg-blue-50 flex items-center justify-center mb-2">
              <span class="material-symbols-outlined text-tencent-blue text-2xl">chat</span>
            </div>
            <span class="text-base font-bold text-slate-700">企业微信</span>
          </div>
          <div class="bg-white/40 border border-white/60 rounded-xl p-4 flex flex-col items-center justify-center shadow-sm">
            <div class="w-12 h-12 rounded-full bg-blue-50 flex items-center justify-center mb-2">
              <span class="material-symbols-outlined text-tencent-blue text-2xl">web</span>
            </div>
            <span class="text-base font-bold text-slate-700">Web管理后台</span>
          </div>
          <div class="bg-white/40 border border-white/60 rounded-xl p-4 flex flex-col items-center justify-center shadow-sm">
            <div class="w-12 h-12 rounded-full bg-blue-50 flex items-center justify-center mb-2">
              <span class="material-symbols-outlined text-tencent-blue text-2xl">bar_chart</span>
            </div>
            <span class="text-base font-bold text-slate-700">数据看板</span>
          </div>
          <div class="bg-white/40 border border-white/60 rounded-xl p-4 flex flex-col items-center justify-center shadow-sm">
            <div class="w-12 h-12 rounded-full bg-blue-50 flex items-center justify-center mb-2">
              <span class="material-symbols-outlined text-tencent-blue text-2xl">api</span>
            </div>
            <span class="text-base font-bold text-slate-700">开放API</span>
          </div>
        </div>
      </div>
    </section>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 5: Ch03 — 4 AI Employees (two-tier: employees + metrics)
    # ============================================================
    employees = [
        ("person", "AI销售助手", "智能接待 · 快速报价 · 试驾助手 · 线索跟进", "承担40%销售工作量", "#f37142", "bg-orange-50", "text-orange-600"),
        ("support_agent", "AI售后助手", "智能接车 · 故障诊断 · 过程透明 · 主动回访", "处理80%售后文档", "#0052d9", "bg-blue-50", "text-blue-600"),
        ("store", "AI店长助手", "经营分析 · 政策解读 · 培训考核 · 门店诊断", "报表生成-95%时间", "#2ba471", "bg-green-50", "text-green-600"),
        ("chart_data", "AI运营助手", "客户画像 · 会员运营 · 流失预警 · 增购推荐", "增购率提升+25%", "#9333ea", "bg-purple-50", "text-purple-600"),
    ]
    metrics = [
        ("grid_view", "16", "核心场景", "覆盖门店经营全链路，每个场景可量化价值指标"),
        ("groups", "40%", "工作量替代", "AI销售替代40%重复劳动，让员工专注高价值转化"),
        ("description", "80%", "文档自动化", "AI售后自动处理80%文书记录，技师专注核心维修"),
        ("trending_down", "-95%", "报表提效", "经营报表从3天压缩至实时，数据驱动决策"),
    ]
    emp_html = ""
    for icon, name, tags, value, color, bg, txt_color in employees:
        emp_html += f'''
          <div class="relative glass-card rounded-2xl p-6 flex flex-col items-center text-center card-shadow overflow-hidden group cursor-default">
            <div class="absolute top-0 left-0 right-0 h-1.5 rounded-t-2xl" style="background:{color};"></div>
            <div class="w-16 h-16 rounded-2xl flex items-center justify-center mb-3 mt-2 shadow-lg {bg}" style="background:{color}15; border:2px solid {color}30;">
              <span class="material-symbols-outlined text-4xl" style="color:{color}; font-variation-settings:'FILL' 1,'wght' 400;">{icon}</span>
            </div>
            <h3 class="text-xl font-extrabold text-slate-800 mb-2 tracking-tight">{name}</h3>
            <p class="text-xs text-slate-500 leading-relaxed mb-3">{tags}</p>
            <div class="mt-auto px-4 py-1.5 rounded-full text-xs font-bold" style="background:{color}12; color:{color};">
              {value}
            </div>
          </div>
'''
    met_html = ""
    for icon, num, label, desc in metrics:
        met_html += f'''
          <div class="flex items-center gap-4 bg-white/50 rounded-xl p-3 border border-slate-100/80 hover:bg-white/80 transition-colors">
            <div class="w-12 h-12 rounded-lg bg-slate-50 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-slate-400 text-2xl">{icon}</span>
            </div>
            <div class="min-w-0">
              <div class="flex items-baseline gap-2">
                <span class="text-2xl font-black text-slate-800 tracking-tight" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">{num}</span>
                <span class="text-xs font-bold text-slate-500 uppercase tracking-wide">{label}</span>
              </div>
              <p class="text-xs text-slate-400 leading-tight mt-0.5 line-clamp-2">{desc}</p>
            </div>
          </div>
'''
    parts.append(f'''
<section class="slide" data-slide-type="content-text-industry">
  <main class="w-full h-screen flex flex-col p-8 lg:px-14 lg:py-10 max-w-[1920px] mx-auto overflow-hidden" style="background:linear-gradient(180deg,#f8faff 0%,#f2f5fc 40%,#faf8ff 100%);">
    <header class="flex justify-between items-end mb-6 flex-shrink-0">
      <div class="flex items-center gap-3">
        <div class="w-4 h-10 bg-primary rounded-sm -skew-x-12"></div>
        <div>
          <h1 class="text-4xl font-black italic text-tencent-blue tracking-tight" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">4大AI员工概览</h1>
          <p class="text-sm text-slate-500 mt-1">为广汽门店量身打造的AI数字团队</p>
        </div>
      </div>
      <div class="flex items-center gap-2 text-xs text-slate-400">
        <span class="material-symbols-outlined text-base">group</span>
        <span>4 AI Digital Employees</span>
      </div>
    </header>

    <!-- Row 1: 4 AI Employee Cards -->
    <div class="grid grid-cols-4 gap-5 flex-shrink-0 mb-5">
{emp_html}
    </div>

    <!-- Divider -->
    <div class="flex items-center gap-3 mb-4 flex-shrink-0">
      <div class="flex-1 h-px bg-slate-200"></div>
      <div class="flex items-center gap-2 px-4 py-1 rounded-full bg-white border border-slate-200 shadow-sm">
        <span class="material-symbols-outlined text-amber-500 text-lg">trending_up</span>
        <span class="text-xs font-bold text-slate-500 uppercase tracking-widest">核心价值量化</span>
      </div>
      <div class="flex-1 h-px bg-slate-200"></div>
    </div>

    <!-- Row 2: 4 Metric Cards -->
    <div class="grid grid-cols-4 gap-4 flex-1">
{met_html}
    </div>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 6: Ch04 — Why AI Employee + One-day Workflow (Layout G: Timeline)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-timeline">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="mb-4 flex-shrink-0">
      <div class="flex items-center gap-3 mb-2">
        <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
        <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">为什么叫AI员工？</h1>
      </div>
      <p class="text-lg text-on-surface-variant">不只是工具，是真正能独立完成工作的数字员工 · 一日工作流演示</p>
    </header>
    <!-- 3 Key differentiators -->
    <div class="grid grid-cols-3 gap-6 mb-6 flex-shrink-0">
      <div class="glass-card rounded-xl p-5 text-center">
        <span class="material-symbols-outlined text-product-orange text-4xl mb-2">psychology</span>
        <h3 class="text-lg font-bold text-slate-800">自主决策</h3>
        <p class="text-sm text-slate-500 mt-1">不需人工下达指令<br/>AI自主判断和处理任务</p>
      </div>
      <div class="glass-card rounded-xl p-5 text-center">
        <span class="material-symbols-outlined text-business-blue text-4xl mb-2">schedule</span>
        <h3 class="text-lg font-bold text-slate-800">持续在岗</h3>
        <p class="text-sm text-slate-500 mt-1">7x24小时不间断<br/>永远在线，从不疲倦</p>
      </div>
      <div class="glass-card rounded-xl p-5 text-center">
        <span class="material-symbols-outlined text-strategy-green text-4xl mb-2">trending_up</span>
        <h3 class="text-lg font-bold text-slate-800">持续学习</h3>
        <p class="text-sm text-slate-500 mt-1">每天吸收门店新数据<br/>用得越久越聪明</p>
      </div>
    </div>
    <!-- Timeline -->
    <div class="flex-grow flex items-center relative w-full">
      <div class="timeline-line"></div>
      <div class="flex justify-between w-full relative z-10">
        <div class="relative flex flex-col items-center" style="width:10%;">
          <div class="absolute bottom-28 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">08:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">AI销售自动整理</p>
            <p class="text-xs text-on-surface-variant">当天预约客户清单</p>
            <p class="text-xs text-on-surface-variant">分配接待优先级</p>
          </div>
          <div class="timeline-connect-up" style="height:60px;"></div>
          <div class="timeline-dot"></div>
        </div>
        <div class="relative flex flex-col items-center" style="width:12%;">
          <div class="timeline-dot"></div>
          <div class="timeline-connect-down" style="height:100px;"></div>
          <div class="absolute top-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">10:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">AI售后自动回访</p>
            <p class="text-xs text-on-surface-variant">昨日维修客户</p>
            <p class="text-xs text-on-surface-variant">满意度收集+问题跟踪</p>
          </div>
        </div>
        <div class="relative flex flex-col items-center" style="width:12%;">
          <div class="absolute bottom-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">12:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">经营日报自动生成</p>
            <p class="text-xs text-on-surface-variant">昨日营收/客流/转化</p>
            <p class="text-xs text-on-surface-variant">推送给店长手机</p>
          </div>
          <div class="timeline-connect-up" style="height:40px;"></div>
          <div class="timeline-dot"></div>
        </div>
        <div class="relative flex flex-col items-center" style="width:14%;">
          <div class="timeline-dot"></div>
          <div class="timeline-connect-down" style="height:80px;"></div>
          <div class="absolute top-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">14:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">AI主动营销触发</p>
            <p class="text-xs text-on-surface-variant">高意向客户识别</p>
            <p class="text-xs text-on-surface-variant">个性化增购/换购推荐</p>
          </div>
        </div>
        <div class="relative flex flex-col items-center" style="width:12%;">
          <div class="absolute bottom-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">16:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">AI培训自动推送</p>
            <p class="text-xs text-on-surface-variant">新产品知识学习</p>
            <p class="text-xs text-on-surface-variant">在线考核+反馈</p>
          </div>
          <div class="timeline-connect-up" style="height:60px;"></div>
          <div class="timeline-dot"></div>
        </div>
        <div class="relative flex flex-col items-center" style="width:14%;">
          <div class="timeline-dot"></div>
          <div class="timeline-connect-down" style="height:100px;"></div>
          <div class="absolute top-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">18:00</h3>
            <p class="text-sm text-on-surface-variant mt-1">客户流失预测</p>
            <p class="text-xs text-on-surface-variant">30天后可能流失客户</p>
            <p class="text-xs text-on-surface-variant">自动生成挽回方案</p>
          </div>
        </div>
        <div class="relative flex flex-col items-center" style="width:16%;">
          <div class="absolute bottom-24 w-48 text-center">
            <h3 class="text-lg font-bold text-primary">全时段</h3>
            <p class="text-sm text-on-surface-variant mt-1">AI在线客服 7x24</p>
            <p class="text-xs text-on-surface-variant">客户问题即时响应</p>
            <p class="text-xs text-on-surface-variant">无需排队等待</p>
          </div>
          <div class="timeline-connect-up" style="height:40px;"></div>
          <div class="timeline-dot"></div>
        </div>
      </div>
    </div>
    <div class="mt-6 flex-shrink-0 text-center">
      <p class="text-primary font-medium text-lg">4个AI员工各司其职，24小时轮替协作，真正实现门店无人值守时，AI仍在工作</p>
    </div>
  </main>
</section>
''')

    # ============================================================
    # SLIDES 7-10: Ch05 — 4 Scenario Case Studies (Layout F)
    # ============================================================
    # --- Case 1: AI Sales ---
    parts.append(r'''
<section class="slide" data-slide-type="content-case">
  <main class="w-full h-screen max-w-[1920px] aspect-[16/9] flex flex-col p-8 relative overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="flex justify-between items-start mb-4">
      <div class="flex items-center gap-3">
        <div class="w-6 h-8 bg-primary parallelogram"></div>
        <h1 class="text-4xl font-black italic text-primary" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">AI智能销售</h1>
      </div>
      <span class="text-primary/40 text-sm font-bold">场景 01-04</span>
    </header>
    <div class="grid grid-cols-12 gap-4 mb-3 flex-shrink-0">
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-left flex flex-col justify-between">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-primary">group</span>
          <h2 class="text-base font-bold text-on-surface">典型需求</h2>
        </div>
        <div class="flex gap-2 h-full">
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">person_search</span>
            <span class="text-xs font-medium text-on-surface">客户接待</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">receipt_long</span>
            <span class="text-xs font-medium text-on-surface">智能报价</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">directions_car</span>
            <span class="text-xs font-medium text-on-surface">试驾助手</span>
          </div>
        </div>
      </section>
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-orange">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-[#ff6b35]">error</span>
          <h2 class="text-base font-bold text-on-surface">核心痛点</h2>
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">schedule</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">接待效率低</h3><p class="text-on-surface-variant text-xs leading-tight">忙时客户排队30分钟+，周末高峰人力严重不足，客户体验差</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">calculate</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">报价出单慢</h3><p class="text-on-surface-variant text-xs leading-tight">选配计算复杂，30分钟/单，金融方案需翻查多系统，出错率高</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">trending_down</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">试驾转化低</h3><p class="text-on-surface-variant text-xs leading-tight">试驾率仅15%，缺乏个性化推荐，客户对比竞品时顾问应对不足</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">person_off</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">线索流失多</h3><p class="text-on-surface-variant text-xs leading-tight">60%线索未有效跟进，跟进周期长达7天，客户已购买竞品</p></div>
          </div>
        </div>
      </section>
    </div>
    <div class="grid grid-cols-12 gap-4 flex-1 min-h-0 mb-3 overflow-hidden">
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-left relative">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-primary">desktop_windows</span>
          <h2 class="text-base font-bold text-on-surface">WorkBuddy 核心解法</h2>
        </div>
        <div class="flex items-center justify-center gap-6">
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">chat</span>
            </div>
            <p class="font-bold text-on-surface text-sm">企业微信</p>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-primary to-secondary rounded-2xl blur opacity-25"></div>
            <div class="relative w-40 py-4 bg-primary-container rounded-2xl flex flex-col items-center justify-center text-on-primary shadow-xl">
              <p class="font-headline italic text-base mb-0">WorkBuddy AI</p>
              <div class="h-px w-12 bg-white/30 my-2"></div>
              <p class="text-xs text-center px-4 text-white/90">智能理解客户需求<br/>实时调用报价引擎<br/>自动生成试驾建议</p>
            </div>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">database</span>
            </div>
            <p class="font-bold text-on-surface text-sm">知识库+CRM</p>
          </div>
        </div>
        <div class="flex justify-center gap-4 mt-3">
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">AI接待·即时响应</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">30分钟→3分钟报价</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">试驾转化15%→35%</span>
        </div>
      </section>
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-green flex flex-col">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-[#34a853]">trending_up</span>
          <h2 class="text-base font-bold text-on-surface">业务效果</h2>
        </div>
        <div class="flex flex-col gap-3 justify-center flex-grow">
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">接待效率</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">x3</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">报价出单</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">-90%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">试驾转化</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">+133%</span>
          </div>
        </div>
      </section>
    </div>
    <footer class="glass-card rounded-xl px-6 py-3 flex justify-between items-center mt-auto">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-primary fill-icon text-sm">verified_user</span>
        <span class="text-xs font-bold text-on-surface-variant">AI销售助理——承担40%销售工作量</span>
      </div>
      <div class="flex gap-3">
        <span class="text-xs bg-product-orange/10 text-product-orange px-3 py-1 rounded-full">★ 超级场景</span>
      </div>
    </footer>
  </main>
</section>
''')

    # --- Case 2: AI Service ---
    parts.append(r'''
<section class="slide" data-slide-type="content-case">
  <main class="w-full h-screen max-w-[1920px] aspect-[16/9] flex flex-col p-8 relative overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="flex justify-between items-start mb-4">
      <div class="flex items-center gap-3">
        <div class="w-6 h-8 bg-primary parallelogram"></div>
        <h1 class="text-4xl font-black italic text-primary" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">AI客户服务</h1>
      </div>
      <span class="text-primary/40 text-sm font-bold">场景 05-08</span>
    </header>
    <div class="grid grid-cols-12 gap-4 mb-3 flex-shrink-0">
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-left flex flex-col justify-between">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-primary">group</span>
          <h2 class="text-base font-bold text-on-surface">典型需求</h2>
        </div>
        <div class="flex gap-2 h-full">
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">car_repair</span>
            <span class="text-xs font-medium text-on-surface">智能接车</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">biotech</span>
            <span class="text-xs font-medium text-on-surface">故障诊断</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">phone_in_talk</span>
            <span class="text-xs font-medium text-on-surface">主动回访</span>
          </div>
        </div>
      </section>
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-orange">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-[#ff6b35]">error</span>
          <h2 class="text-base font-bold text-on-surface">核心痛点</h2>
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">description</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">接车耗时长</h3><p class="text-on-surface-variant text-xs leading-tight">80%时间花在临检单、环检单等文档处理，服务质量无法保证</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">psychology</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">诊断依赖经验</h3><p class="text-on-surface-variant text-xs leading-tight">复杂故障依赖老师傅，知识传承断层，新人上手慢至少要3个月</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">visibility_off</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">维修过程不透明</h3><p class="text-on-surface-variant text-xs leading-tight">客户担心乱收费，信任度低，投诉率高</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">call_missed</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">回访覆盖率低</h3><p class="text-on-surface-variant text-xs leading-tight">回访覆盖率不足30%，客户满意度靠运气，流失率逐年上升</p></div>
          </div>
        </div>
      </section>
    </div>
    <div class="grid grid-cols-12 gap-4 flex-1 min-h-0 mb-3 overflow-hidden">
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-left relative">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-primary">desktop_windows</span>
          <h2 class="text-base font-bold text-on-surface">WorkBuddy 核心解法</h2>
        </div>
        <div class="flex items-center justify-center gap-6">
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">description</span>
            </div>
            <p class="font-bold text-on-surface text-sm">工单录入</p>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-primary to-secondary rounded-2xl blur opacity-25"></div>
            <div class="relative w-40 py-4 bg-primary-container rounded-2xl flex flex-col items-center justify-center text-on-primary shadow-xl">
              <p class="font-headline italic text-base mb-0">WorkBuddy AI</p>
              <div class="h-px w-12 bg-white/30 my-2"></div>
              <p class="text-xs text-center px-4 text-white/90">自动生成接车单据<br/>智能诊断辅助<br/>维修全程透明推送</p>
            </div>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">menu_book</span>
            </div>
            <p class="font-bold text-on-surface text-sm">维修知识库</p>
          </div>
        </div>
        <div class="flex justify-center gap-4 mt-3">
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">文档处理-95%</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">AI辅助诊断准确率92%</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">回访100%覆盖</span>
        </div>
      </section>
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-green flex flex-col">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-[#34a853]">trending_up</span>
          <h2 class="text-base font-bold text-on-surface">业务效果</h2>
        </div>
        <div class="flex flex-col gap-3 justify-center flex-grow">
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">文档处理</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">-95%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">客户满意度</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">+40%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">回访覆盖</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">100%</span>
          </div>
        </div>
      </section>
    </div>
    <footer class="glass-card rounded-xl px-6 py-3 flex justify-between items-center mt-auto">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-primary fill-icon text-sm">verified_user</span>
        <span class="text-xs font-bold text-on-surface-variant">AI售后助理——80%文档自动化处理后，技师专注诊断</span>
      </div>
      <div class="flex gap-3">
        <span class="text-xs bg-product-orange/10 text-product-orange px-3 py-1 rounded-full">★ 超级场景</span>
      </div>
    </footer>
  </main>
</section>
''')

    # --- Case 3: AI Manager ---
    parts.append(r'''
<section class="slide" data-slide-type="content-case">
  <main class="w-full h-screen max-w-[1920px] aspect-[16/9] flex flex-col p-8 relative overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="flex justify-between items-start mb-4">
      <div class="flex items-center gap-3">
        <div class="w-6 h-8 bg-primary parallelogram"></div>
        <h1 class="text-4xl font-black italic text-primary" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">AI门店管理</h1>
      </div>
      <span class="text-primary/40 text-sm font-bold">场景 09-12</span>
    </header>
    <div class="grid grid-cols-12 gap-4 mb-3 flex-shrink-0">
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-left flex flex-col justify-between">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-primary">group</span>
          <h2 class="text-base font-bold text-on-surface">典型需求</h2>
        </div>
        <div class="flex gap-2 h-full">
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">monitoring</span>
            <span class="text-xs font-medium text-on-surface">经营分析</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">gavel</span>
            <span class="text-xs font-medium text-on-surface">政策解读</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">school</span>
            <span class="text-xs font-medium text-on-surface">培训考核</span>
          </div>
        </div>
      </section>
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-orange">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-[#ff6b35]">error</span>
          <h2 class="text-base font-bold text-on-surface">核心痛点</h2>
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">summarize</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">报表靠手工</h3><p class="text-on-surface-variant text-xs leading-tight">经营月报/日报手工3天，数据延迟、错误多，店长忙于做表而非经营</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">policy</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">政策变化快</h3><p class="text-on-surface-variant text-xs leading-tight">厂家商务政策频繁调整，销售理解不一致，导致返利损失</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">person_raise_hand</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">培训效果差</h3><p class="text-on-surface-variant text-xs leading-tight">集中培训成本高、占用工作时间，培训效果无法量化评估</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">health_and_safety</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">问题发现慢</h3><p class="text-on-surface-variant text-xs leading-tight">门店问题靠店长巡视发现，问题积压，最终影响客户体验和业绩</p></div>
          </div>
        </div>
      </section>
    </div>
    <div class="grid grid-cols-12 gap-4 flex-1 min-h-0 mb-3 overflow-hidden">
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-left relative">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-primary">desktop_windows</span>
          <h2 class="text-base font-bold text-on-surface">WorkBuddy 核心解法</h2>
        </div>
        <div class="flex items-center justify-center gap-6">
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">monitoring</span>
            </div>
            <p class="font-bold text-on-surface text-sm">业务系统</p>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-primary to-secondary rounded-2xl blur opacity-25"></div>
            <div class="relative w-40 py-4 bg-primary-container rounded-2xl flex flex-col items-center justify-center text-on-primary shadow-xl">
              <p class="font-headline italic text-base mb-0">WorkBuddy AI</p>
              <div class="h-px w-12 bg-white/30 my-2"></div>
              <p class="text-xs text-center px-4 text-white/90">实时报表自动生成<br/>政策智能解读<br/>培训内容个性化推送</p>
            </div>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">phone_android</span>
            </div>
            <p class="font-bold text-on-surface text-sm">店长手机</p>
          </div>
        </div>
        <div class="flex justify-center gap-4 mt-3">
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">报表3天→实时</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">政策解读100%准确</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">培训考核闭环</span>
        </div>
      </section>
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-green flex flex-col">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-[#34a853]">trending_up</span>
          <h2 class="text-base font-bold text-on-surface">业务效果</h2>
        </div>
        <div class="flex flex-col gap-3 justify-center flex-grow">
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">报表时间</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">-95%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">返利利用</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">+25%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">培训效率</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">x5</span>
          </div>
        </div>
      </section>
    </div>
    <footer class="glass-card rounded-xl px-6 py-3 flex justify-between items-center mt-auto">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-primary fill-icon text-sm">verified_user</span>
        <span class="text-xs font-bold text-on-surface-variant">AI店长助理——让店长从做表回归经营</span>
      </div>
    </footer>
  </main>
</section>
''')

    # --- Case 4: AI Operations ---
    parts.append(r'''
<section class="slide" data-slide-type="content-case">
  <main class="w-full h-screen max-w-[1920px] aspect-[16/9] flex flex-col p-8 relative overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="flex justify-between items-start mb-4">
      <div class="flex items-center gap-3">
        <div class="w-6 h-8 bg-primary parallelogram"></div>
        <h1 class="text-4xl font-black italic text-primary" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">AI数据运营</h1>
      </div>
      <span class="text-primary/40 text-sm font-bold">场景 13-16</span>
    </header>
    <div class="grid grid-cols-12 gap-4 mb-3 flex-shrink-0">
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-left flex flex-col justify-between">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-primary">group</span>
          <h2 class="text-base font-bold text-on-surface">典型需求</h2>
        </div>
        <div class="flex gap-2 h-full">
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">person</span>
            <span class="text-xs font-medium text-on-surface">客户画像</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">card_membership</span>
            <span class="text-xs font-medium text-on-surface">会员运营</span>
          </div>
          <div class="flex-1 bg-white/50 rounded-lg flex flex-col items-center justify-center p-2 border border-white/40">
            <span class="material-symbols-outlined text-primary text-xl mb-1">trending_down</span>
            <span class="text-xs font-medium text-on-surface">流失预警</span>
          </div>
        </div>
      </section>
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-orange">
        <div class="flex items-center gap-2 mb-2">
          <span class="material-symbols-outlined text-[#ff6b35]">error</span>
          <h2 class="text-base font-bold text-on-surface">核心痛点</h2>
        </div>
        <div class="grid grid-cols-2 gap-3">
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">blur_on</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">客户看不清</h3><p class="text-on-surface-variant text-xs leading-tight">客户画像碎片化，无法精准识别需求，营销活动ROI低</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">person_off</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">流失率30%</h3><p class="text-on-surface-variant text-xs leading-tight">30%保有客户年流失，保客营销无法开展，售后回厂率持续下降</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">loyalty</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">会员运营弱</h3><p class="text-on-surface-variant text-xs leading-tight">会员权益感知弱，活跃度低，积分体系形同虚设</p></div>
          </div>
          <div class="flex gap-2 bg-white/80 p-3 rounded-xl border border-white/40">
            <div class="w-10 h-10 rounded-full bg-orange-100 flex items-center justify-center shrink-0">
              <span class="material-symbols-outlined text-orange-500 text-xl">shopping_cart</span>
            </div>
            <div><h3 class="font-bold text-on-surface text-sm">增购转化低</h3><p class="text-on-surface-variant text-xs leading-tight">高意向客户识别靠经验，增购推荐时机和话术非标，转介绍率个位数</p></div>
          </div>
        </div>
      </section>
    </div>
    <div class="grid grid-cols-12 gap-4 flex-1 min-h-0 mb-3 overflow-hidden">
      <section class="col-span-8 glass-card rounded-xl p-4 section-accent-left relative">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-primary">desktop_windows</span>
          <h2 class="text-base font-bold text-on-surface">WorkBuddy 核心解法</h2>
        </div>
        <div class="flex items-center justify-center gap-6">
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">storage</span>
            </div>
            <p class="font-bold text-on-surface text-sm">数据中台</p>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="relative group">
            <div class="absolute -inset-1 bg-gradient-to-r from-primary to-secondary rounded-2xl blur opacity-25"></div>
            <div class="relative w-40 py-4 bg-primary-container rounded-2xl flex flex-col items-center justify-center text-on-primary shadow-xl">
              <p class="font-headline italic text-base mb-0">WorkBuddy AI</p>
              <div class="h-px w-12 bg-white/30 my-2"></div>
              <p class="text-xs text-center px-4 text-white/90">360°客户画像<br/>30天流失预测<br/>个性化增购推荐</p>
            </div>
          </div>
          <span class="material-symbols-outlined text-primary opacity-60">arrow_forward</span>
          <div class="flex flex-col items-center gap-3">
            <div class="w-16 h-16 bg-white/60 rounded-2xl flex items-center justify-center shadow-sm border border-primary/20">
              <span class="material-symbols-outlined text-primary text-5xl">campaign</span>
            </div>
            <p class="font-bold text-on-surface text-sm">自动营销引擎</p>
          </div>
        </div>
        <div class="flex justify-center gap-4 mt-3">
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">画像360°无死角</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">流失预警提前30天</span>
          <span class="text-xs bg-primary/10 text-primary px-3 py-1 rounded-full">增购率+25%</span>
        </div>
      </section>
      <section class="col-span-4 glass-card rounded-xl p-4 section-accent-green flex flex-col">
        <div class="flex items-center gap-2 mb-3">
          <span class="material-symbols-outlined text-[#34a853]">trending_up</span>
          <h2 class="text-base font-bold text-on-surface">业务效果</h2>
        </div>
        <div class="flex flex-col gap-3 justify-center flex-grow">
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">流失率</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">-50%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">增购率</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">+25%</span>
          </div>
          <div class="bg-white/80 p-3 rounded-xl border border-white/40 flex justify-between items-center">
            <span class="text-sm text-on-surface-variant">营销ROI</span>
            <span class="text-2xl font-black italic" style="color:#34a853;">+50%</span>
          </div>
        </div>
      </section>
    </div>
    <footer class="glass-card rounded-xl px-6 py-3 flex justify-between items-center mt-auto">
      <div class="flex items-center gap-4">
        <span class="material-symbols-outlined text-primary fill-icon text-sm">verified_user</span>
        <span class="text-xs font-bold text-on-surface-variant">AI运营助理——从撒网式营销到手术刀式精准触达</span>
      </div>
      <div class="flex gap-3">
        <span class="text-xs bg-product-orange/10 text-product-orange px-3 py-1 rounded-full">★ 超级场景</span>
      </div>
    </footer>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 11: Ch05 — 16 Scenarios Panorama (Layout K: Industry Grid)
    # ============================================================
    sixteen_scenes = [
        ("person_search", "AI客户接待", "智能识别客户意向分级，忙时自动排队分流"),
        ("receipt_long", "AI智能报价", "3分钟生成精准报价+金融方案"),
        ("directions_car", "AI试驾助手", "个性化试驾路书+竞品对比话术"),
        ("contact_phone", "AI线索跟进", "智能分级+自动触达+实时提醒"),
        ("car_repair", "AI智能接车", "AI自动生成临检单/环检单，效率提升20倍"),
        ("biotech", "AI故障诊断", "基于维修知识库辅助技师诊断"),
        ("visibility", "AI维修透明", "实时推送维修进度+图文说明"),
        ("phone_in_talk", "AI主动回访", "100%覆盖+自动生成回访报告"),
        ("monitoring", "AI经营分析", "日报/周报/月报实时生成"),
        ("gavel", "AI政策解读", "商务政策智能解析+返利计算"),
        ("school", "AI培训考核", "个性化学习路径+在线考核"),
        ("health_and_safety", "AI门店诊断", "自动巡检门店运营指标"),
        ("person", "AI客户画像", "360\u00b0画像+需求预测"),
        ("card_membership", "AI会员运营", "会员全生命周期自动管理"),
        ("trending_down", "AI流失预警", "30天预测+自动挽回方案"),
        ("shopping_cart", "AI增购推荐", "个性化增购/换购/转介绍推荐"),
    ]
    scenes_html = ""
    for icon, title, desc in sixteen_scenes:
        scenes_html += f'''
          <article class="glass-card-hover rounded-xl p-4 flex flex-col">
            <div class="flex items-center gap-3 mb-2">
              <div class="industry-icon-bg w-10 h-10 rounded-full flex items-center justify-center shadow-lg shadow-primary/20 shrink-0">
                <span class="material-symbols-outlined text-white text-xl">{icon}</span>
              </div>
              <h2 class="text-sm font-bold text-on-surface">{title}</h2>
            </div>
            <p class="text-xs text-on-surface-variant leading-relaxed">{desc}</p>
          </article>
'''
    parts.append(f'''
<section class="slide" data-slide-type="content-text-industry">
  <main class="aspect-16-9 w-full flex flex-col px-margin-desktop py-4 relative overflow-hidden" style="padding-left:4%;padding-right:4%;">
    <div class="absolute -top-[20%] -right-[10%] w-[60%] h-[60%] bg-primary-container/5 blur-[120px] rounded-full pointer-events-none"></div>
    <div class="absolute -bottom-[20%] -left-[10%] w-[50%] h-[50%] bg-secondary-container/5 blur-[100px] rounded-full pointer-events-none"></div>
    <header class="flex justify-between items-end w-full mb-6 z-10">
      <div class="flex items-center gap-4">
        <div class="w-12 h-12 bg-primary-container flex items-center justify-center transform -skew-x-12">
          <span class="material-symbols-outlined text-white text-3xl skew-x-12" style="font-variation-settings:'FILL' 1;">apps</span>
        </div>
        <h1 class="text-4xl font-black italic header-gradient-text tracking-tight" style="font-family:'Hanken Grotesk','Noto Sans SC',sans-serif;">16大业务场景全景图</h1>
      </div>
      <div class="text-right">
        <p class="text-on-surface-variant text-base">4大AI员工 x 4个核心场景 = 16个落地场景</p>
      </div>
    </header>
    <div class="grid grid-cols-4 grid-rows-4 gap-4 flex-grow z-10 pb-6">
{scenes_html}
    </div>
    <footer class="mt-auto pt-3 border-t border-outline-variant/20 flex justify-between items-center z-10">
      <span class="text-xs text-outline uppercase tracking-widest" style="font-family:'Geist',sans-serif;">16 Landing Scenarios</span>
      <div class="flex items-center gap-2">
        <span class="text-xs text-outline" style="font-family:'Geist',sans-serif;">全链路覆盖</span>
        <div class="w-1 h-1 bg-outline rounded-full"></div>
        <span class="text-xs text-outline" style="font-family:'Geist',sans-serif;">可量化ROI</span>
      </div>
    </footer>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 12: Ch06 — Priority Matrix (2x2 Matrix: Value vs Difficulty)
    # ============================================================
    quad_scenes = {
        "quick_win": [
            ("star", "★★★★★ 智能接待+报价", "获客效率", "接待效率x3 · 报价-90%", ["7×24在线接待与报价", "一键生成金融/保险方案", "试驾邀约自动分发到店"]),
            ("star", "★★★★★ 经营日报自动化", "管理效率", "报表-95% · 决策实时化", ["DMS/CRM/ERP自动取数", "经营日报一键生成推送", "异常指标智能高亮提醒"]),
        ],
        "strategic": [
            ("star", "★★★★★ 流失预警+挽回", "客户经营", "流失-50% · 增购+25%", ["360°客户画像+30天预警", "流失原因分析与分群", "精准挽回话术+权益"]),
            ("star", "★★★★★ 维修过程透明", "客户体验", "投诉-45% · 回厂+30%", ["维修进度实时推送", "工时/费用透明可查", "客户评价闭环处理"]),
            ("auto_awesome", "★★★★ 智能接车诊断", "售后效率", "文档-95% · 技工+40%", ["语音接车信息录入", "AI辅助故障诊断", "维修方案智能推荐"]),
        ],
        "opportunity": [
            ("auto_awesome", "★★★★ 客户画像+增购", "增值变现", "转化+25% · 单车产值+18%", ["全渠道画像+增购识别", "个性化产品方案推荐", "触达时机与渠道优化"]),
            ("auto_awesome", "★★★★ 线索智能跟进", "销售转化", "转化+50% · 7天→1天", ["多渠道线索统一接入", "AI话术自动生成", "最佳联系时机提醒"]),
        ],
        "defer": [
            ("auto_awesome", "★★★★ AI培训考核", "人员管理", "效率x5 · 周期-60%", ["岗位知识图谱推送", "AI出题自动考核", "培训进度可视化追踪"]),
        ],
    }
    def make_quad_bubble(icon, title, cat, value, bullets, color):
        li_html = "\n".join(f'<li class="flex items-start gap-1.5 leading-snug"><span class="text-[10px] mt-0.5 shrink-0" style="color:{color};">&#8226;</span><span class="flex-1">{b}</span></li>' for b in bullets)
        return f'''
          <div class="flex items-stretch gap-0 px-3 py-2.5 glass-card-hover rounded-lg">
            <!-- 左侧：标题/分类/核心指标 — 占45%宽度 -->
            <div style="flex:0 0 45%;" class="flex flex-col justify-center pr-3">
              <div class="flex items-center gap-1.5 mb-1">
                <span class="material-symbols-outlined text-base shrink-0" style="color:{color};">{icon}</span>
                <p class="text-xs font-bold text-on-surface leading-tight">{title}</p>
              </div>
              <div class="flex items-center gap-2">
                <span class="text-[10px] font-bold px-1.5 py-0.5 rounded shrink-0" style="background:{color}15;color:{color};">{cat}</span>
                <span class="text-[10px] font-medium text-on-surface-variant">{value}</span>
              </div>
            </div>
            <!-- 右侧：明细要点 — 占55%宽度 -->
            <div style="flex:0 0 55%;" class="border-l border-outline-variant/15 pl-3 flex items-center">
              <ul class="text-[10px] text-on-surface-variant/80 space-y-1 w-full">
{li_html}
              </ul>
            </div>
          </div>'''

    qw = "".join(make_quad_bubble(i, t, c, v, b, "#f37142") for i,t,c,v,b in quad_scenes["quick_win"])
    qs = "".join(make_quad_bubble(i, t, c, v, b, "#f37142" if "\u2605\u2605\u2605\u2605\u2605" in t else "#308eef") for i,t,c,v,b in quad_scenes["strategic"])
    qo = "".join(make_quad_bubble(i, t, c, v, b, "#308eef") for i,t,c,v,b in quad_scenes["opportunity"])
    qd = "".join(make_quad_bubble(i, t, c, v, b, "#308eef") for i,t,c,v,b in quad_scenes["defer"])

    parts.append(f'''
<section class="slide" data-slide-type="content-matrix">
  <main class="w-full flex flex-col px-margin-desktop py-4 relative overflow-hidden" style="padding-left:5%;padding-right:5%;height:100vh;">
    <div class="absolute -top-[20%] -right-[10%] w-[60%] h-[60%] bg-primary-container/5 blur-[120px] rounded-full pointer-events-none"></div>
    <div class="absolute -bottom-[20%] -left-[10%] w-[50%] h-[50%] bg-secondary-container/5 blur-[100px] rounded-full pointer-events-none"></div>

    <header class="flex justify-between items-end w-full mb-2 z-10 flex-shrink-0">
      <div>
        <div class="flex items-center gap-3 mb-1">
          <div class="w-4 h-10 bg-[#f37142] rounded-sm -skew-x-12"></div>
          <h1 class="text-3xl font-black italic text-on-surface tracking-tight">场景优先级矩阵</h1>
        </div>
        <p class="text-sm text-on-surface-variant">从16场景到优先投入 — 业务价值 x 实施难度 二维评估</p>
      </div>
      <div class="text-right flex items-center gap-4">
        <div class="text-xs text-on-surface-variant"><span class="inline-block w-3 h-3 rounded-sm mr-1" style="background:#f37142;"></span>超级场景</div>
        <div class="text-xs text-on-surface-variant"><span class="inline-block w-3 h-3 rounded-sm mr-1" style="background:#308eef;"></span>高优场景</div>
      </div>
    </header>

    <!-- Matrix Area -->
    <div class="flex-1 flex z-10 min-h-0">
      <div class="flex-1 flex flex-col">
        <div class="flex-1 flex min-h-0">
          <!-- Y-axis labels -->
          <div class="w-10 flex flex-col justify-between items-center py-1 shrink-0">
            <div class="flex flex-col items-center gap-1">
              <span class="text-[10px] text-outline">&#x25B2;</span>
              <span class="vertical-text text-[11px] text-outline tracking-widest">实施难度 低</span>
            </div>
            <div class="flex flex-col items-center gap-1">
              <span class="vertical-text text-[11px] text-outline tracking-widest">实施难度 高</span>
              <span class="text-[10px] text-outline">&#x25BC;</span>
            </div>
          </div>
          <!-- Matrix Grid -->
          <div class="flex-1 grid grid-cols-2 grid-rows-2 gap-0 rounded-xl overflow-hidden border border-outline-variant/20 shadow-sm min-h-0">
            <!-- Q1: Top-Left = 低价值 + 低难度 = Near-term -->
            <div class="bg-[#f0f6fe] border-b border-r border-outline-variant/10 p-2 flex flex-col">
              <div class="flex items-center gap-2 mb-2">
                <span class="material-symbols-outlined text-lg" style="color:#308eef;">trending_up</span>
                <span class="text-sm font-black" style="color:#308eef;">择机实施</span>
                <span class="text-xs text-outline/60 pl-2 border-l border-outline-variant/20 ml-1">Near-term</span>
              </div>
              <div class="flex-1 flex flex-col justify-center gap-2">
                {qo}
              </div>
            </div>
            <!-- Q2: Top-Right = 高价值 + 低难度 = Quick Wins ★★★★★ -->
            <div class="bg-[#fef5f1] border-b border-outline-variant/10 p-2 flex flex-col">
              <div class="flex items-center gap-2 mb-2">
                <span class="material-symbols-outlined text-lg" style="color:#f37142;">bolt</span>
                <span class="text-sm font-black" style="color:#f37142;">优先投入</span>
                <span class="text-xs text-outline/60 pl-2 border-l border-outline-variant/20 ml-1">Quick Win</span>
              </div>
              <div class="flex-1 flex flex-col justify-center gap-2">
                {qw}
              </div>
            </div>
            <!-- Q3: Bottom-Left = 低价值 + 高难度 = Defer -->
            <div class="bg-[#f8f9fb] border-r border-outline-variant/10 p-2 flex flex-col">
              <div class="flex items-center gap-2 mb-2">
                <span class="material-symbols-outlined text-lg text-outline">schedule</span>
                <span class="text-sm font-black text-outline">后续推进</span>
                <span class="text-xs text-outline/60 pl-2 border-l border-outline-variant/20 ml-1">Later</span>
              </div>
              <div class="flex-1 flex flex-col justify-center gap-2">
                {qd}
              </div>
            </div>
            <!-- Q4: Bottom-Right = 高价值 + 高难度 = Strategic ★★★★★ -->
            <div class="bg-[#fff8f5] p-2 flex flex-col">
              <div class="flex items-center gap-2 mb-2">
                <span class="material-symbols-outlined text-lg" style="color:#f37142;">rocket_launch</span>
                <span class="text-sm font-black" style="color:#f37142;">战略布局</span>
                <span class="text-xs text-outline/60 pl-2 border-l border-outline-variant/20 ml-1">Strategic</span>
              </div>
              <div class="flex-1 flex flex-col justify-center gap-2">
                {qs}
              </div>
            </div>
          </div>
        </div>
        <!-- X-axis labels -->
        <div class="flex h-6">
          <div class="w-10"></div>
          <div class="flex-1 flex">
            <div class="flex-1 flex items-center justify-start pl-2"><span class="text-[10px] text-outline tracking-wider uppercase">&#x25C0; 业务价值 低</span></div>
            <div class="flex-1 flex items-center justify-end pr-2"><span class="text-[10px] text-outline tracking-wider uppercase">业务价值 高 &#x25B6;</span></div>
          </div>
        </div>
      </div>
    </div>

  </main>
</section>
''')

    # ============================================================
    # SLIDE 13: Ch07 — Architecture (Layout I)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-architecture">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden">
    <header class="mb-6 flex-shrink-0">
      <div class="flex items-center gap-3 mb-2">
        <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
        <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">产品技术架构</h1>
      </div>
      <p class="text-lg text-on-surface-variant">从业务系统到AI智能体，四层架构支撑16大业务场景</p>
    </header>
    <div class="flex-1 flex gap-2 min-h-0">
      <!-- Left Labels -->
      <div class="w-16 flex flex-col gap-2 shrink-0">
        <div class="flex-[2] bg-blue-50 border border-blue-200 rounded flex items-center justify-center">
          <span class="vertical-text text-primary font-bold text-sm">业务系统</span>
        </div>
        <div class="flex-[1.5] bg-blue-50 border border-blue-200 rounded flex items-center justify-center">
          <span class="vertical-text text-primary font-bold text-sm">AI平台</span>
        </div>
        <div class="flex-[1.5] bg-blue-50 border border-blue-200 rounded flex items-center justify-center">
          <span class="vertical-text text-primary font-bold text-sm">AI Agent</span>
        </div>
        <div class="flex-[2] bg-blue-50 border border-blue-200 rounded flex items-center justify-center">
          <span class="vertical-text text-primary font-bold text-sm">用户触达</span>
        </div>
      </div>
      <!-- Right Layers -->
      <div class="flex-1 flex flex-col gap-2 min-h-0">
        <div class="flex-[2] border-2 border-[#00b5d1] flex flex-col rounded-sm overflow-hidden">
          <div class="bg-[#00b5d1] text-white text-center py-1.5 text-base font-bold">现有业务系统</div>
          <div class="flex-1 grid grid-cols-4 divide-x bg-white p-3">
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">DMS</span><span class="text-[10px] text-slate-400">经销商管理</span></div>
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">CRM</span><span class="text-[10px] text-slate-400">客户关系</span></div>
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">ERP</span><span class="text-[10px] text-slate-400">财务库存</span></div>
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">O2O</span><span class="text-[10px] text-slate-400">电商平台</span></div>
          </div>
        </div>
        <div class="flex-[1.5] border-2 border-[#0066ff] flex flex-col rounded-sm overflow-hidden">
          <div class="bg-[#0066ff] text-white text-center py-1.5 text-base font-bold">WorkBuddy AI 平台</div>
          <div class="flex-1 grid grid-cols-3 divide-x bg-white p-3">
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">LLM引擎</span><span class="text-[10px] text-slate-400">混元大模型</span></div>
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">知识库</span><span class="text-[10px] text-slate-400">门店know-how</span></div>
            <div class="flex flex-col items-center justify-center"><span class="text-xs font-bold text-slate-700">数据中台</span><span class="text-[10px] text-slate-400">实时+离线</span></div>
          </div>
        </div>
        <div class="flex-[1.5] border-2 border-[#0052cc] flex flex-col rounded-sm overflow-hidden">
          <div class="bg-[#0052cc] text-white text-center py-1.5 text-base font-bold">4大AI Agent</div>
          <div class="flex-1 grid grid-cols-4 divide-x bg-white p-3">
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#f37142] text-xl">person</span><span class="text-[10px] font-bold text-slate-700">销售Agent</span></div>
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#308eef] text-xl">support_agent</span><span class="text-[10px] font-bold text-slate-700">售后Agent</span></div>
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#2ba471] text-xl">store</span><span class="text-[10px] font-bold text-slate-700">店长Agent</span></div>
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#9333ea] text-xl">chart_data</span><span class="text-[10px] font-bold text-slate-700">运营Agent</span></div>
          </div>
        </div>
        <div class="flex-[2] border-2 border-[#7c3aed] flex flex-col rounded-sm overflow-hidden">
          <div class="bg-[#7c3aed] text-white text-center py-1.5 text-base font-bold">用户触达层</div>
          <div class="flex-1 grid grid-cols-3 divide-x bg-white p-3">
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#7c3aed] text-2xl">chat</span><span class="text-xs font-bold text-slate-700">企业微信</span></div>
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#7c3aed] text-2xl">web</span><span class="text-xs font-bold text-slate-700">Web 后台</span></div>
            <div class="flex flex-col items-center justify-center"><span class="material-symbols-outlined text-[#7c3aed] text-2xl">phone_android</span><span class="text-xs font-bold text-slate-700">移动看板</span></div>
          </div>
        </div>
      </div>
    </div>
    <footer class="mt-4 flex-shrink-0 text-center">
      <p class="text-on-surface-variant text-sm">接入现有DMS/CRM/ERP系统 · 无需更换 · 即插即用 · 7天上线</p>
    </footer>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 14: Ch08 — Implementation Roadmap (Layout G: Timeline with 4 phases)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-timeline">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden" style="background:linear-gradient(135deg,#f2f3ff 0%,#dae2fd 100%);">
    <header class="mb-4 flex-shrink-0">
      <div class="flex items-center gap-3 mb-2">
        <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
        <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">四阶段实施路线图</h1>
      </div>
      <p class="text-lg text-on-surface-variant">分阶段降低风险 · 每阶段独立衡量ROI · 可一步步推进</p>
    </header>
    <div class="flex-grow flex items-center relative w-full px-8">
      <div class="timeline-line"></div>
      <div class="flex justify-between w-full relative z-10">
        <!-- Phase 1: UP -->
        <div class="relative flex flex-col items-center" style="width:22%;">
          <div class="absolute bottom-32 w-56 text-center">
            <div class="text-xs font-bold text-product-orange mb-1">第一阶段 · 第1-2月</div>
            <h3 class="text-xl font-black text-primary">试点验证</h3>
            <p class="text-sm text-on-surface-variant mt-1">3家门店试点</p>
            <p class="text-xs text-on-surface-variant">AI销售+AI售后上线</p>
            <p class="text-xs text-on-surface-variant">验证ROI模型</p>
            <div class="mt-2 px-3 py-1 bg-product-orange/10 text-product-orange text-xs font-bold rounded-full inline-block">验证ROI</div>
          </div>
          <div class="timeline-connect-up" style="height:60px;"></div>
          <div class="milestone-marker" style="background:#f37142;"></div>
          <div class="timeline-dot" style="background:#f37142;"></div>
        </div>
        <!-- Phase 2: DOWN -->
        <div class="relative flex flex-col items-center" style="width:24%;">
          <div class="milestone-marker" style="background:#308eef;"></div>
          <div class="timeline-dot" style="background:#308eef;"></div>
          <div class="timeline-connect-down" style="height:80px;"></div>
          <div class="absolute top-24 w-56 text-center">
            <div class="text-xs font-bold text-business-blue mb-1">第二阶段 · 第3-4月</div>
            <h3 class="text-xl font-black text-primary">规模推广</h3>
            <p class="text-sm text-on-surface-variant mt-1">扩展到30+门店</p>
            <p class="text-xs text-on-surface-variant">AI店长+运营上线</p>
            <p class="text-xs text-on-surface-variant">4大AI员工全面启用</p>
            <div class="mt-2 px-3 py-1 bg-business-blue/10 text-business-blue text-xs font-bold rounded-full inline-block">建立标准</div>
          </div>
        </div>
        <!-- Phase 3: UP -->
        <div class="relative flex flex-col items-center" style="width:24%;">
          <div class="absolute bottom-28 w-56 text-center">
            <div class="text-xs font-bold text-strategy-green mb-1">第三阶段 · 第5-6月</div>
            <h3 class="text-xl font-black text-primary">深度优化</h3>
            <p class="text-sm text-on-surface-variant mt-1">全区推广</p>
            <p class="text-xs text-on-surface-variant">定制化场景开发</p>
            <p class="text-xs text-on-surface-variant">与厂商系统深度对接</p>
            <div class="mt-2 px-3 py-1 bg-strategy-green/10 text-strategy-green text-xs font-bold rounded-full inline-block">全面闭环</div>
          </div>
          <div class="timeline-connect-up" style="height:40px;"></div>
          <div class="milestone-marker" style="background:#2ba471;"></div>
          <div class="timeline-dot" style="background:#2ba471;"></div>
        </div>
        <!-- Phase 4: DOWN -->
        <div class="relative flex flex-col items-center" style="width:24%;">
          <div class="milestone-marker" style="background:#9333ea;"></div>
          <div class="timeline-dot" style="background:#9333ea;"></div>
          <div class="timeline-connect-down" style="height:80px;"></div>
          <div class="absolute top-24 w-56 text-center">
            <div class="text-xs font-bold text-purple-600 mb-1">第四阶段 · 第7月+</div>
            <h3 class="text-xl font-black text-primary">持续进化</h3>
            <p class="text-sm text-on-surface-variant mt-1">全国推广+持续运营</p>
            <p class="text-xs text-on-surface-variant">AI终身学习机制</p>
            <p class="text-xs text-on-surface-variant">门店know-how沉淀</p>
            <div class="mt-2 px-3 py-1 bg-purple-600/10 text-purple-600 text-xs font-bold rounded-full inline-block">平台化</div>
          </div>
        </div>
      </div>
    </div>
    <div class="mt-6 flex-shrink-0 text-center">
      <p class="text-primary font-medium">分阶段降低风险 · 每阶段独立衡量ROI · 可以一步步推进，不需要一步到位</p>
    </div>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 15: Ch09 — ROI Analysis (Layout E: Table)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-table">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden bg-mesh">
    <header class="mb-6 flex-shrink-0">
      <div class="flex items-center gap-3 mb-2">
        <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
        <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">投资回报 ROI 分析</h1>
      </div>
      <p class="text-lg text-on-surface-variant">以单店实际测算 · 年节省约160万 · ROI 320%</p>
    </header>

    <!-- Top ROI Summary -->
    <div class="grid grid-cols-4 gap-4 mb-6 flex-shrink-0">
      <div class="glass-card rounded-xl p-5 text-center">
        <p class="text-sm text-on-surface-variant mb-1">年投入</p>
        <p class="text-4xl font-black text-product-orange">50万</p>
        <p class="text-xs text-on-surface-variant mt-1">含软件+实施+服务</p>
      </div>
      <div class="glass-card rounded-xl p-5 text-center">
        <p class="text-sm text-on-surface-variant mb-1">年节省</p>
        <p class="text-4xl font-black text-strategy-green">160万</p>
        <p class="text-xs text-on-surface-variant mt-1">人力+效率+流失挽回</p>
      </div>
      <div class="glass-card rounded-xl p-5 text-center">
        <p class="text-sm text-on-surface-variant mb-1">ROI</p>
        <p class="text-4xl font-black text-business-blue">320%</p>
        <p class="text-xs text-on-surface-variant mt-1">首年回本</p>
      </div>
      <div class="glass-card rounded-xl p-5 text-center">
        <p class="text-sm text-on-surface-variant mb-1">回本周期</p>
        <p class="text-4xl font-black" style="color:#9333ea;">4个月</p>
        <p class="text-xs text-on-surface-variant mt-1">按月订阅可随时调整</p>
      </div>
    </div>

    <!-- ROI Table -->
    <div class="w-full glass-container rounded-xl overflow-hidden shadow-sm flex-shrink-0 mb-4">
      <table class="w-full text-left border-collapse">
        <thead>
          <tr class="bg-primary text-on-primary">
            <th class="py-3 px-5 text-sm font-bold">效益维度</th>
            <th class="py-3 px-5 text-sm font-bold">来源场景</th>
            <th class="py-3 px-5 text-sm font-bold">量化指标</th>
            <th class="py-3 px-5 text-sm font-bold">年节省金额</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-outline-variant/20">
          <tr class="hover:bg-primary/5 transition-colors">
            <td class="py-3 px-5 text-sm font-bold text-primary">人力替代</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">AI接待·AI回访·AI报价</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">替代40%销售+80%售后文档</td>
            <td class="py-3 px-5 text-sm font-bold text-strategy-green">~80万</td>
          </tr>
          <tr class="hover:bg-primary/5 transition-colors">
            <td class="py-3 px-5 text-sm font-bold text-primary">效率提升</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">AI报表·AI诊断·AI培训</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">报表-95%·诊断+40%·培训x5</td>
            <td class="py-3 px-5 text-sm font-bold text-strategy-green">~35万</td>
          </tr>
          <tr class="hover:bg-primary/5 transition-colors">
            <td class="py-3 px-5 text-sm font-bold text-primary">流失挽回</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">AI流失预警·AI增购推荐</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">流失率-50%·增购率+25%</td>
            <td class="py-3 px-5 text-sm font-bold text-strategy-green">~30万</td>
          </tr>
          <tr class="hover:bg-primary/5 transition-colors">
            <td class="py-3 px-5 text-sm font-bold text-primary">客户体验</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">AI维修透明·AI满意度</td>
            <td class="py-3 px-5 text-sm text-on-surface-variant">满意度+40%·投诉率-45%</td>
            <td class="py-3 px-5 text-sm font-bold text-strategy-green">~15万</td>
          </tr>
        </tbody>
        <tfoot>
          <tr class="bg-primary/5">
            <td colspan="3" class="py-3 px-5 text-sm font-black text-primary text-right">合计年化价值</td>
            <td class="py-3 px-5 text-lg font-black text-strategy-green">~160万</td>
          </tr>
        </tfoot>
      </table>
    </div>

    <div class="text-center flex-shrink-0">
      <p class="text-on-surface-variant text-sm font-bold">投入50万 · 节省160万 · ROI 320% · 首年回本 · 每年持续创造价值</p>
    </div>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 16: Ch10 — Summary & Cooperation (Layout A: 3 Cards)
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="content-cards">
  <main class="w-full h-screen flex flex-col p-8 lg:p-12 max-w-[1920px] mx-auto overflow-hidden">
    <header class="flex justify-between items-start mb-6 flex-shrink-0">
      <div>
        <div class="flex items-center gap-3 mb-1">
          <div class="w-4 h-10 bg-tencent-blue rounded-sm -skew-x-12"></div>
          <h1 class="text-4xl font-bold italic text-tencent-blue tracking-tight">总结与合作模式</h1>
        </div>
        <h2 class="text-5xl font-extrabold text-tencent-blue mt-2">AI时代的门店竞争力</h2>
      </div>
      <div class="flex items-center gap-4">
        <span class="text-tencent-blue/40 font-medium text-sm uppercase tracking-widest">即刻开始</span>
      </div>
    </header>
    <section class="grid grid-cols-3 gap-6 flex-grow min-h-0">
      <div class="relative glass-card rounded-2xl p-8 border-l-8 border-l-product-orange card-shadow overflow-hidden">
        <div class="absolute right-[-20px] top-[-10px] opacity-5 pointer-events-none">
          <svg class="w-48 h-48" fill="currentColor" viewBox="0 0 24 24"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-5 14H7v-2h7v2zm3-4H7v-2h10v2zm0-4H7V7h10v2z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-12 h-12 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-6">
            <span class="material-symbols-outlined text-product-orange text-3xl">rocket_launch</span>
          </div>
          <h3 class="text-2xl font-bold text-slate-800 mb-4 tracking-wide">产品价值</h3>
          <ul class="text-slate-600 space-y-2 text-base">
            <li class="flex items-start gap-2"><span class="text-product-orange font-bold mt-0.5">&#10003;</span> 4大AI员工覆盖16场景</li>
            <li class="flex items-start gap-2"><span class="text-product-orange font-bold mt-0.5">&#10003;</span> 首年ROI 320%，年省160万</li>
            <li class="flex items-start gap-2"><span class="text-product-orange font-bold mt-0.5">&#10003;</span> AI终身学习持续进化</li>
            <li class="flex items-start gap-2"><span class="text-product-orange font-bold mt-0.5">&#10003;</span> 即插即用7天上线</li>
          </ul>
        </div>
      </div>
      <div class="relative glass-card rounded-2xl p-8 border-l-8 border-l-business-blue card-shadow overflow-hidden">
        <div class="absolute right-[10px] top-[-10px] opacity-5 pointer-events-none">
          <svg class="w-40 h-40" fill="currentColor" viewBox="0 0 24 24"><path d="M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-12 h-12 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-6">
            <span class="material-symbols-outlined text-business-blue text-3xl">account_tree</span>
          </div>
          <h3 class="text-2xl font-bold text-slate-800 mb-4 tracking-wide">实施路径</h3>
          <ul class="text-slate-600 space-y-2 text-base">
            <li class="flex items-start gap-2"><span class="text-business-blue font-bold mt-0.5">&#10003;</span> 4阶段分步上线降风险</li>
            <li class="flex items-start gap-2"><span class="text-business-blue font-bold mt-0.5">&#10003;</span> 每阶段独立考核ROI</li>
            <li class="flex items-start gap-2"><span class="text-business-blue font-bold mt-0.5">&#10003;</span> 3家试点→30家→全区→全国</li>
            <li class="flex items-start gap-2"><span class="text-business-blue font-bold mt-0.5">&#10003;</span> 按月订阅灵活扩展</li>
          </ul>
        </div>
      </div>
      <div class="relative glass-card rounded-2xl p-8 border-l-8 border-l-strategy-green card-shadow overflow-hidden">
        <div class="absolute right-[-10px] top-[10px] opacity-5 pointer-events-none">
          <svg class="w-44 h-44" fill="currentColor" viewBox="0 0 24 24"><path d="M16 1H4c-1.1 0-2 .9-2 2v14h2V3h12V1zm3 4H8c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h11c1.1 0 2-.9 2-2V7c0-1.1-.9-2-2-2zm0 16H8V7h11v14z"></path></svg>
        </div>
        <div class="flex flex-col h-full relative z-10">
          <div class="w-12 h-12 bg-white border border-slate-100 shadow-sm rounded-lg flex items-center justify-center mb-6">
            <span class="material-symbols-outlined text-strategy-green text-3xl">handshake</span>
          </div>
          <h3 class="text-2xl font-bold text-slate-800 mb-4 tracking-wide">合作模式</h3>
          <ul class="text-slate-600 space-y-2 text-base">
            <li class="flex items-start gap-2"><span class="text-strategy-green font-bold mt-0.5">&#10003;</span> SaaS订阅制按门店付费</li>
            <li class="flex items-start gap-2"><span class="text-strategy-green font-bold mt-0.5">&#10003;</span> 支持私有化部署</li>
            <li class="flex items-start gap-2"><span class="text-strategy-green font-bold mt-0.5">&#10003;</span> 广汽专属定制开发</li>
            <li class="flex items-start gap-2"><span class="text-strategy-green font-bold mt-0.5">&#10003;</span> SLA 99.9%+专属支持</li>
          </ul>
        </div>
      </div>
    </section>
  </main>
</section>
''')

    # ============================================================
    # SLIDE 17: ENDING
    # ============================================================
    parts.append(r'''
<section class="slide" data-slide-type="ending">
  <main class="aspect-16-9-container flex items-center" style="background-color:#0052D9;">
    <div class="absolute inset-0 z-0 pointer-events-none">
      <div class="absolute bg-white/10" style="width:12%;height:21%;left:30%;top:27%;"></div>
      <div class="absolute bg-white/10" style="width:35%;height:28%;left:4%;top:35%;"></div>
      <div class="absolute bg-white/30" style="width:4.5%;height:8%;left:11.5%;top:59%;"></div>
    </div>
    <section class="relative z-10 pl-[4.5%]">
      <h1 class="thank-you-text text-white font-bold italic leading-none select-none" style="font-size:11vw;">感谢倾听</h1>
      <p class="text-white/60 text-2xl mt-6 font-medium" style="font-size:2vw;">WorkBuddy x 广汽集团 · 汽车门店AI经营助手</p>
    </section>
  </main>
</section>
''')

    # ============================================================
    # TAIL — navigation + JS
    # ============================================================
    parts.append(r'''
</div>
<!-- Navigation -->
<div class="nav-dots"></div>
<div class="slide-counter">1 / 17</div>
<div class="instruction-hint">&#8593; &#8595; 键或滚轮翻页</div>

<script>
(function() {
  'use strict';
  let currentSlide = 0;
  const slides = document.querySelectorAll('.slide');
  const totalSlides = slides.length;
  let isTransitioning = false;
  console.log('Slide Engine: ' + totalSlides + ' slides ready');

  const navDotsContainer = document.querySelector('.nav-dots');
  if (navDotsContainer && totalSlides > 1) {
    slides.forEach((_, i) => {
      const dot = document.createElement('div');
      dot.className = 'nav-dot' + (i === 0 ? ' active' : '');
      dot.addEventListener('click', () => goToSlide(i));
      navDotsContainer.appendChild(dot);
    });
  }

  function goToSlide(index) {
    if (isTransitioning || index === currentSlide) return;
    if (index < 0 || index >= totalSlides) return;
    isTransitioning = true;
    slides.forEach((slide, i) => {
      slide.classList.remove('active', 'above', 'below');
      if (i === index) slide.classList.add('active');
      else if (i < index) slide.classList.add('above');
      else slide.classList.add('below');
    });
    const dots = document.querySelectorAll('.nav-dot');
    dots.forEach((d, i) => d.classList.toggle('active', i === index));
    const counter = document.querySelector('.slide-counter');
    if (counter) counter.textContent = (index + 1) + ' / ' + totalSlides;
    const hint = document.querySelector('.instruction-hint');
    if (hint) hint.classList.add('fade');
    currentSlide = index;
    setTimeout(() => { isTransitioning = false; }, 650);
  }

  function nextSlide() { goToSlide(currentSlide + 1); }
  function prevSlide() { goToSlide(currentSlide - 1); }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown' || e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault(); nextSlide();
    } else if (e.key === 'ArrowUp' || e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault(); prevSlide();
    } else if (e.key === 'Home') { e.preventDefault(); goToSlide(0); }
    else if (e.key === 'End') { e.preventDefault(); goToSlide(totalSlides - 1); }
  });

  let wheelTimeout;
  document.addEventListener('wheel', (e) => {
    e.preventDefault();
    if (wheelTimeout) return;
    wheelTimeout = setTimeout(() => { wheelTimeout = null; }, 800);
    if (e.deltaY > 20) nextSlide();
    else if (e.deltaY < -20) prevSlide();
  }, { passive: false });

  let touchStartY = 0;
  document.addEventListener('touchstart', (e) => { touchStartY = e.touches[0].clientY; }, { passive: true });
  document.addEventListener('touchend', (e) => {
    const deltaY = e.changedTouches[0].clientY - touchStartY;
    if (Math.abs(deltaY) > 50) {
      if (deltaY > 0) prevSlide();
      else nextSlide();
    }
  });
})();
</script>
</body>
</html>
''')

    # ============================================================
    # WRITE OUTPUT
    # ============================================================
    content = "\n".join(parts)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"PPT built: {OUTPUT}")
    print(f"Total slides: {content.count('class=\"slide\"')}")
    print("Fluid Intelligence Design System applied!")

if __name__ == "__main__":
    build()