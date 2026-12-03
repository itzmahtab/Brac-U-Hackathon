#!/usr/bin/env python3
"""Generates the SkillLoop AI pitch film (HyperFrames project) from one source of truth."""
import html, json, os, re

P = os.path.dirname(os.path.abspath(__file__))
os.makedirs(P + "/compositions", exist_ok=True)

TEAM = "Team SkillLoop"
LOGO = ('<svg viewBox="0 0 32 32" width="{s}" height="{s}"><rect width="32" height="32" rx="8" fill="#0f2a3d"/>'
        '<path d="M9 20a7 7 0 1 1 7 7" fill="none" stroke="#2dd4bf" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M23 12a7 7 0 1 1-7-7" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/></svg>')

def W(text, cls="w"):
    """Words as spans. {a b} = accent group with braces."""
    out = []
    for m in re.finditer(r"\{([^}]*)\}|(\S+)", text):
        if m.group(1) is not None:
            out.append(f'<span class="{cls} acc">{{</span>')
            for w in m.group(1).split():
                out.append(f'<span class="{cls} acc">{html.escape(w)}</span>')
            out.append(f'<span class="{cls} acc">}}</span>')
        else:
            out.append(f'<span class="{cls}">{html.escape(m.group(2))}</span>')
    return " ".join(out)

def C(text, cls="c"):
    return "".join(f'<span class="{cls}">{html.escape(ch) if ch != " " else "&nbsp;"}</span>' for ch in text)

JS_HEAD = """
const tl = gsap.timeline({ paused: true });
const S = (s) => "#%(id)s-" + s;
function wIn(sel, t, gap) { tl.fromTo(sel, { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.13, stagger: gap || 0.067, ease: "power4.out" }, t); }
function wOut(sel, t) { tl.to(sel, { opacity: 0, filter: "blur(8px)", duration: 0.2, stagger: 0.02, ease: "power3.in" }, t); }
function cardIn(sel, t, y) { tl.fromTo(sel, { opacity: 0, y: y === undefined ? 40 : y, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, t); }
function fadeIn(sel, t, d) { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d || 0.4, ease: "power2.inOut" }, t); }
function count(sel, from, to, t, d, suffix) { const o = { v: from }; tl.to(o, { v: to, duration: d, ease: "power2.out", onUpdate: () => { const e = document.querySelector(sel); if (e) e.textContent = Math.round(o.v) + (suffix || ""); } }, t); }
"""

def scene(sid, dur, body, css, js, dark=False):
    ground = "ground-dark" if dark else "ground-light"
    doc = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: Inter, sans-serif; color: {'#ffffff' if dark else '#0f2a3d'}; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1920" data-height="1080">
    <div id="{sid}-ground" class="{ground}"></div>
{body}
  </div>
  <script>
{JS_HEAD % {'id': sid}}
{js}
    tl.set({{}}, {{}}, {dur});
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
    open(f"{P}/compositions/{sid}.html", "w").write(doc)
    return (sid, dur)

scenes = []

# ---------------- s01 hook (6 s) ----------------
cv = lambda i, name: f"""
    <div id="s01-cv{i}" class="card cv" style="left:{[200, 680, 1160][i]}px">
      <div class="cvname">{name}</div><div class="bar w60"></div><div class="bar w40"></div>
      <div class="cvh">Skills</div>
      <div class="cvline"><span class="ln">14</span><span id="s01-sk{i}">Python · <b id="s01-sql{i}">SQL</b> · React · Docker</span></div>
      <div class="bar w80"></div><div class="bar w70"></div><div class="bar w50"></div><div class="bar w60"></div>
    </div>"""
scenes.append(scene("s01", 6, f"""
    <div id="s01-t1" class="title" style="top:96px">{W("The same skills.")}</div>
    <div id="s01-t2" class="title" style="top:96px">{W("On {every} CV.")}</div>
    {cv(0, "CV · Student 1")}{cv(1, "CV · Rafi Ahmed")}{cv(2, "CV · Student 3")}
    <div id="s01-stamp" class="pill claimed big" style="left:1010px;top:520px">CLAIMED</div>
    <div id="s01-cap" class="sub" style="top:900px">{W("Line 14 says SQL. Nothing proves it.")}</div>
""", """
    .cv { position:absolute; top:250px; width:560px; height:600px; padding:44px; }
    .cvname { font-size:34px; font-weight:700; margin-bottom:18px; }
    .cvh { font-size:28px; font-weight:700; color:#5b7083; margin:30px 0 10px; text-transform:uppercase; letter-spacing:.08em; }
    .cvline { font-size:32px; font-weight:400; display:flex; gap:16px; padding:10px 12px; border-radius:10px; margin:0 -12px 22px; }
    .cvline b { font-weight:700; padding:0 4px; border-radius:6px; }
    .ln { font-family:'JetBrains Mono', monospace; color:#94a3b8; font-size:28px; }
    .bar { height:16px; background:#e9eef2; border-radius:8px; margin:16px 0; }
    .w40 { width:40% } .w50 { width:50% } .w60 { width:60% } .w70 { width:70% } .w80 { width:80% }
""", """
    [0,1,2].forEach(i => tl.fromTo(S("cv"+i), { opacity: 0.35, y: 60, filter: "blur(12px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out" }, 0.0 + i * 0.12));
    wIn(S("t1 .w"), 0.3); wOut(S("t1 .w"), 2.3);
    wIn(S("t2 .w"), 2.55);
    tl.to([S("cv0"), S("cv2")], { opacity: 0.25, filter: "blur(4px)", duration: 0.4, ease: "power2.inOut" }, 3.1);
    tl.to(S("cv1"), { scale: 1.08, duration: 0.5, ease: "power2.inOut" }, 3.1);
    tl.fromTo(S("sql1"), { backgroundColor: "rgba(251,191,36,0)" }, { backgroundColor: "rgba(251,191,36,0.55)", duration: 0.3 }, 3.4);
    tl.fromTo(S("stamp"), { opacity: 0, scale: 1.8, rotation: -8 }, { opacity: 1, scale: 1, rotation: -8, duration: 0.35, ease: "back.out(1.4)" }, 3.7);
    wIn(S("cap .w"), 3.9);
    wOut([S("t2 .w"), S("cap .w")], 5.7);
"""))

# ---------------- s02 numbers (10 s) ----------------
nums = [("13.5%", "of tertiary-educated people in Bangladesh are unemployed", "BBS Labour Force Survey, 2024"),
        ("~40%", "of IT-sector positions stay vacant", "BASIS, reported by The Daily Star"),
        ("2–3 yrs", "of experience asked, even for entry-level jobs", "Study cited by The Daily Star")]
