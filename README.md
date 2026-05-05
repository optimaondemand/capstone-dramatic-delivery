# From Page to Voice — Dramatic Essay Delivery Capstone

**Course:** Capstone Module (Grades 6–8) | **Duration:** 1–2 weeks | **Asynchronous**

---

## Module Overview

Your argument lives on the page — but it comes alive in the voice. In this capstone, you'll revise an essay you wrote this year and deliver it dramatically. The focus is on *how you say it* — your pace, your emphasis, your presence. By the end, you'll have recorded a performance of your own thinking.

**Central Question:** How do you deliver your thinking so that others not only understand it, but feel its force?

---

## What You'll Do

1. **Select an essay** from any module this year (hero essay, character analysis, witness piece, rhetorical analysis)
2. **Revise it for speaking** — mark emphasis points, simplify overly written sentences, prepare note cards
3. **Practice delivery** — exercises on pacing, pause, emphasis, and confidence
4. **Record your performance** (2–4 minutes) in VR or on screen
5. **Submit the revised essay + recording**

---

## Why This Matters

How you deliver an argument is part of what the argument *is*. Good speakers — teachers, lawyers, storytellers — make their points land harder. This module teaches you a skill that transfers everywhere: how to speak your thinking clearly, confidently, and persuasively.

---

## Grading

| Item | Type | Points | Notes |
|------|------|--------|-------|
| Revised essay | Completion | 10 | Annotated for delivery, Track Changes showing revision |
| Note cards / outline | Completion | 5 | One page, prepared for speaking |
| Recording | Completion | 10 | 2–4 min, VR or screen capture |
| Peer response | Discussion | 5 | Listen to one peer's recording, give feedback |
| Self-reflection | Written | 5 | Brief reflection on what you learned |
| **Module Total** | | **35 pts** | |

**Grading approach:** Completion-based. Submit what's asked, show your work, and you earn full credit.

---

## File Structure

```
capstone-dramatic-delivery/
├── README.md                          ← This file
├── module-intro-quiz.md
├── module-outro-quiz.md
├── module-organizer.docx              ← Download and save to your OneDrive
│
├── week-1/
│   ├── 1.1-why-delivery-matters.html
│   ├── 1.2-reading-your-essay-aloud.html
│   ├── 1.3-grammar-rhythm-and-sound.html
│   ├── 1.4-vr-annotate-emphasis.html
│   ├── 1.5-peer-listening-circle.html
│   └── 1.6-quickwrite-first-recording.html
│
├── week-2/
│   ├── 2.1-confidence-and-presence.html
│   ├── 2.2-essay-to-note-cards.html
│   ├── 2.3-grammar-power-of-repetition.html
│   ├── 2.4-quickwrite-prepare-notes.html
│   ├── 2.5-vr-final-recording-session.html
│   └── 2.6-reflection-and-submission.html
│
├── module-project.md                  ← Assignment spec
└── .gitignore
```

---

## Canvas Implementation

### Setup Steps

1. **Create a new Canvas Module** named "Capstone: From Page to Voice"

2. **Add items in this order:**
   - Module Intro Quiz (survey mode)
   - Week 1 lessons (pages 1.1–1.6, deployed via GitHub)
   - Week 2 lessons (pages 2.1–2.6, deployed via GitHub)
   - Module Project Assignment
   - Peer Discussion (Discussions tool)
   - Module Outro Quiz (survey mode)

3. **Create two Canvas Discussions:**
   - **Peer Listening (Week 1, end):** "Share your first recording draft. Listen to one peer's recording and give one piece of feedback on their delivery."
   - **Self-Reflection (Week 2, end):** "What did you learn about delivering your own argument? How did it feel different from writing about it?"

4. **Create one Canvas Assignment (Module Project):**
   - Title: `Module Project: From Page to Voice — Essay + Recording`
   - Points: 10 (or roll into overall module grade)
   - Submission type: File upload + Text entry
   - Files to upload: Revised essay (docx) + Recording (mp4 or VR submission)
   - Rubric: Completion-based (see below)

### Grading Rubric (Canvas Setup)

| Item | Full Credit |
|------|-------------|
| Revised essay submitted with annotations | ✓ Complete (10 pts) |
| Note cards / outline submitted | ✓ Complete (5 pts) |
| Recording (2–4 min) submitted | ✓ Complete (10 pts) |
| Peer feedback given | ✓ Complete (5 pts) |
| Self-reflection submitted | ✓ Complete (5 pts) |

---

## GitHub Deployment

All lesson pages (`.html` files) are deployed to Canvas via GitHub. Use the Canvas Pages API or manually copy pages from the GitHub repo.

### Initial Push

```bash
cd "C:/Users/JessicaDrexel/OneDrive - OptimaEd/ELA/Capstone - From Page to Voice"
git init
git add .
git commit -m "Initial commit: From Page to Voice capstone module"
git remote add origin https://github.com/optimaondemand/capstone-dramatic-delivery.git
git push -u origin main
```

### After Updates

```bash
git add .
git commit -m "Update week-1 lessons with Session IDs"
git push origin main
```

---

## Before You Deploy

**PDF/Reading Links:**
Find and replace in all lesson files:
```
[Teacher: insert PDF link here]
```
Replace with actual Canvas Files links (if any readings are needed).

**ENGAGE Session IDs:**
Find and replace in VR activity files:
```
[Teacher: insert Session ID]
```
Replace with your actual ENGAGE session IDs from Teacher Dashboard → Sessions.

---

## Standards Alignment

This module addresses Florida B.E.S.T. standards across grades 6–8:

- **ELA.6.C.2.1 / ELA.7.C.2.1 / ELA.8.C.2.1:** Present information orally with appropriate volume, clarity, and pacing
- **ELA.6.C.1.5 / ELA.7.C.1.5 / ELA.8.C.1.5:** Use writing process: plan, draft, revise, edit
- **ELA.6.C.1.2 / ELA.7.C.1.3 / ELA.8.C.1.3:** Write arguments/informative texts with evidence and clarity
- **ELA.6.R.3.2 / ELA.7.R.3.2 / ELA.8.R.3.2:** Analyze how word choice affects meaning and tone

---

## Support

Questions about this module? Contact your facilitator or check the Module Organizer (download from Canvas).
