# SkillLoop AI: from claimed to proven

**Aethermind 2026 · Track: Education (Edtech) · UN SDG 4.4 (secondary: 8.6)**

Graduates in Bangladesh can't prove their skills, and employers can't check them. A CV that says "Python, SQL, React" is only a claim. SkillLoop AI collects evidence for each skill, cites where it came from, and places it on an evidence ladder:

| Level | Meaning | Weight |
|---|---|---|
| Claimed | Listed on the CV or self-reported | 0.2 |
| Exposed | Taught in a completed course, with grade and outcome | 0.4 |
| Evidenced | Found in the student's own code, with file and lines cited | 0.7 |
| Proven | Passed an auto-graded task and the "explain your code" check | 1.0 |

Unknown is never scored as zero. Readiness (skills that have evidence) and coverage (how much of a role has evidence) are always shown separately.

## Live mockup

Deployed on Vercel: see the link in the repository's About section.

## What this repository contains (Round 1)

This is the **static mockup** for the Round 1 submission. It has **no backend, database, API calls or AI code**; all of that is built during the official build window (11–20 Dec 2026), as the rulebook requires. Every person, number and record in the mockup is **sample data**.

Screens:

1. **Landing:** the problem, the evidence ladder and the closed loop.
2. **Student · Skill Passport:** skills by evidence level, each with its source, filterable.
3. **Student · Role gap:** readiness vs coverage for a target role, a prioritised gap list and a plan sized to the student's week.
4. **Student · Prove it:** a 15-minute SQL task, hidden tests and the "explain your code" check (simulated in this mockup). Once it passes, the skill moves from Claimed to Proven across the app.
5. **Department:** taught vs proven for each course, the evidence mix, a draft CO attainment figure and a curriculum what-if.
6. **Employer:** search shared passports by proven skill and send a practical challenge.

## Other folders

- `docs/`: the SkillLoop AI concept brief (PDF and HTML source), the 7-slide Round 1 deck and the rendered pitch video.
- `video/`: source of the 3-minute pitch video, built with [HyperFrames](https://github.com/heygen-com/hyperframes) (HTML compositions rendered to MP4). Sound effects are from Pixabay (see `video/assets/sfx/CREDITS.md`). Music: "Wallpaper" by Kevin MacLeod (incompetech.com), licensed under Creative Commons Attribution 4.0 (https://creativecommons.org/licenses/by/4.0/).

## Run locally

No build step. Open `index.html` in a browser, or serve the folder:

```bash
npx serve .
```

## Planned build (11–20 Dec)

Next.js PWA (Bangla and English) → FastAPI → PostgreSQL with a skills graph → a model adapter for the LLM, PyMuPDF, tree-sitter, a code sandbox (Judge0 or Piston) and an item-response engine for adaptive checks. Code computes every score; the LLM extracts and explains, and never sets a score.

## AI tools disclosure (rulebook §7.2)

- **Claude (Anthropic)** helped draft the concept write-up and wrote the HTML, CSS and JavaScript for this static mockup. The team reviewed and edited the output.
- The pitch video (`docs/SkillLoop_AI_Pitch_3min.mp4`) was built with AI help (Claude writing HyperFrames code) and carries an on-screen "Made with AI tools" label. The logo is a simple hand-specified SVG.
- Any AI tools used during the build window will be added here.

## Team

- Mahtab Uddin Mahi · Team Leader · Dept. of CSE, Comilla University
- Md Tareq Hasan · Team Member · Dept. of CSE, Comilla University
- Abdullah Al Mahmud Emon · Team Member · Dept. of CSE, Comilla University

## License

[MIT](LICENSE)