b, j = "", ""
for i, (n, cap, src) in enumerate(nums):
    t0 = i * 3.33
    b += f"""
    <div id="s02-n{i}" class="hero" style="top:250px">{C(n)}</div>
    <div id="s02-c{i}" class="sub big" style="top:610px">{W(cap)}</div>
    <div id="s02-s{i}" class="src" style="top:700px">{W(src)}</div>"""
    j += f"""
    tl.fromTo(S("n{i} .c"), {{ opacity: 0, filter: "blur(10px)", y: 30 }}, {{ opacity: 1, filter: "blur(0px)", y: 0, duration: 0.35, stagger: 0.06, ease: "expo.out" }}, {t0 + (0.0 if i == 0 else 0.1)});
    wIn(S("c{i} .w"), {t0 + 0.5}); wIn(S("s{i} .w"), {t0 + 1.0}, 0.03);
    wOut([S("n{i} .c"), S("c{i} .w"), S("s{i} .w")], {t0 + 3.05});"""
scenes.append(scene("s02", 10, b, """
    .hero { position:absolute; left:0; right:0; text-align:center; font-size:260px; font-weight:900; letter-spacing:-0.04em; line-height:1; }
    .hero .c { display:inline-block; }
""", j))

# ---------------- s03 evidence (7 s, dark) ----------------
scenes.append(scene("s03", 7, f"""
    <div id="s03-l1" class="title" style="top:380px">{W("Employers can't verify a single skill,")}</div>
    <div id="s03-l2" class="title" style="top:500px;color:#9fb3c8">{W("so they ask for experience instead.")}</div>
    <div id="s03-l3" class="title" style="top:330px">{W("The gap isn't only skills.")}</div>
    <div id="s03-l4" class="title huge" style="top:460px">{W("{It's evidence}")}</div>
""", """
    .huge { font-size:150px; font-weight:900; letter-spacing:-0.03em; }
    #root .acc { color:#2dd4bf; }
""", """
    fadeIn(S("ground"), 0, 0.45);
    wIn(S("l1 .w"), 0.35); wIn(S("l2 .w"), 1.6);
    wOut([S("l1 .w"), S("l2 .w")], 3.6);
    wIn(S("l3 .w"), 3.9); wIn(S("l4 .w"), 4.7, 0.1);
    wOut([S("l3 .w"), S("l4 .w")], 6.7);
""", dark=True))

# ---------------- s04 team (7 s) ----------------
team = [("MM", "Mahtab Uddin Mahi", "Team Leader", "#0d9488"),
        ("TH", "Md Tareq Hasan", "Team Member", "#2563eb"),
        ("AE", "Abdullah Al Mahmud Emon", "Team Member", "#d97706")]
b = f"""
    <div id="s04-t" class="title" style="top:130px">{W("Built by " + TEAM)}</div>"""
for i, (ini, name, role, col) in enumerate(team):
    x = 250 + i * 480
    b += f"""
    <div id="s04-m{i}" class="member" style="left:{x}px">
      <div class="ring" style="background:conic-gradient({col}, #ffffff 40%, {col})"><div class="av">{ini}</div></div>
      <div class="nm">{name}</div><div class="rl" style="color:{col}">{role}</div>
    </div>"""
b += f"""
    <div id="s04-u" class="sub" data-hold style="top:850px">{W("Dept. of CSE · Comilla University")}</div>"""
scenes.append(scene("s04", 7, b, """
    .member { position:absolute; top:300px; width:460px; text-align:center; }
    .ring { width:250px; height:250px; border-radius:50%; margin:0 auto 34px; padding:10px; }
    .av { width:100%; height:100%; border-radius:50%; background:#0f2a3d; color:#fff; display:flex; align-items:center; justify-content:center; font-size:84px; font-weight:900; letter-spacing:-0.02em; border:8px solid #fff; }
    .nm { font-size:36px; font-weight:700; letter-spacing:-0.01em; white-space:nowrap; }
    .rl { font-size:30px; font-weight:700; margin-top:8px; text-transform:uppercase; letter-spacing:.08em; }
""", """
    wIn(S("t .w"), 0.2);
    [0,1,2].forEach(i => tl.fromTo(S("m"+i), { opacity: 0, scale: 0.8, filter: "blur(8px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "back.out(1.4)" }, 0.9 + i * 0.25));
    wIn(S("u .w"), 2.2);
    wOut([S("t .w"), S("u .w")], 6.7);
    tl.to([S("m0"), S("m1"), S("m2")], { opacity: 0, filter: "blur(8px)", duration: 0.22, stagger: 0.04, ease: "power3.in" }, 6.7);
"""))

# ---------------- s05 meet (7 s) ----------------
scenes.append(scene("s05", 7, f"""
    <div id="s05-meet" class="hero2" style="top:400px">{W("Meet")}</div>
    <div id="s05-lock" class="lock"><span id="s05-logo">{LOGO.format(s=170)}</span><span id="s05-name">SkillLoop <b>AI</b></span></div>
    <div id="s05-sub" class="sub big" style="top:690px">{W("Verified skill evidence for students, departments and employers")}</div>
""", """
    .hero2 { position:absolute; left:0; right:0; text-align:center; font-size:240px; font-weight:900; letter-spacing:-0.04em; line-height:1; }
    .lock { position:absolute; left:0; right:0; top:380px; display:flex; align-items:center; justify-content:center; gap:44px; }
    #s05-logo { display:inline-block; }
    #s05-name { font-size:170px; font-weight:900; letter-spacing:-0.04em; display:inline-block; }
    #s05-name b { color:#0d9488; }
""", """
    wIn(S("meet .w"), 0.15);
    tl.to(S("meet .w"), { opacity: 0, scale: 1.3, filter: "blur(14px)", duration: 0.3, ease: "power3.in" }, 1.6);
    tl.fromTo(S("logo"), { opacity: 0, scale: 0.4, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.7, ease: "expo.out" }, 1.8);
    tl.fromTo(S("name"), { opacity: 0, x: -60, filter: "blur(12px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, 2.05);
    wIn(S("sub .w"), 3.2);
    tl.to(S("lock"), { opacity: 0, filter: "blur(10px)", duration: 0.25, ease: "power3.in" }, 6.7);
    wOut(S("sub .w"), 6.7);
"""))

# ---------------- s06 ladder (13 s) ----------------
rungs = [("claimed", "CLAIMED", "Listed on the CV or self-reported", "0.2"),
         ("exposed", "EXPOSED", "Taught in a completed course, with grade", "0.4"),
         ("evidenced", "EVIDENCED", "Found in the student's own code, file and lines cited", "0.7"),
         ("proven", "PROVEN", "Passed an auto-graded task and the explain check", "1.0")]
b = f"""
    <div id="s06-t" class="title" style="top:110px">{W("Every skill climbs an {evidence ladder}")}</div>
    <div id="s06-t2" class="title" data-hold style="top:110px">{W("Unknown is never scored as zero.")}</div>"""
for i, (k, lab, d, wgt) in enumerate(rungs):
    b += f"""
    <div id="s06-r{i}" class="card rung" style="left:{170 + i * 120}px;top:{790 - i * 160}px">
      <span class="pill {k}">{lab}</span><span class="rd">{d}</span><span class="rw">{wgt}</span>
    </div>"""
