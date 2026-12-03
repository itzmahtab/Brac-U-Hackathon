// SkillLoop AI static mockup. Hash-routed, client-side only, sample data from data.js.
// The "run tests" and "explain check" steps are simulated with timers to show the flow.
(function () {
  const D = window.SL;
  const app = document.getElementById("app");
  const state = { filter: "all", role: "backend", step: 0, proved: false, whatIf: false, minLevel: "proven", skill: "all" };

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const pill = (lvl, text) => `<span class="pill ${lvl}">${esc(text || (D.levels[lvl] ? D.levels[lvl].label : lvl))}</span>`;

  function toast(msg) {
    let t = document.querySelector(".toast");
    if (!t) { t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
    t.textContent = msg; t.classList.add("show");
    clearTimeout(toast._t); toast._t = setTimeout(() => t.classList.remove("show"), 2600);
  }

  function skills() {
    return D.student.skills.map((s) =>
      s.id === "sql" && state.proved ? { ...s, level: "proven", lv: 3, src: "task #142 · rubric v1.2 · hidden tests 5/5" } : s);
  }

  // ---------------- landing ----------------
  function landing() {
    const rungs = ["claimed", "exposed", "evidenced", "proven"].map((k) => `
      <div class="rung">${pill(k)}<div class="desc">${esc(D.levels[k].desc)}</div><div class="w">${D.levels[k].weight.toFixed(1)}</div></div>`).join("");
    return `
    <section class="hero fade-in">
      <div>
        <div class="eyebrow">Aethermind 2026 · Education · SDG 4.4</div>
        <h1>From <em>claimed</em> to <em>proven</em> skills.</h1>
        <p class="lead">A CV that says “Python, SQL, React” is only a claim. SkillLoop AI collects evidence for each skill from courses, the student's own code and short auto-graded tasks, and cites the source for every one.</p>
        <div class="row">
          <a class="btn accent" href="#/student">Try the student demo →</a>
          <a class="btn ghost" href="#/department">Department view</a>
        </div>
        <div class="stats">
          <div class="stat"><b>13.5%</b><span>unemployment among tertiary-educated people, 2024 (BBS LFS)</span></div>
          <div class="stat"><b>~40%</b><span>of IT-sector positions vacant, per BASIS (The Daily Star)</span></div>
          <div class="stat"><b>2–3 yrs</b><span>experience asked even for entry-level roles</span></div>
        </div>
      </div>
      <div class="card">
        <div class="eyebrow">The evidence ladder</div>
        <p class="small muted">Each skill climbs as stronger evidence appears. The number is the evidence weight.</p>
        <div class="ladder">${rungs}</div>
        <p class="small muted" style="margin:12px 0 0">Unknown is never scored as zero. Readiness and coverage are always shown separately.</p>
      </div>
    </section>

    <section class="section">
      <h2>Three users, each missing one piece of trustworthy information</h2>
      <div class="grid g3 who">
        <div class="card"><div class="q">“Which gaps actually matter?”</div><h3>Students</h3><p class="small muted">Free. A Skill Passport with sources, a role-gap plan that fits their week, and 15-minute proof tasks.</p><a class="btn ghost" href="#/student">Open passport</a></div>
        <div class="card"><div class="q">“Are outcomes attained, and relevant?”</div><h3>Departments</h3><p class="small muted">Taught vs proven for each course, a draft CO/PO attainment report for BAETE, and a curriculum what-if.</p><a class="btn ghost" href="#/department">Open cohort view</a></div>
        <div class="card"><div class="q">“Who can actually do it?”</div><h3>Employers</h3><p class="small muted">Search shared passports by proven level, open the evidence, and send a practical challenge.</p><a class="btn ghost" href="#/employer">Search candidates</a></div>
      </div>
    </section>

    <section class="section">
      <h2>The closed loop</h2>
      <div class="loop">
        <span>Import CV, transcript, GitHub</span><i>→</i><span>Skill Passport</span><i>→</i><span>Role gap and plan</span><i>→</i><span>Prove it</span><i>→</i><span>Share</span><i>→</i><span>Department attainment</span><i>→</i><span>Curriculum change</span><i>↺</i>
      </div>
      <p class="muted small" style="margin-top:12px">Code computes every score. The language model extracts and explains, and never sets a score.</p>
    </section>`;
  }

  // ---------------- student ----------------
  function studentTabs(active) {
    const t = [["passport", "Skill Passport", "#/student"], ["gap", "Role gap", "#/student/gap"], ["prove", "Prove it", "#/student/prove"]];
    return `<div class="tabs" role="tablist">${t.map(([k, l, h]) => `<a role="tab" href="${h}" class="${k === active ? "on" : ""}" aria-selected="${k === active}">${l}</a>`).join("")}</div>`;
  }
  function studentHeader(active) {
    const s = D.student;
    return `<div class="spread" style="margin-bottom:18px">
      <div class="profile"><div class="avatar">${s.initials}</div><div><h2 style="margin:0">${esc(s.name)}</h2><div class="muted small">${esc(s.program)} · ${esc(s.university)}</div></div></div>
      ${studentTabs(active)}</div>`;
  }

  function passport() {
    const list = skills();
    const counts = list.reduce((a, s) => (a[s.level] = (a[s.level] || 0) + 1, a), {});
    const shown = state.filter === "all" ? list : list.filter((s) => s.level === state.filter);
    const order = { proven: 0, evidenced: 1, exposed: 2, claimed: 3, unknown: 4 };
    shown.sort((a, b) => order[a.level] - order[b.level]);
    const withEv = list.filter((s) => s.level === "evidenced" || s.level === "proven").length;
    const f = ["all", "proven", "evidenced", "exposed", "claimed", "unknown"];
    return `${studentHeader("passport")}
    <div class="grid side fade-in">
      <div class="card">
        <div class="spread"><h3 style="margin:0">Skill Passport</h3><span class="muted small">${list.length} skills · ${withEv} with code or task evidence</span></div>
        <div class="filter" role="group" aria-label="Filter by level">${f.map((k) => `<button data-filter="${k}" class="${state.filter === k ? "on" : ""}">${k === "all" ? "All" : (D.levels[k] ? D.levels[k].label : "Unknown")}${k !== "all" ? ` · ${counts[k] || 0}` : ""}</button>`).join("")}</div>
        <div>${shown.map((s) => `
          <div class="skill"><div class="nm">${esc(s.name)} ${s.lv ? `<span class="muted small">L${s.lv}</span>` : ""}</div>${pill(s.level)}<div class="src">${esc(s.src)}</div></div>`).join("") || `<p class="muted small" style="padding:12px 0">No skills at this level yet.</p>`}
        </div>
      </div>
      <div class="stack">
        <div class="card">
          <h3>Imported sources</h3>
          ${D.student.sources.map((x) => `<div class="source"><div class="ic">${x.type === "GitHub" ? "GH" : x.type.slice(0, 2).toUpperCase()}</div><div><div style="font-weight:600;font-size:14px">${esc(x.name)}</div><div class="muted small">${esc(x.detail)}</div></div></div>`).join("")}
          <button class="btn ghost" style="width:100%;margin-top:10px" data-toast="Upload is disabled in the static mockup.">+ Add a source</button>
        </div>
        <div class="card">
          <h3>Share your passport</h3>
          <p class="small muted">A verified link shows each skill with its level and source. You choose what's visible.</p>
          <button class="btn" style="width:100%" data-toast="Sample link copied: skillloop.ai/p/rafi-sample">Copy verified link</button>
        </div>
        ${state.proved ? "" : `<div class="card" style="border-color:#fde68a;background:#fffbeb"><b>Next best step</b><p class="small" style="margin:4px 0 10px">SQL joins is only claimed. A 15-minute task can prove it.</p><a class="btn accent" href="#/student/prove">Prove SQL joins</a></div>`}
      </div>
    </div>`;
  }

  function gap() {
    const r = D.roles.find((x) => x.id === state.role);
    const readiness = r.id === "backend" && state.proved ? r.readiness + 9 : r.readiness;
    const coverage = r.id === "backend" && state.proved ? r.coverage + 12 : r.coverage;
    const label = { assess: "Assess next", gap: "Gap", unknown: "Unknown", ok: "Met" };
    const gaps = r.gaps.map((g) => g.skill === "SQL joins" && state.proved ? { ...g, status: "ok", note: "Proven L3 via task #142." } : g);
    const hrs = gaps.filter((g) => g.status !== "ok").reduce((a, g) => a + g.hrs, 0);
    return `${studentHeader("gap")}
    <div class="grid side fade-in">
      <div class="card">
        <div class="spread"><h3 style="margin:0">${esc(r.name)}</h3><span class="muted small">Requirements from ${r.posts} sample Dhaka job posts</span></div>
        <div class="grid g2" style="margin:16px 0 8px">
          <div class="meter"><div class="spread"><span class="small">Readiness <span class="muted">(skills with evidence)</span></span><b>${readiness}%</b></div><div class="bar"><i style="width:${readiness}%"></i></div></div>
          <div class="meter"><div class="spread"><span class="small">Coverage <span class="muted">(share of role with evidence)</span></span><b>${coverage}%</b></div><div class="bar"><i style="width:${coverage}%;background:var(--exposed)"></i></div></div>
        </div>
        <div>${gaps.map((g, i) => `
          <div class="gap-row"><div class="n">${i + 1}</div><div><div style="font-weight:600">${esc(g.skill)}</div><div class="muted small">${esc(g.note)}</div></div>
          <div style="text-align:right">${pill(g.status, label[g.status])}${g.status === "assess" ? `<div style="margin-top:6px"><a class="small" href="#/student/prove">Start task →</a></div>` : ""}</div></div>`).join("")}
        </div>
      </div>
      <div class="stack">
        <div class="card">
          <h3>Target role</h3>
          <div class="role-pick">${D.roles.map((x) => `<button data-role="${x.id}" class="${x.id === state.role ? "on" : ""}"><b>${esc(x.name)}</b><div class="muted small">${x.posts} posts</div></button>`).join("")}</div>
        </div>
        <div class="card">
          <h3>Your plan</h3>
          <p class="small muted">Ordered by prerequisites, sized to ${D.student.hoursPerWeek} hrs/week.</p>
          <div class="spread"><span>Estimated effort</span><b>${hrs.toFixed(1)} hrs</b></div>
          <div class="spread"><span>Weeks at your pace</span><b>${Math.max(1, Math.ceil(hrs / D.student.hoursPerWeek))}</b></div>
        </div>
      </div>
    </div>`;
  }

  function prove() {
    const t = D.task;
    const stepNames = ["Task", "Hidden tests", "Explain your code", "Result"];
    const steps = `<div class="steps">${stepNames.map((n, i) => `<span class="${i === state.step ? "on" : i < state.step ? "done" : ""}">${i + 1}. ${n}</span>`).join("")}</div>`;
    let body = "";
    if (state.step <= 1) {
      body = `
      <div class="grid side">
        <div class="card">
          <div class="spread"><h3 style="margin:0">Prove: ${esc(t.skill)}</h3><span class="muted small">${t.minutes} min · task #${t.id}</span></div>
          <p style="margin-top:10px">${esc(t.prompt)}</p>
          <div class="muted small mono" style="margin-bottom:10px">${t.schema.map(esc).join("<br>")}</div>
          <label class="small muted" for="sqlbox">Your query</label>
          <textarea id="sqlbox" class="code" spellcheck="false" ${state.step === 1 ? "readonly" : ""}>${esc(t.starter)}</textarea>
          <div class="row" style="margin-top:12px"><button class="btn accent" id="runTests" ${state.step === 1 ? "disabled" : ""}>Run hidden tests</button><span class="muted small">Runs in a sandbox in the real product. Simulated here.</span></div>
        </div>
        <div class="card">
          <h3>Hidden tests</h3>
          <div id="tests">${t.tests.map((x) => `<div class="test"><span class="dot"></span>${esc(x)}</div>`).join("")}</div>
          <p class="small muted" style="margin-top:10px">The test cases are hidden so a correct answer can't be copied in.</p>
        </div>
      </div>`;
    } else if (state.step === 2) {
      body = `
      <div class="card">
        <h3>Explain your code</h3>
        <p class="small muted">Two questions about your own submission. A rubric decides pass or flag; anything uncertain goes to a person to review.</p>
        <div class="stack">${t.explain.map((e, i) => `
          <div class="qa"><b>${i + 1}. ${esc(e.q)}</b><textarea aria-label="Answer ${i + 1}">${esc(e.a)}</textarea><div class="small" id="qa${i}" style="margin-top:6px"></div></div>`).join("")}
        </div>
        <div class="row" style="margin-top:14px"><button class="btn accent" id="submitExplain">Submit answers</button></div>
      </div>`;
    } else {
      body = `
      <div class="result fade-in">
        <div class="eyebrow" style="color:#15803d">Skill updated</div>
        <h3>SQL joins · Proven L3</h3>
        <p class="small" style="color:#14532d">Hidden tests 5/5 · explain check passed · task #${t.id} · rubric ${t.rubric}</p>
        <div class="row" style="justify-content:center;margin-top:12px">${pill("claimed")}<span>→</span>${pill("proven")}</div>
        <div class="row" style="justify-content:center;margin-top:18px"><a class="btn" href="#/student">See updated passport</a><a class="btn ghost" href="#/student/gap">See role gap</a></div>
      </div>`;
    }
    return `${studentHeader("prove")}<div class="fade-in">${steps}${body}</div>`;
  }

  // ---------------- department ----------------
  function department() {
    const c = D.cohort;
    const L = c.ladder;
    const att = state.whatIf ? c.whatIf : c.attainment;
    const colors = { claimed: "var(--claimed)", exposed: "var(--exposed)", evidenced: "var(--evidenced)", proven: "var(--proven)" };
    return `
    <div class="spread" style="margin-bottom:18px">
      <div><div class="eyebrow">Department view · synthetic cohort</div><h2 style="margin:0">${esc(c.course)}</h2><div class="muted small">${c.students} students · outcome ${c.co}</div></div>
      <button class="btn" data-toast="The PDF export is a placeholder in the static mockup.">Export CO/PO report (PDF)</button>
    </div>
    <div class="grid g4 fade-in">
      <div class="card kpi"><b>${c.students}</b><span>students in cohort</span></div>
      <div class="card kpi"><b>${att}%</b><span>${c.co} attainment (draft)${state.whatIf ? " · what-if" : ""}</span></div>
      <div class="card kpi"><b>${L.proven}%</b><span>skills at Proven</span></div>
      <div class="card kpi"><b>1</b><span>outcome not taught (Deployment)</span></div>
    </div>
    <div class="grid side" style="margin-top:16px">
      <div class="card">
        <h3>Taught vs proven</h3>
        <div class="tablewrap"><table>
          <thead><tr><th>Skill</th><th>Taught</th><th>Proven ≥ L2</th><th style="width:38%"></th></tr></thead>
          <tbody>${c.rows.map((r) => {
            const p = r.skill === "Deployment" && state.whatIf ? 42 : r.proven;
            return `<tr><td><b>${esc(r.skill)}</b></td><td>${r.skill === "Deployment" && state.whatIf ? "Lab added" : esc(r.taught)}</td><td>${p == null ? '<span class="muted">n/a</span>' : p + "%"}</td>
            <td>${p == null ? "" : `<div class="bar"><i style="width:${p}%;background:${p < 40 ? "var(--gap)" : p < 60 ? "var(--amber)" : "var(--proven)"}"></i></div>`}</td></tr>`;
          }).join("")}</tbody>
        </table></div>
      </div>
      <div class="stack">
        <div class="card">
          <h3>Evidence mix</h3>
          <div class="stackbar">${Object.keys(colors).map((k) => `<i style="width:${L[k]}%;background:${colors[k]}">${L[k]}%</i>`).join("")}</div>
          <div class="legend">${Object.keys(colors).map((k) => `<span style="--c:${colors[k]}">${D.levels[k].label}</span>`).join("")}</div>
        </div>
        <div class="card">
          <h3>Curriculum what-if</h3>
          <label class="switch"><input type="checkbox" id="whatIf" ${state.whatIf ? "checked" : ""}> <span>Add a 2-week deployment lab</span></label>
          <p class="small muted" style="margin-top:10px">Projected ${c.co} coverage: <b>${c.attainment}% → ${c.whatIf}%</b>. Projection from sample data; a real estimate needs a cohort's evidence.</p>
        </div>
      </div>
    </div>`;
  }

  // ---------------- employer ----------------
  function employer() {
    const list = D.candidates.filter((c) => state.skill === "all" || c.proven.some((p) => p.startsWith(state.skill)));
    const skillsAll = ["SQL joins", "Python", "REST", "Docker", "Unit testing", "Git"];
    return `
    <div class="spread" style="margin-bottom:18px">
      <div><div class="eyebrow">Employer view</div><h2 style="margin:0">Find freshers by proven skill</h2><div class="muted small">Only passports students chose to share. Names hidden until they accept a challenge.</div></div>
    </div>
    <div class="card fade-in">
      <div class="search">
        <select id="roleSel" aria-label="Role"><option>Junior Backend Developer</option><option>Junior Frontend Developer</option><option>Junior Data Analyst</option></select>
        <select id="skillSel" aria-label="Must have proven skill"><option value="all">Any proven skill</option>${skillsAll.map((s) => `<option ${state.skill === s ? "selected" : ""}>${s}</option>`).join("")}</select>
        <select aria-label="Minimum level"><option>Proven only</option><option>Evidenced or higher</option></select>
      </div>
    </div>
    <div class="grid g2" style="margin-top:16px">${list.map((c) => `
      <div class="card cand fade-in">
        <div><b>${esc(c.name)}</b><div class="muted small">${esc(c.uni)}</div></div>
        <div style="text-align:right"><b style="font-size:20px">${c.readiness}%</b><div class="muted small">readiness · ${c.coverage}% coverage</div></div>
        <div class="tags" style="grid-column:1/-1">${c.proven.map((p) => pill("proven", p)).join("")}</div>
        <div class="row" style="grid-column:1/-1"><button class="btn ghost" data-toast="Evidence view: each skill opens its task, tests and rubric.">Open evidence</button><button class="btn" data-toast="Challenge sent (simulated).">Send challenge</button></div>
      </div>`).join("") || `<div class="card muted">No shared passports match this filter.</div>`}
    </div>
    <div class="card" style="margin-top:16px"><div class="spread"><div><b>Employer plan</b><div class="muted small">Tk 5,000 a month for proven-level search · Tk 25,000 per campus drive</div></div><span class="pill assess">Planned pricing</span></div></div>`;
  }

  // ---------------- router ----------------
  const routes = {
    "": landing, "/": landing,
    "/student": passport, "/student/gap": gap, "/student/prove": prove,
    "/department": department, "/employer": employer
  };

  function render() {
    const path = location.hash.replace(/^#/, "") || "/";
    const view = routes[path] || landing;
    if (path === "/student/prove" && state.step === 3 && !state.proved) state.step = 0;
    app.innerHTML = view();
    document.querySelectorAll("[data-nav]").forEach((a) => a.classList.toggle("active", path.startsWith("/" + a.dataset.nav)));
    const titles = { "/student": "Skill Passport", "/student/gap": "Role gap", "/student/prove": "Prove it", "/department": "Department", "/employer": "Employer" };
    document.title = (titles[path] ? titles[path] + " · " : "") + "SkillLoop AI";
  }

  window.addEventListener("hashchange", () => { render(); window.scrollTo(0, 0); app.focus({ preventScroll: true }); });

  app.addEventListener("click", (e) => {
    const el = e.target.closest("button, [data-toast]");
    if (!el) return;
    if (el.dataset.toast) return toast(el.dataset.toast);
    if (el.dataset.filter) { state.filter = el.dataset.filter; return render(); }
    if (el.dataset.role) { state.role = el.dataset.role; return render(); }
    if (el.id === "runTests") return runTests();
    if (el.id === "submitExplain") return submitExplain();
  });
  app.addEventListener("change", (e) => {
    if (e.target.id === "whatIf") { state.whatIf = e.target.checked; render(); }
    if (e.target.id === "skillSel") { state.skill = e.target.value; render(); }
  });

  function runTests() {
    state.step = 1; render();
    const rows = [...document.querySelectorAll("#tests .test")];
    rows.forEach((r, i) => {
      setTimeout(() => r.classList.add("run"), i * 380);
      setTimeout(() => { r.classList.remove("run"); r.classList.add("pass"); r.querySelector(".dot").textContent = "✓"; }, i * 380 + 340);
    });
    setTimeout(() => { toast("Hidden tests 5/5 passed"); state.step = 2; render(); }, rows.length * 380 + 600);
  }

  function submitExplain() {
    D.task.explain.forEach((_, i) => {
      setTimeout(() => { const n = document.getElementById("qa" + i); if (n) n.innerHTML = '<span class="pill ok">Pass</span> <span class="muted">matches rubric points 1 and 2</span>'; }, 400 + i * 400);
    });
    setTimeout(() => { state.step = 3; state.proved = true; render(); }, 1500);
  }

  render();
})();
