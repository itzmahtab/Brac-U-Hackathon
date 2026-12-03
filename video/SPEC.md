# SPEC · SkillLoop AI · Aethermind 2026 Round 1 pitch

GOAL:    A judge finishes knowing the team, the problem (skills can't be verified), how SkillLoop turns a claimed skill into a proven one, how it's built, the SDG 4.4 link and the launch plan.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps
TIME:    180 s x 30 = 5400 frames. Rulebook plan: 0:00–0:30 team + problem · 0:30–2:25 how it works + tech · 2:25–2:45 SDG 4.4 · 2:45–3:00 launch plan.
STORY:   Storyline A "Line 14": the word SQL on a CV is a grey claim, and the film proves it on screen.
REF:     Person's reference film (an AI SaaS launch video), used for its grammar only:
         - measured: white ground with large blue blooms in the corners; dark navy panels for "the system working"; titles 40–90 px with hero words ~200 px; one bracketed accent word ("{ learning }", "[ Reusable knowledge ]"); per-word blur-in titles; real UI panels; typewriter end card on a dark-to-blue ground with a URL.
         - guessed: shots of about 2–4 s; music-driven with no voice.
LOOK:    light world: #ffffff + radial bloom rgba(37,99,235,.50) bottom-right 60%×70% + rgba(45,212,191,.28) top-left.
         dark world: #061727 + radial rgba(37,99,235,.55) from below + rgba(13,148,136,.35) top-left.
         ink #0f2a3d, muted #5b7083; accent teal #0d9488 (dark: #2dd4bf), only on the bracketed word, "proven" and the payoff.
         Level colours from the product: claimed #64748b, exposed #2563eb, evidenced #0d9488, proven #16a34a.
         Inter 700/900 for titles (64–120 px, hero 220–260 px, tracking -2%), Inter 400 for body (32–44 px), JetBrains Mono for code and sources (28–34 px).
         Medium: the product's own UI (cards with a 1 px #e2e8ee border, 14–24 px radius, shadow 0 8 40 rgba(15,42,61,.12)).
OBJECTS: CV card (name block, a "Skills" line, line numbers); Skill Passport row; meters; SQL editor; hidden-test list; level pill; department table; candidate cards; pipeline nodes; SDG tile (drawn, not the official icon); roadmap line.
MOTION:  titles per word: blur 6→0 and opacity in 0.13 s, 0.067 s apart; exits blur 8 px in 0.2 s, power3.in.
         Cards arrive with expo.out 0.6 s; camera and colour floods power2.inOut 0.4–0.6 s; springs back.out(1.4) only on avatars and pills.
SHOTS:   s01 0–6 hook CVs · s02 6–16 three numbers · s03 16–23 "it's evidence" (dark) · s04 23–30 team · s05 30–37 Meet SkillLoop AI · s06 37–50 ladder · s07 50–64 import + system panel · s08 64–75 passport → SQL claimed · s09 75–87 role gap · s10 87–104 prove + explain · s11 104–112 payoff CLAIMED→PROVEN · s12 112–124 department · s13 124–132 employer · s14 132–145 architecture (dark) · s15 145–165 SDG 4.4 · s16 165–175 launch + pricing · s17 175–180 end card.
BANNED:  dark void with small floating things; glow and particles; three plain cards in a row as a feature list; logo docked in a corner; titles drifting after they land; every element sliding up; KPI grids; invented UI (every product screen is the deployed mockup).
QA:      t=3, 12, 20, 27, 33, 45, 58, 70, 80, 95, 108, 118, 128, 140, 155, 170, 178: each frame readable, text ≥28 px, inside 90% safe box.