scenes.append(scene("s06", 13, b, """
    .rung { position:absolute; width:1340px; height:132px; display:flex; align-items:center; gap:36px; padding:0 40px; }
    .rung .pill { width:250px; justify-content:center; }
    .rd { font-size:34px; flex:1; }
    .rw { font-family:'JetBrains Mono', monospace; font-size:46px; color:#5b7083; }
    #s06-r3 { border:3px solid #16a34a; }
""", """
    wIn(S("t .w"), 0.2);
    [0,1,2,3].forEach(i => tl.fromTo(S("r"+i), { opacity: 0, x: -50, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, 1.4 + i * 1.7));
    wOut(S("t .w"), 8.6);
    wIn(S("t2 .w"), 8.9);
    wOut(S("t2 .w"), 12.7);
    tl.to([S("r0"), S("r1"), S("r2"), S("r3")], { opacity: 0, filter: "blur(8px)", duration: 0.22, stagger: 0.04, ease: "power3.in" }, 12.65);
"""))

# ---------------- s07 import (14 s) ----------------
srcs = [("CV", "Rafi_CV_2026.pdf", "17 skill mentions"),
        ("TR", "transcript_fall26.pdf", "38 courses"),
        ("GH", "github.com/rafi-sample", "6 public repos")]
lines = ["✓  CV parsed · 17 skill mentions",
         "✓  Transcript linked · 9 courses → skills",
         "…  Scanning repos with tree-sitter",
         "✓  Evidence: shop-ui/src/Cart.jsx L12–48",
         "✓  11 skills mapped to canonical IDs",
         "✓  Unknown IDs rejected by validator"]
b = f"""
    <div id="s07-t" class="title left" style="top:110px">{W("Step 1 · {Import}")}</div>
    <div id="s07-t2" class="sub left" style="top:210px">{W("CV, transcript and GitHub, in one go")}</div>"""
for i, (ic, nm, d) in enumerate(srcs):
    b += f"""
    <div id="s07-src{i}" class="card srcc" style="top:{340 + i * 170}px"><div class="ic">{ic}</div><div><div class="sn">{nm}</div><div class="sd">{d}</div></div></div>"""
b += """
    <div id="s07-term" class="term"><div class="th">SkillLoop · evidence engine</div>"""
for i, l in enumerate(lines):
    b += f"""<div id="s07-l{i}" class="tl">{html.escape(l)}</div>"""
    if i == 2:
        b += """<div class="pb"><i id="s07-pb"></i></div>"""
b += "</div>"
scenes.append(scene("s07", 14, b, """
    .srcc { position:absolute; left:130px; width:660px; height:140px; display:flex; align-items:center; gap:28px; padding:0 34px; }
    .ic { width:84px; height:84px; border-radius:20px; background:#ccfbf1; color:#0d9488; font-weight:900; font-size:30px; display:flex; align-items:center; justify-content:center; flex:none; }
    .sn { font-size:34px; font-weight:700; } .sd { font-size:30px; color:#5b7083; }
    .term { position:absolute; left:900px; top:300px; width:900px; height:640px; border-radius:28px; background:#061727; padding:40px 46px; box-shadow:0 30px 80px rgba(6,23,39,.35); }
    .th { font-family:'JetBrains Mono', monospace; color:#5eead4; font-size:28px; margin-bottom:26px; }
    .tl { font-family:'JetBrains Mono', monospace; color:#e2e8f0; font-size:29px; margin:20px 0; white-space:nowrap; }
    .pb { height:12px; border-radius:6px; background:#17324a; margin:4px 0 18px; overflow:hidden; }
    .pb i { display:block; height:100%; width:100%; background:#2dd4bf; transform-origin:left; }
""", """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.6, 0.04);
    [0,1,2].forEach(i => cardIn(S("src"+i), 0.7 + i * 0.25));
    tl.fromTo(S("term"), { opacity: 0, x: 80, filter: "blur(12px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out" }, 1.4);
    const tt = [2.4, 3.8, 5.1, 7.8, 9.3, 10.7];
    tt.forEach((t, i) => tl.fromTo(S("l"+i), { opacity: 0, clipPath: "inset(0 100% 0 0)" }, { opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.55, ease: "steps(28)" }, t));
    tl.fromTo(S("pb"), { scaleX: 0 }, { scaleX: 1, duration: 2.2, ease: "power1.inOut" }, 5.5);
    tl.to(S("src2"), { borderColor: "#0d9488", duration: 0.3 }, 5.5);
    wOut([S("t .w"), S("t2 .w")], 13.65);
    tl.to([S("src0"), S("src1"), S("src2"), S("term")], { opacity: 0, filter: "blur(8px)", duration: 0.25, stagger: 0.03, ease: "power3.in" }, 13.6);
"""))

# ---------------- shared viewport for real product screens ----------------
VP_CSS = """
    .vp { position:absolute; left:160px; top:240px; width:1600px; height:780px; border-radius:24px; overflow:hidden; box-shadow:0 30px 90px rgba(15,42,61,.22); border:1px solid #e2e8ee; background:#f5f7f9; }
    .vp img { position:absolute; left:0; top:0; width:1600px; display:block; transform-origin:0 0; }
"""
VP_JS = """
    function cam(sel, cx, cy, k, t, d) { const v = { scale: k / 1.25, x: -cx * k, y: -cy * k }; if (t === null) { tl.set(sel, v, 0); } else { tl.to(sel, Object.assign(v, { duration: d, ease: "power2.inOut" }), t); } }
"""

# ---------------- s08 passport (11 s) ----------------
scenes.append(scene("s08", 11, f"""
    <div id="s08-t" class="title" style="top:70px">{W("Step 2 · Skill Passport")}</div>
    <div id="s08-t2" class="sub" style="top:165px">{W("Every skill shows its level and where the evidence came from")}</div>
    <div id="s08-shot" class="vp"><img id="s08-img" src="assets/ui/passport_page.png" alt="Skill Passport screen"></div>
    <div id="s08-row" class="card zrow">
      <div class="zl"><div class="zn">SQL joins <span>L1</span></div><div class="zs">CV line 14 · no code found</div></div>
      <span class="pill claimed big">CLAIMED</span>
    </div>
    <div id="s08-cap" class="sub big" data-hold style="top:760px">{W("A claim, not evidence. {Yet.}")}</div>
""", VP_CSS + """
    .zrow { position:absolute; left:310px; top:420px; width:1300px; height:250px; display:flex; align-items:center; justify-content:space-between; padding:0 70px; }
    .zn { font-size:80px; font-weight:900; letter-spacing:-0.03em; } .zn span { color:#94a3b8; font-size:50px; font-weight:700; }
    .zs { font-family:'JetBrains Mono', monospace; font-size:34px; color:#5b7083; margin-top:6px; }
""", VP_JS + """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.55, 0.04);
    cam(S("img"), 100, 100, 1.48, null);
    tl.fromTo(S("shot"), { opacity: 0, y: 80, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.8, ease: "expo.out" }, 0.4);
    cam(S("img"), 110, 180, 2.46, 1.7, 0.6);
    cam(S("img"), 110, 380, 2.46, 2.8, 1.8);
    wOut([S("t .w"), S("t2 .w")], 5.0);
    tl.to(S("shot"), { opacity: 0.15, filter: "blur(6px)", duration: 0.5, ease: "power2.inOut" }, 5.1);
    tl.fromTo(S("row"), { opacity: 0, scale: 0.6, filter: "blur(12px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, 5.3);
    wIn(S("cap .w"), 6.4, 0.09);
    tl.to([S("row"), S("shot")], { opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power3.in" }, 10.7);
    wOut(S("cap .w"), 10.7);
"""))
# ---------------- s09 role gap (12 s) ----------------
gaps = [("1", "SQL joins", "assess", "ASSESS NEXT", "Claimed only. A 15-minute task can prove it."),
        ("2", "REST API design", "gap", "GAP 2 → 3", "Build one CRUD service."),
        ("3", "Unit testing", "unknown", "UNKNOWN", "No evidence either way yet.")]
