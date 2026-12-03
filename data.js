// SAMPLE DATA ONLY. This is a static mockup for Aethermind 2026 Round 1.
// Every name, number and record below is made up to show the user flow.
// There is no backend, database, API call or AI model in this build.

window.SL = {
  levels: {
    claimed:   { label: "Claimed",   weight: 0.2, desc: "Listed on the CV or self-reported." },
    exposed:   { label: "Exposed",   weight: 0.4, desc: "Taught in a completed course, with grade and outcome." },
    evidenced: { label: "Evidenced", weight: 0.7, desc: "Found in the student's own code, with file and lines cited." },
    proven:    { label: "Proven",    weight: 1.0, desc: "Passed an auto-graded task and the \"explain your code\" check." }
  },

  student: {
    name: "Rafi Ahmed",
    initials: "RA",
    program: "BSc CSE · Final year",
    university: "Sample University",
    hoursPerWeek: 8,
    sources: [
      { type: "CV", name: "Rafi_CV_2026.pdf", detail: "17 skill mentions", ok: true },
      { type: "Transcript", name: "transcript_fall26.pdf", detail: "38 courses, 9 linked to skills", ok: true },
      { type: "GitHub", name: "github.com/rafi-sample", detail: "6 public repos scanned", ok: true }
    ],
    skills: [
      { id: "react",   name: "React",           level: "evidenced", lv: 2, src: "repo: shop-ui · src/Cart.jsx L12–48" },
      { id: "python",  name: "Python",          level: "evidenced", lv: 2, src: "repo: scraper · 3 files, 412 lines" },
      { id: "ds",      name: "Data structures", level: "exposed",   lv: 2, src: "CSE-2201 · grade A−" },
      { id: "sql",     name: "SQL joins",       level: "claimed",   lv: 1, src: "CV line 14 · no code found" },
      { id: "git",     name: "Git",             level: "evidenced", lv: 2, src: "214 commits across 6 repos" },
      { id: "oop",     name: "OOP (Java)",      level: "exposed",   lv: 2, src: "CSE-1201 · grade B+" },
      { id: "rest",    name: "REST API design", level: "exposed",   lv: 1, src: "CSE-3205 · grade B" },
      { id: "docker",  name: "Docker",          level: "claimed",   lv: 1, src: "CV line 15" },
      { id: "test",    name: "Unit testing",    level: "unknown",   lv: 0, src: "No source yet" },
      { id: "linux",   name: "Linux shell",     level: "claimed",   lv: 1, src: "CV line 16" },
      { id: "algo",    name: "Algorithms",      level: "exposed",   lv: 2, src: "CSE-2203 · grade A" }
    ]
  },

  roles: [
    {
      id: "backend", name: "Junior Backend Developer", posts: 85,
      readiness: 58, coverage: 46,
      gaps: [
        { skill: "SQL joins",        status: "assess", note: "Claimed only. A 15-min task can prove it.", hrs: 0.25 },
        { skill: "REST API design",  status: "gap",    note: "Level 2 → 3 needed. Build one CRUD service.", hrs: 6 },
        { skill: "Unit testing",     status: "unknown",note: "No evidence either way. Take the adaptive check.", hrs: 0.3 },
        { skill: "Docker",           status: "gap",    note: "Claimed only. Containerise the scraper repo.", hrs: 4 },
        { skill: "Python",           status: "ok",     note: "Evidenced L2 meets the role's L2.", hrs: 0 }
      ]
    },
    {
      id: "frontend", name: "Junior Frontend Developer", posts: 64,
      readiness: 71, coverage: 62,
      gaps: [
        { skill: "React",            status: "ok",     note: "Evidenced L2 meets the role's L2.", hrs: 0 },
        { skill: "TypeScript",       status: "unknown",note: "No evidence either way.", hrs: 0.3 },
        { skill: "Accessibility",    status: "gap",    note: "Not taught, not found in code.", hrs: 5 },
        { skill: "Unit testing",     status: "unknown",note: "Take the adaptive check.", hrs: 0.3 }
      ]
    },
    {
      id: "data", name: "Junior Data Analyst", posts: 41,
      readiness: 49, coverage: 38,
      gaps: [
        { skill: "SQL joins",        status: "assess", note: "Claimed only. A 15-min task can prove it.", hrs: 0.25 },
        { skill: "Statistics",       status: "gap",    note: "Exposed L1 → L2 needed.", hrs: 6 },
        { skill: "Python (pandas)",  status: "gap",    note: "Python evidenced, but no pandas use found.", hrs: 4 },
        { skill: "Data visualisation", status: "unknown", note: "No evidence either way.", hrs: 0.3 }
      ]
    }
  ],

  task: {
    id: 142, rubric: "v1.2", skill: "SQL joins", minutes: 15,
    prompt: "Return the names of customers who have never placed an order.",
    schema: [
      "customers(id, name, city)",
      "orders(id, cid → customers.id, total, placed_at)"
    ],
    starter: "SELECT c.name\nFROM customers c\nLEFT JOIN orders o\n  ON o.cid = c.id\nWHERE o.id IS NULL;",
    tests: [
      "Customers with zero orders are returned",
      "Customers with orders are excluded",
      "Duplicate names are handled",
      "Empty orders table returns all customers",
      "Runs under 200 ms on 10k rows"
    ],
    explain: [
      { q: "Why LEFT JOIN rather than INNER JOIN here?", a: "An inner join drops customers with no matching order, which are exactly the rows we want." },
      { q: "What happens if some orders have cid = NULL?", a: "They match no customer, so they don't affect the result; the IS NULL test is on o.id, not o.cid." }
    ]
  },

  cohort: {
    course: "CSE-3101 Database Systems", students: 112, co: "CO3",
    attainment: 61, whatIf: 78,
    rows: [
      { skill: "SQL joins",     taught: "Yes",    proven: 38 },
      { skill: "Indexing",      taught: "Yes",    proven: 55 },
      { skill: "Normalisation", taught: "Yes",    proven: 64 },
      { skill: "Transactions",  taught: "Partly", proven: 29 },
      { skill: "Deployment",    taught: "No",     proven: null }
    ],
    ladder: { claimed: 31, exposed: 34, evidenced: 21, proven: 14 }
  },

  candidates: [
    { name: "Candidate #A17", uni: "Private univ. · CSE", proven: ["SQL joins L3", "Python L3", "REST L2"], coverage: 74, readiness: 81 },
    { name: "Candidate #B04", uni: "Public univ. · CSE",  proven: ["SQL joins L3", "Docker L2"],             coverage: 61, readiness: 77 },
    { name: "Candidate #C22", uni: "Private univ. · IT",  proven: ["Python L3", "Unit testing L2"],          coverage: 58, readiness: 70 },
    { name: "Candidate #D09", uni: "Private univ. · CSE", proven: ["REST L3", "SQL joins L2", "Git L3"],      coverage: 69, readiness: 66 }
  ]
};