b = f"""
    <div id="s09-t" class="title left" style="top:80px">{W("Step 3 · {Role gap}")}</div>
    <div id="s09-t2" class="sub left" style="top:180px">{W("Junior Backend Developer · from 85 sample job posts")}</div>
    <div id="s09-m0" class="meter" style="top:280px"><div class="ml"><span>Readiness <em>skills with evidence</em></span><b id="s09-v0">0%</b></div><div class="bar2"><i id="s09-b0"></i></div></div>
    <div id="s09-m1" class="meter" style="top:410px"><div class="ml"><span>Coverage <em>share of the role with evidence</em></span><b id="s09-v1">0%</b></div><div class="bar2"><i id="s09-b1" style="background:#2563eb"></i></div></div>"""
for i, (n, sk, k, lab, note) in enumerate(gaps):
    b += f"""
    <div id="s09-g{i}" class="grow" style="top:{575 + i * 115}px"><span class="gn">{n}</span><div class="gt"><b>{sk}</b><span>{note}</span></div><span class="pill {k}">{lab}</span></div>"""
b += f"""
    <div id="s09-plan" class="sub left" data-hold style="top:930px">{W("Plan sized to 8 hrs a week, prerequisites first")}</div>"""
scenes.append(scene("s09", 12, b, """
    .meter { position:absolute; left:130px; width:1660px; }
    .ml { display:flex; justify-content:space-between; align-items:flex-end; font-size:38px; font-weight:700; margin-bottom:16px; }
    .ml em { font-style:normal; font-weight:400; color:#5b7083; font-size:30px; margin-left:12px; }
    .ml b { font-size:60px; font-weight:900; letter-spacing:-0.02em; }
    .bar2 { height:26px; background:#e2e8ee; border-radius:13px; overflow:hidden; }
    .bar2 i { display:block; height:100%; width:100%; background:#0d9488; transform-origin:left; border-radius:13px; }
    .grow { position:absolute; left:130px; width:1660px; height:100px; display:flex; align-items:center; gap:30px; border-bottom:2px solid #e2e8ee; }
    .gn { width:58px; height:58px; border-radius:50%; background:#eef2f6; font-size:30px; font-weight:900; display:flex; align-items:center; justify-content:center; flex:none; }
    .gt { flex:1; display:flex; align-items:baseline; gap:24px; } .gt b { font-size:38px; } .gt span { font-size:30px; color:#5b7083; }
""", """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.5, 0.04);
    cardIn(S("m0"), 0.8, 20); cardIn(S("m1"), 1.0, 20);
    tl.fromTo(S("b0"), { scaleX: 0 }, { scaleX: 0.58, duration: 1.4, ease: "power2.out" }, 1.4); count(S("v0"), 0, 58, 1.4, 1.4, "%");
    tl.fromTo(S("b1"), { scaleX: 0 }, { scaleX: 0.46, duration: 1.4, ease: "power2.out" }, 1.7); count(S("v1"), 0, 46, 1.7, 1.4, "%");
    [0,1,2].forEach(i => tl.fromTo(S("g"+i), { opacity: 0, x: -40, filter: "blur(8px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }, 3.6 + i * 0.5));
    tl.fromTo(S("g0"), { backgroundColor: "rgba(254,243,199,0)" }, { backgroundColor: "rgba(254,243,199,1)", duration: 0.4 }, 6.0);
    wIn(S("plan .w"), 7.0);
    tl.to([S("m0"), S("m1"), S("g0"), S("g1"), S("g2")], { opacity: 0, filter: "blur(8px)", duration: 0.25, stagger: 0.03, ease: "power3.in" }, 11.65);
    wOut([S("t .w"), S("t2 .w"), S("plan .w")], 11.7);
"""))

# ---------------- s10 prove + explain (17 s) ----------------
code = ["SELECT c.name", "FROM customers c", "LEFT JOIN orders o", "  ON o.cid = c.id", "WHERE o.id IS NULL;"]
tests = ["Customers with zero orders returned", "Customers with orders excluded", "Duplicate names handled",
         "Empty orders table → all customers", "Under 200 ms on 10k rows"]
b = f"""
    <div id="s10-t" class="title left" style="top:80px">{W("Step 4 · {Prove it}")}</div>
    <div id="s10-t2" class="sub left" style="top:180px">{W("A 15-minute task: customers who never placed an order")}</div>
    <div id="s10-ed" class="ed"><div class="eh">task #142 · SQL joins</div>"""
for i, l in enumerate(code):
    b += f'<div id="s10-c{i}" class="cl">{html.escape(l).replace(" ", "&nbsp;")}</div>'
b += f"""</div>
    <div id="s10-run" class="runb">Run hidden tests</div>
    <div id="s10-tests" class="card tests"><div class="tt">Hidden tests</div>"""
for i, t in enumerate(tests):
    b += f'<div class="trow"><span id="s10-d{i}" class="dot"><i id="s10-k{i}">✓</i></span>{html.escape(t)}</div>'
b += f"""<div id="s10-ok" class="pill proven" style="margin-top:22px">5 / 5 PASSED</div></div>
    <svg id="s10-cur" class="cur" viewBox="0 0 24 24" width="64" height="64"><path d="M3 2l7 19 2.6-7.4L20 11z" fill="#0f2a3d" stroke="#fff" stroke-width="1.5"/></svg>
    <div id="s10-dark" class="ground-dark"></div>
    <div id="s10-eh" class="title" style="top:150px;color:#fff">{W("Then: {explain your code}")}</div>
    <div id="s10-q0" class="q" style="top:320px"><b>Why LEFT JOIN, not INNER JOIN?</b><span id="s10-a0">{C("An inner join drops customers with no orders: exactly the rows we want.", "ch")}</span><em id="s10-p0" class="pill proven">PASS</em></div>
    <div id="s10-q1" class="q" style="top:560px"><b>What if orders.cid is NULL?</b><span id="s10-a1">{C("Those rows match no customer, so the result is unchanged.", "ch")}</span><em id="s10-p1" class="pill proven">PASS</em></div>
    <div id="s10-hn" class="sub" style="top:850px;color:#9fb3c8">{W("A rubric decides. Anything uncertain goes to a person.")}</div>"""
js = """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.5, 0.04);
    tl.fromTo(S("ed"), { opacity: 0, y: 40, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out" }, 0.6);
    cardIn(S("tests"), 0.9);
    cardIn(S("run"), 1.0, 20);
    [0,1,2,3,4].forEach(i => tl.fromTo(S("c"+i), { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "steps(18)" }, 1.4 + i * 0.55));
    tl.fromTo(S("cur"), { opacity: 0, x: 500, y: 260 }, { opacity: 1, x: 0, y: 0, duration: 0.7, ease: "power3.out" }, 4.0);
    tl.to(S("run"), { scale: 0.94, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut" }, 4.75);
    tl.to(S("cur"), { opacity: 0, duration: 0.3 }, 5.3);
    [0,1,2,3,4].forEach(i => {
      tl.fromTo(S("d"+i), { backgroundColor: "#ffffff", borderColor: "#cbd5e1" }, { backgroundColor: "#16a34a", borderColor: "#16a34a", duration: 0.2 }, 5.0 + i * 0.4);
      tl.fromTo(S("k"+i), { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.4)" }, 5.0 + i * 0.4);
    });
    tl.fromTo(S("ok"), { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.4)" }, 7.1);
    tl.fromTo(S("dark"), { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.inOut" }, 8.3);
    tl.to([S("ed"), S("tests"), S("run")], { opacity: 0, filter: "blur(8px)", duration: 0.3, ease: "power3.in" }, 8.2);
    wOut([S("t .w"), S("t2 .w")], 8.2);
    wIn(S("eh .w"), 8.9);
    [0,1].forEach(i => {
      const t0 = 9.4 + i * 2.7;
      tl.fromTo(S("q"+i+" b"), { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power4.out" }, t0);
      tl.fromTo(S("a"+i+" .ch"), { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: 0.022 }, t0 + 0.4);
      tl.fromTo(S("p"+i), { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.4)" }, t0 + 2.0);
    });
    wIn(S("hn .w"), 13.3);
    tl.to([S("q0"), S("q1")], { opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power3.in" }, 16.7);
    wOut([S("eh .w"), S("hn .w")], 16.7);
"""
scenes.append(scene("s10", 17, b, """
    .ed { position:absolute; left:130px; top:300px; width:900px; height:430px; border-radius:24px; background:#0f2a3d; padding:36px 44px; box-shadow:0 30px 80px rgba(15,42,61,.3); }
    .eh { font-family:'JetBrains Mono', monospace; color:#5eead4; font-size:28px; margin-bottom:24px; }
    .cl { font-family:'JetBrains Mono', monospace; color:#e2e8f0; font-size:40px; line-height:1.5; white-space:nowrap; }
    .runb { position:absolute; left:130px; top:770px; padding:24px 40px; border-radius:16px; background:#0d9488; color:#fff; font-size:34px; font-weight:700; }
    .tests { position:absolute; left:1110px; top:300px; width:690px; padding:36px 40px; }
    .tt { font-size:36px; font-weight:900; margin-bottom:16px; }
    .trow { display:flex; align-items:center; gap:20px; font-size:29px; padding:13px 0; }
    .dot { width:38px; height:38px; border-radius:50%; border:3px solid #cbd5e1; display:flex; align-items:center; justify-content:center; flex:none; }
    .dot i { font-style:normal; color:#fff; font-size:22px; font-weight:900; display:block; }
    .cur { position:absolute; left:470px; top:800px; }
    #s10-dark { opacity:0; }
    #root .ground-dark ~ .title .acc { color:#2dd4bf; }
    .q { position:absolute; left:200px; width:1520px; color:#fff; }
    .q b { display:block; font-size:50px; font-weight:900; letter-spacing:-0.02em; margin-bottom:18px; }
    .q span { font-size:36px; color:#cbd5e1; }
    .q em { position:absolute; right:0; top:4px; font-style:normal; }
"""
, js))

# ---------------- s11 payoff (8 s) ----------------
scenes.append(scene("s11", 8, f"""
    <div id="s11-sk" class="title" style="top:250px;font-size:120px;font-weight:900">SQL joins</div>
    <div id="s11-pw" class="pw"><div id="s11-p1" class="pill claimed mega">CLAIMED · L1</div><div id="s11-p2" class="pill proven mega">PROVEN · L3</div></div>
    <div id="s11-d" class="src" style="top:690px;font-size:34px">{W("hidden tests 5/5 · explain check passed · task #142 · rubric v1.2")}</div>
    <div id="s11-l" class="sub big" style="top:800px">{W("The passport, role gap and plan update {instantly}")}</div>
""", """
    .pw { position:absolute; left:0; right:0; top:440px; height:180px; }
    .mega { position:absolute; left:50%; top:0; transform:translateX(-50%); font-size:84px; padding:24px 60px; border-radius:999px; letter-spacing:.06em; white-space:nowrap; }
""", """
    tl.fromTo(S("sk"), { opacity: 0, filter: "blur(10px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.25, ease: "power4.out" }, 0.05);
    tl.fromTo(S("p1"), { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, xPercent: -50, duration: 0.4, ease: "expo.out" }, 0.2);
    tl.set(S("p2"), { xPercent: -50, opacity: 0 }, 0);
    tl.to(S("p1"), { opacity: 0, scale: 1.2, filter: "blur(10px)", xPercent: -50, duration: 0.2, ease: "power3.in" }, 1.6);
    tl.fromTo(S("p2"), { opacity: 0, scale: 0.6, xPercent: -50 }, { opacity: 1, scale: 1, xPercent: -50, duration: 0.5, ease: "back.out(1.6)" }, 1.75);
    tl.fromTo(S("ground"), { filter: "hue-rotate(0deg) saturate(1)" }, { filter: "hue-rotate(-40deg) saturate(1.4)", duration: 0.5, ease: "power2.inOut" }, 1.75);
    wIn(S("d .w"), 3.0, 0.04);
    wIn(S("l .w"), 4.4);
    tl.to([S("sk"), S("p2")], { opacity: 0, filter: "blur(10px)", duration: 0.25, ease: "power3.in" }, 7.7);
    wOut([S("d .w"), S("l .w")], 7.7);
"""))

# ---------------- s12 department (12 s) ----------------
scenes.append(scene("s12", 12, f"""
    <div id="s12-t" class="title" style="top:70px">{W("For {departments}")}</div>
    <div id="s12-t2" class="sub" style="top:165px">{W("Taught vs proven, per course outcome, ready for BAETE reports")}</div>
    <div id="s12-shot" class="vp"><img id="s12-i0" src="assets/ui/dept_page.png" alt="Department view"><img id="s12-i1" src="assets/ui/dept_whatif.png" alt="Department view with what-if"></div>
    <div id="s12-call" class="card call" data-layout-allow-overlap><div class="cl1">What-if: add a deployment lab</div><div class="cl2">CO3 <b id="s12-v">61%</b> <span>projected coverage</span></div></div>
""", VP_CSS + """
    .call { position:absolute; left:200px; top:770px; width:700px; padding:30px 40px; border:3px solid #0d9488; }
    .cl1 { font-size:32px; font-weight:700; color:#0d9488; } .cl2 { font-size:72px; font-weight:900; letter-spacing:-0.03em; }
    .cl2 span { font-size:30px; color:#5b7083; font-weight:400; letter-spacing:0; }
""", VP_JS + """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.5, 0.04);
    cam([S("i0"), S("i1")], 100, 100, 1.48, null);
    tl.set(S("i1"), { opacity: 0 }, 0);
    tl.fromTo(S("shot"), { opacity: 0, y: 80, filter: "blur(10px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.8, ease: "expo.out" }, 0.4);
    cam([S("i0"), S("i1")], 110, 350, 2.46, 2.4, 0.7);
    cam([S("i0"), S("i1")], 560, 400, 2.62, 5.8, 0.7);
    tl.to(S("i1"), { opacity: 1, duration: 0.3, ease: "power2.inOut" }, 6.8);
    cardIn(S("call"), 7.2);
    count(S("v"), 61, 78, 7.9, 1.2, "%");
    tl.to([S("shot"), S("call")], { opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power3.in" }, 11.7);
    wOut([S("t .w"), S("t2 .w")], 11.7);
"""))

# ---------------- s13 employer (8 s) ----------------
scenes.append(scene("s13", 8, f"""
    <div id="s13-t" class="title" style="top:70px">{W("For {employers}")}</div>
    <div id="s13-t2" class="sub" style="top:165px">{W("Search freshers by proven skill, open the evidence, send a challenge")}</div>
    <div id="s13-shot" class="vp"><img id="s13-img" src="assets/ui/employer_page.png" alt="Employer view"></div>
""", VP_CSS, VP_JS + """
    wIn(S("t .w"), 0.15); wIn(S("t2 .w"), 0.5, 0.04);
    cam(S("img"), 100, 160, 1.48, null);
    tl.fromTo(S("shot"), { opacity: 0, x: 200, filter: "blur(14px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.7, ease: "expo.out" }, 0.3);
    cam(S("img"), 100, 270, 2.29, 2.8, 0.7);
    cam(S("img"), 480, 270, 2.29, 5.0, 1.2);
    tl.to(S("shot"), { opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power3.in" }, 7.7);
    wOut([S("t .w"), S("t2 .w")], 7.7);
"""))
# ---------------- s14 tech (13 s, dark) ----------------
nodes = [("1", "Skill extraction", "CV, transcript, job posts → skill IDs, with quotes"),
         ("2", "Code evidence", "tree-sitter finds real use; file and line cited"),
         ("3", "Adaptive check", "item-response model picks the next question"),
         ("4", "Auto-grader", "SQL and Python run in a sandbox, hidden tests"),
         ("5", "Explain check", "rubric decides; unsure goes to a person")]
b = f"""
    <div id="s14-t" class="title" style="top:100px">{W("Code computes every score.")}</div>
    <div id="s14-t2" class="title" style="top:200px">{W("{The LLM never sets one}")}</div>"""
for i, (n, nm, d) in enumerate(nodes):
    b += f"""
    <div id="s14-n{i}" class="node" style="left:{110 + i * 345}px"><div class="nn">{n}</div><div class="nm">{nm}</div><div class="nd">{d}</div></div>"""
b += f"""
    <div id="s14-st" class="stack">{W("Next.js PWA  →  FastAPI  →  PostgreSQL + skills graph  →  LLM adapter")}</div>
    <div id="s14-st2" class="stack s2" data-hold>{W("PyMuPDF · tree-sitter · Judge0 sandbox · IRT engine · Bangla + English")}</div>"""
scenes.append(scene("s14", 13, b, """
    #root .acc { color:#2dd4bf; }
    .node { position:absolute; top:360px; width:315px; height:330px; border-radius:24px; background:rgba(255,255,255,.07); border:2px solid rgba(94,234,212,.35); padding:30px 28px; }
    .nn { width:56px; height:56px; border-radius:50%; background:#2dd4bf; color:#061727; font-weight:900; font-size:30px; display:flex; align-items:center; justify-content:center; margin-bottom:20px; }
    .nm { font-size:36px; font-weight:900; letter-spacing:-0.01em; margin-bottom:12px; }
    .nd { font-size:28px; color:#b6c6d6; line-height:1.35; }
    .stack { position:absolute; left:0; right:0; top:770px; text-align:center; font-size:38px; font-weight:700; white-space:pre; }
    .stack .w { margin:0 .08em; }
    .s2 { top:850px; font-family:'JetBrains Mono', monospace; font-size:30px; font-weight:400; color:#9fb3c8; }
""", """
    fadeIn(S("ground"), 0, 0.45);
    wIn(S("t .w"), 0.3); wIn(S("t2 .w"), 1.1, 0.1);
    [0,1,2,3,4].forEach(i => tl.fromTo(S("n"+i), { opacity: 0, x: -60, filter: "blur(12px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }, 2.4 + i * 0.6));
    wIn(S("st .w"), 6.4, 0.09);
    wIn(S("st2 .w"), 7.8, 0.05);
    tl.to([S("n0"), S("n1"), S("n2"), S("n3"), S("n4")], { opacity: 0, filter: "blur(8px)", duration: 0.25, stagger: 0.03, ease: "power3.in" }, 12.6);
    wOut([S("t .w"), S("t2 .w"), S("st .w"), S("st2 .w")], 12.7);
""", dark=True))

# ---------------- s15 SDG (20 s) ----------------
scenes.append(scene("s15", 20, f"""
    <div id="s15-tile" class="tile"><div class="tg">SDG</div><div class="tn">4.4</div><div class="tq">Quality Education</div></div>
    <div id="s15-a" class="blk" data-hold style="top:200px"><div class="k">Target 4.4</div><div class="v">{W("More youth and adults with relevant skills for jobs and decent work")}</div></div>
    <div id="s15-b" class="blk" data-hold style="top:440px"><div class="k">Indicator 4.4.1</div><div class="v">{W("Share of youth and adults with ICT skills, by type of skill")}</div></div>
    <div id="s15-c" class="blk" data-hold style="top:680px"><div class="k">SkillLoop measures it</div><div class="v strong">{W("{Proven} ICT skill, by type, for every student")}</div></div>
    <div id="s15-d" class="sub left" data-hold style="top:900px;left:720px">{W("Also SDG 8.6: fewer young people out of work and study")}</div>
""", """
    .tile { position:absolute; left:130px; top:250px; width:480px; height:480px; border-radius:32px; background:#c5192d; color:#fff; padding:44px; box-shadow:0 30px 80px rgba(197,25,45,.3); }
    .tg { font-size:44px; font-weight:900; letter-spacing:.06em; } .tn { font-size:200px; font-weight:900; letter-spacing:-0.05em; line-height:1; margin:10px 0; }
    .tq { font-size:38px; font-weight:700; text-transform:uppercase; letter-spacing:.04em; }
    .blk { position:absolute; left:720px; width:1100px; }
    .k { font-size:32px; font-weight:900; color:#0d9488; text-transform:uppercase; letter-spacing:.08em; margin-bottom:10px; }
    .v { font-size:46px; font-weight:700; letter-spacing:-0.01em; line-height:1.2; } .v .w { margin:0 .1em 0 0; }
    .strong { font-size:54px; font-weight:900; }
    #s15-d .w { margin:0 .1em 0 0; }
""", """
    tl.fromTo(S("tile"), { opacity: 0.2, scale: 0.85, rotation: -4, filter: "blur(10px)" }, { opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.8, ease: "expo.out" }, 0.0);
    tl.fromTo(S("a .k"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.0); wIn(S("a .w"), 1.3);
    tl.fromTo(S("b .k"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 5.8); wIn(S("b .w"), 6.1);
    tl.fromTo(S("c .k"), { opacity: 0 }, { opacity: 1, duration: 0.3 }, 10.6); wIn(S("c .w"), 10.9, 0.1);
    wIn(S("d .w"), 15.2);
    tl.to([S("tile"), S("a"), S("b"), S("c"), S("d")], { opacity: 0, filter: "blur(8px)", duration: 0.25, stagger: 0.03, ease: "power3.in" }, 19.65);
"""))

# ---------------- s16 launch (10 s) ----------------
stops = [("Dec 2026", "Working prototype, first pilot department"),
         ("Q1 2027", "1 department, 10 firms, first attainment report"),
         ("2027", "5 departments, about 3,000 students"),
         ("2028", "Beyond CSE, LMS integrations")]
b = f"""
    <div id="s16-t" class="title" style="top:100px">{W("Launch and {growth}")}</div>
    <div class="track"><i id="s16-line"></i></div>"""
for i, (d, tx) in enumerate(stops):
    x = 140 + i * 430
    b += f"""
    <div id="s16-s{i}" class="stop" style="left:{x}px"><div class="sd">{d}</div><div class="sdot"></div><div class="st">{tx}</div></div>"""
prices = [("Students", "Free"), ("Departments", "Tk 400 / student / year"), ("Employers", "Tk 5,000 / month")]
b += '<div id="s16-pr" class="prices" data-hold>' + "".join(f'<div id="s16-p{i}" class="card pc"><span>{a}</span><b>{v}</b></div>' for i, (a, v) in enumerate(prices)) + "</div>"
scenes.append(scene("s16", 10, b, """
    .track { position:absolute; left:160px; right:160px; top:430px; height:8px; background:#e2e8ee; border-radius:4px; }
    .track i { display:block; height:100%; width:100%; background:#0d9488; border-radius:4px; transform-origin:left; }
    .stop { position:absolute; top:300px; width:400px; }
    .sd { font-size:46px; font-weight:900; letter-spacing:-0.02em; height:100px; }
    .sdot { width:44px; height:44px; border-radius:50%; background:#fff; border:8px solid #0d9488; margin:-2px 0 30px; }
    .st { font-size:32px; line-height:1.3; color:#33495a; padding-right:20px; }
    .prices { position:absolute; left:130px; right:130px; top:760px; display:flex; gap:30px; }
    .pc { flex:1; padding:28px 34px; display:flex; flex-direction:column; gap:6px; }
    .pc span { font-size:28px; color:#5b7083; font-weight:700; text-transform:uppercase; letter-spacing:.06em; } .pc b { font-size:40px; font-weight:900; letter-spacing:-0.01em; }
""", """
    wIn(S("t .w"), 0.15);
    tl.fromTo(S("line"), { scaleX: 0 }, { scaleX: 1, duration: 2.4, ease: "power2.inOut" }, 0.6);
    [0,1,2,3].forEach(i => tl.fromTo(S("s"+i), { opacity: 0, y: 20, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }, 0.8 + i * 0.6));
    [0,1,2].forEach(i => cardIn(S("p"+i), 4.6 + i * 0.3));
    tl.to([S("s0"), S("s1"), S("s2"), S("s3"), S("pr")], { opacity: 0, filter: "blur(8px)", duration: 0.25, ease: "power3.in" }, 9.7);
    wOut(S("t .w"), 9.7);
    tl.to(".track", { opacity: 0, duration: 0.25 }, 9.7);
"""))

# ---------------- s17 end card (5 s, dark) ----------------
scenes.append(scene("s17", 5, f"""
    <div id="s17-lock" class="lock"><span id="s17-logo">{LOGO.format(s=140)}</span><span id="s17-name">SkillLoop <b>AI</b></span></div>
    <div id="s17-tag" class="tag">{C("From claimed to proven", "ch")}<span id="s17-caret" class="caret">|</span></div>
    <div id="s17-url" class="url">skillloop-ai.vercel.app</div>
    <div id="s17-team" class="foot2">{html.escape(TEAM)} · CSE, Comilla University · Aethermind 2026</div>
    <div id="s17-ai" class="foot2 ai">Made with AI tools (Claude, HyperFrames) · product screens are the team's static mockup</div>
    <div id="s17-mu" class="foot2 ai mu">Music: “Wallpaper” by Kevin MacLeod (incompetech.com), CC BY 4.0</div>
""", """
    .lock { position:absolute; left:0; right:0; top:290px; display:flex; align-items:center; justify-content:center; gap:36px; }
    #s17-logo { display:inline-block; } #s17-name { font-size:140px; font-weight:900; letter-spacing:-0.04em; display:inline-block; }
    #s17-name b { color:#2dd4bf; }
    .tag { position:absolute; left:0; right:0; top:500px; text-align:center; font-size:64px; font-weight:700; letter-spacing:-0.01em; }
    .caret { color:#2dd4bf; margin-left:4px; }
    .url { position:absolute; left:0; right:0; top:640px; text-align:center; font-family:'JetBrains Mono', monospace; font-size:44px; color:#5eead4; }
    .foot2 { position:absolute; left:0; right:0; top:820px; text-align:center; font-size:30px; color:#b6c6d6; }
    .ai { top:870px; font-size:28px; color:#8aa0b6; } .mu { top:920px; }
""", """
    fadeIn(S("ground"), 0, 0.35);
    tl.fromTo(S("logo"), { opacity: 0, scale: 0.3, rotation: -120 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.7, ease: "expo.out" }, 0.1);
    tl.fromTo(S("name"), { opacity: 0, clipPath: "inset(0 100% 0 0)" }, { opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power3.out" }, 0.45);
    tl.fromTo(S("tag .ch"), { opacity: 0 }, { opacity: 1, duration: 0.01, stagger: 0.045 }, 1.1);
    tl.fromTo(S("caret"), { opacity: 1 }, { opacity: 0, duration: 0.01, repeat: 7, yoyo: true, repeatDelay: 0.4 }, 1.0);
    tl.fromTo(S("url"), { opacity: 0, filter: "blur(8px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.3, ease: "power4.out" }, 2.3);
    tl.fromTo([S("team"), S("ai"), S("mu")], { opacity: 0 }, { opacity: 1, duration: 0.4, stagger: 0.2 }, 1.3);
""", dark=True))


# ---------------- sound effects (bundled Pixabay SFX) ----------------
DUR = {"whoosh":0.57,"whoosh-short":0.57,"whoosh-cinematic":5.5,"pop":0.72,"click":0.37,"click-soft":0.37,"key-press":0.43,"typing":1.54,"riser":10.0,"impact-bass-1":2.1,"impact-bass-2":2.6}
fx = []
wh = ["whoosh","whoosh-short"]
for i,t in enumerate([6.0, 23.0, 37.0, 51.4, 64.4, 75.0, 112.4, 124.3, 145.0, 165.0]): fx.append((t, wh[i % 2], 0.55, 0))
fx += [(16.0, "whoosh-cinematic", 0.45, 0), (132.0, "whoosh-cinematic", 0.45, 0), (95.3, "whoosh-short", 0.5, 0)]
fx += [(3.7, "pop", 0.6, 0), (31.8, "impact-bass-2", 0.55, 0)]
fx += [(23.9 + i*0.25, "pop", 0.45, 0) for i in range(3)]
fx += [(38.4 + i*1.7, "pop", 0.4, 0) for i in range(4)]
fx += [(52.4 + d, "key-press", 0.5, 0) for d in [0, 1.4, 2.7, 5.4, 6.9, 8.3]]
fx += [(88.4, "typing", 0.45, 0), (89.95, "typing", 0.45, 0), (91.75, "click", 0.7, 0)]
fx += [(92.0 + i*0.4, "click-soft", 0.5, 0) for i in range(5)]
fx += [(94.1, "pop", 0.55, 0), (96.8, "typing", 0.35, 0), (98.4, "pop", 0.5, 0), (99.5, "typing", 0.35, 0), (101.1, "pop", 0.5, 0)]
fx += [(103.25, "riser", 0.5, 1.0), (105.75, "impact-bass-1", 0.7, 0)]
fx += [(119.9, "pop", 0.45, 0), (175.1, "impact-bass-2", 0.6, 0), (176.1, "typing", 0.3, 0)]
fx.sort()
audio = """
      <audio id="bgm" class="clip" src="assets/music/wallpaper.mp3" data-start="0" data-duration="180" data-media-start="0" data-volume="0.32" data-fade-in="0.3" data-fade-out="3" data-track-index="9"></audio>"""
lanes_end = []
for n, (t, name, vol, ms) in enumerate(fx):
    d = min(DUR[name] - ms, 2.5 if name == "riser" else DUR[name])
    lane = next((i for i, e in enumerate(lanes_end) if e <= t), None)
    if lane is None: lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = t + d
    audio += f"""
      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t:.2f}" data-duration="{d:.2f}" data-media-start="{ms}" data-volume="{vol}" data-track-index="{2 + lane}"></audio>"""

# ---------------- index.html ----------------
t = 0
hosts = ""
for sid, dur in scenes:
    hosts += f"""
      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{t}" data-duration="{dur}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>"""
    t += dur
assert t == 180, t
index = f"""<!doctype html>
<html lang="en" data-composition-variables='[{{"id":"color-ink","type":"color","label":"Text","default":"#0f2a3d"}},{{"id":"color-accent","type":"color","label":"Accent","default":"#0d9488"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #ffffff; }}
      #root {{ position: relative; width: 100%; height: 100%; font-family: Inter, sans-serif; }}
      .ground-light {{ position:absolute; inset:0; background:
        radial-gradient(60% 70% at 100% 100%, rgba(37,99,235,.50), rgba(37,99,235,0) 70%),
        radial-gradient(45% 55% at 0% 0%, rgba(45,212,191,.28), rgba(45,212,191,0) 70%), #ffffff; }}
      .ground-dark {{ position:absolute; inset:0; background:
        radial-gradient(70% 80% at 50% 125%, rgba(37,99,235,.60), rgba(37,99,235,0) 70%),
        radial-gradient(45% 55% at 0% 0%, rgba(13,148,136,.35), rgba(13,148,136,0) 70%), #061727; }}
      .title {{ position:absolute; left:96px; right:96px; text-align:center; font-size:76px; font-weight:700; letter-spacing:-0.02em; line-height:1.15; }}
      .title.left, .sub.left {{ text-align:left; left:130px; }}
      .sub {{ position:absolute; left:96px; right:96px; text-align:center; font-size:38px; font-weight:400; color:#33495a; line-height:1.3; }}
      .sub.big {{ font-size:48px; font-weight:700; color:#0f2a3d; }}
      .src {{ position:absolute; left:96px; right:96px; text-align:center; font-family:'JetBrains Mono', monospace; font-size:30px; color:#5b7083; }}
      .w {{ display:inline-block; margin:0 .11em; }}
      .acc {{ color:#0d9488; }}
      .card {{ background:#ffffff; border:1px solid #e2e8ee; border-radius:24px; box-shadow:0 8px 40px rgba(15,42,61,.12); }}
      .pill {{ display:inline-flex; align-items:center; font-size:28px; font-weight:900; letter-spacing:.06em; padding:10px 22px; border-radius:999px; white-space:nowrap; }}
      .pill.big {{ font-size:44px; padding:16px 34px; }}
      .pill.claimed {{ color:#475569; background:#f1f5f9; border:2px solid #cbd5e1; }}
      .pill.exposed {{ color:#1d4ed8; background:#dbeafe; }}
      .pill.evidenced {{ color:#0f766e; background:#ccfbf1; }}
      .pill.proven {{ color:#15803d; background:#dcfce7; }}
      .pill.unknown {{ color:#7e22ce; background:#f3e8ff; }}
      .pill.gap {{ color:#b91c1c; background:#fee2e2; }}
      .pill.assess {{ color:#92400e; background:#fef3c7; }}
      #s01-stamp {{ position:absolute; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="180" data-width="1920" data-height="1080">{hosts}{audio}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.set({{}}, {{}}, 180);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(P + "/index.html", "w").write(index)
print("ok", len(scenes), "scenes,", t, "s")
