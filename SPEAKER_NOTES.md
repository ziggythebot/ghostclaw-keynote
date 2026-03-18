# GhostClaw Keynote - Speaker Notes

**Event:** OpenClaw Lisbon Meetup, March 2026
**Speaker:** b1rdmania
**Duration:** 20-25 minutes
**Format:** Live demo + minimal slides

---

## Pre-Talk Checklist

- [ ] GhostClaw running on Mac Mini (accessible via Telegram)
- [ ] Mission Control dashboard open on laptop (localhost:3333)
- [ ] Telegram app open and ready
- [ ] Leroy Jenkins video cued up (or link ready)
- [ ] GitHub repo open in browser tab (for final CTA)
- [ ] Water nearby
- [ ] Deep breath

---

## Slide-by-Slide Guide

### SLIDE 1: Title (30 seconds)

**On screen:** GHOSTCLAW / your silent co-worker

**What you say:**
- Don't introduce yourself yet
- Just walk in, open laptop
- Let the title sit
- Build anticipation

---

### SLIDE 2: The Haunting (3 minutes)

**On screen:** [OPEN TELEGRAM] / Message: "what's on hacker news today?"

**What you do:**
1. Switch to Telegram app (already open)
2. Actually message your GhostClaw instance
3. Wait for response (should be ~10-20 seconds)
4. Let the room watch it respond live
5. Turn around

**What you say:**
> "That's GhostClaw. It's been running on a Mac Mini in my flat in London since November. It reads my emails, monitors my repos, and sends me a morning briefing before I'm awake."
>
> "I didn't build a product. I built a co-worker."
>
> "And I'm going to tell you how to get one."

**Why this works:** The room has read about autonomous agents. They haven't watched one respond casually over Telegram. The mundanity is the point.

---

### SLIDE 3: What is GhostClaw (2 minutes)

**On screen:** Feature list

**What you say:**
- Walk through the bullets quickly
- Don't linger - this is just context
- Key beats:
  - "~4K lines - you can audit the whole thing in an afternoon"
  - "Built on Anthropic's SDK - not reinventing the runtime"
  - "Bare metal - it runs directly on your machine, like any other Node process"
  - "Compatible with the OpenClaw ecosystem - 700+ skills on day one"
  - "But native to Claude Code - that's the differentiator"

**Energy:** Grounded, factual. Building credibility before the spicy takes.

---

### SLIDE 4: The Landscape (5 minutes)

**On screen:** Ecosystem comparison table

**What you say:**
> "Let me map the landscape. This space is fragmenting fast."

Walk through each row:

**OpenClaw:**
- "430K lines of code, 70+ dependencies, 700+ skills in the marketplace"
- "It's the jQuery of AI agents - everyone uses it, nobody wants to maintain it"
- "Here's the thing nobody wants to say: ClawHavoc compromised 9,000 installations. Active CVEs. You literally cannot audit this codebase."
- BE GENEROUS: "But they proved the model. Everything we're building stands on OpenClaw's shoulders."

**NanoClaw:**
- "~2K lines, container isolation, security-first"
- "Every skill runs in an ephemeral Docker container"
- "This is a security response to OpenClaw's attack surface"
- "The trade-off: containers limit what the agent can do on your system"

**IronClaw:**
- "Rust implementation, WASM per skill, static analysis"
- "Enterprise-focused, another security response"
- "The trade-off: overhead, smaller ecosystem"

**Hermes:**
- "Python, persistent agent, learns over time, zero telemetry"
- "This is the philosophical cousin to GhostClaw - local, trusted machine"
- "The difference: Python modules vs Claude Code skills ecosystem"

**GhostClaw:**
- Pause here
- "~4K lines. MIT license. Bare metal. Your machine, your rules."
- "The trade-off is honest: you need a dedicated machine. Don't run this on your daily driver."
- "But if you give it a machine it can own, it can actually do everything a co-worker sitting at that computer could do."

**Ask the room:** "How many of you run OpenClaw in production?"
(Expect hands)
"How many have actually read the source?"
(Expect no hands)

---

### SLIDE 5: The Spicy Take (5 minutes)

**On screen:** Two philosophies comparison

**What you say:**
> "This is where it gets weird."
>
> "There are two philosophies in this space right now."

Point to the text:

> "NanoClaw and IronClaw say: the agent is dangerous, so we contain it."
>
> [Pause]
>
> "GhostClaw says: the agent is dangerous, so give it a machine it can own."

**Key beat - say this slowly:**
> "This is not a security argument. This is a trust argument."

**Analogy:**
> "When you run NanoClaw, you're hiring a contractor and making them work in a sealed room with a hatch they pass work through."
>
> "When you run GhostClaw, you're giving your co-worker a laptop."

**The honest trade-off:**
> "You wouldn't give a new employee sudo on your production server. But you'd give them sudo on their own laptop. GhostClaw is the laptop."

**Why containers fail:**
> "Containers prevent the agent from doing the things you actually want it to do. Install a package. Monitor a directory. Keep persistent state between sessions."
>
> "To NanoClaw, that's a feature. To GhostClaw, it's a bug."

**The responsible version:**
> "GhostClaw needs a dedicated machine. A Mac Mini. An old laptop. A £5/month VPS. That's the responsible way to do bare metal access."

---

### SLIDE 6: Leroy Jenkins (1 minute)

**On screen:** LEEROY JENKINS

**What you do:**
- Play the Leroy Jenkins video clip (15-20 seconds)
- Or just reference it and move on

**What you say:**
> "Full commitment or nothing."
>
> "At least I have chicken."

**Why this works:** It's theatrical, it's memorable, and it signals "we're doing something bold here." The room will get it.

---

### SLIDE 7: The Real Differentiator (5 minutes)

**On screen:** Claude Code skills explanation

**What you say:**
> "Here's the thing nobody's talking about. The skill ecosystem is fracturing along the same lines as the agent ecosystem itself."

Walk through:

**OpenClaw skills:**
- "700+ skills. Node.js. Built around OpenClaw's gateway/channel/node runtime."
- "They assume that whole architecture underneath them. You can't just drop one into another agent."

**Hermes skills:**
- "Python modules. You write them yourself."
- "This is not hard if you're a developer. But it's a completely different workflow."

**GhostClaw/Claude Code skills:**
- "The .claude/skills/ pattern. The Anthropic SDK native model."
- "This changes the UX entirely."

**Demo the UX (with terminal or just describe):**
> "$ /add-gmail-agent"
>
> "Claude reads the SKILL.md. Asks you a few questions. Wires everything up. Thirty seconds. You didn't write code. You didn't configure a YAML file. You had a conversation."

**Key beat:**
> "If you're already using Claude Code daily, GhostClaw isn't a new tool - it's an extension of a workflow you already live in."

**Ask the room:** "Who's already using Claude Code?"
(Expect hands - those are your install-it-tonight people)

**The moat:**
> "And because GhostClaw is compatible with the OpenClaw skill ecosystem too, you get 700+ skills on day one, with the Claude Code UX on top. That's the actual moat."

---

### SLIDE 8: The Ghost Metaphor (3 minutes)

**On screen:** 👻 / The best co-worker is one you don't think about

**What you say:**
> "Why Ghost? Because the best co-worker is one you don't think about."

**Examples:**
> "You don't think about your email client when you're writing an email. You don't think about your calendar when you're scheduling a meeting. The interface disappears."

**The metaphor:**
> "Every other agent framework wants to be the thing you interact with. OpenClaw wants to be your assistant. Hermes wants to be your research companion."
>
> "GhostClaw wants to be invisible."
>
> "It runs on your hardware, in the background, doing the things you'd otherwise forget. Watching your repos. Scanning your feeds. Firing cron jobs at 3am."

**Security philosophy angle (if the room is receptive):**
> "The name is also a statement about security philosophy. A ghost doesn't need a sandbox. It haunts the machine. The machine IS the environment."

---

### SLIDE 9: Mission Control (2 minutes)

**On screen:** [MISSION CONTROL]

**What you do:**
- Switch to Mission Control dashboard
- Let the activity logs scroll
- Stand quietly for 5 seconds
- Don't say anything
- Just let the room sit with "your agent is already running"

**Why this works:** It's theatrical. It commits fully to the ghost metaphor. The silence is a physical experience.

**When to skip:** If the room is under 30 people or energy is low, skip the silence. Just show the dashboard briefly.

---

### SLIDE 10: Call to Action (2 minutes)

**On screen:** Get Your Ghost / 1. Star / 2. Install / 3. Join

**What you say:**
> "One last thing. I built this because I wanted a co-worker I could actually trust. Not a product. Not a service. Something I own, on hardware I own, that I can audit."

Walk through the three asks:

**1. Star the repo**
- "github.com/b1rdmania/ghostclaw"
- "It takes five seconds and it genuinely matters for visibility."

**2. Install it tonight**
- "You need Node.js, Claude Code, and a machine you can give it."
- "Ten minutes. The setup instructions walk you through everything."

**3. Follow the project**
- "I'm b1rdmania. The Telegram community link is in the footer."
- "Come tell me what breaks."

**Close with:**
> "I'll be near the door afterwards. Find me if you want to talk."

---

### SLIDE 11: Closing (10 seconds)

**On screen:** boo. / b1rdmania / ghostclaw.io

**What you say:**
- Nothing
- Just let it sit
- Wait for applause
- Smile

---

## Q&A Prep

Questions you'll definitely get:

**"Why not just use NanoClaw?"**
> "NanoClaw is great if container isolation is your priority. If you want to give your agent full system access - run cron jobs, install packages, monitor directories, keep persistent state - containers are the wrong abstraction. GhostClaw is a different bet: trust the machine, not the sandbox."

**"How is this different from Hermes?"**
> "Philosophically similar - local, zero telemetry, trusted machine. The differences are runtime and ecosystem. Hermes is Python and builds its own skill format. GhostClaw is Node.js, built on the Anthropic SDK, and compatible with the Claude Code skills ecosystem. If you already live in Claude Code, GhostClaw is a ten-minute install. Hermes is a Python project you adopt."

**"OpenClaw has 700+ skills. Why would I switch?"**
> "You don't have to switch. GhostClaw is compatible with the OpenClaw skill ecosystem. You get the 700+ skills on day one. You just also get Claude Code UX on top, and a codebase you can actually audit."

**"What about security? No containers feels scary."**
> "Every skill is security-scanned before install. The responsible usage is a dedicated machine - Mac Mini, old laptop, cheap VPS. You're not running this on your daily driver. Once you accept that, bare metal access is a feature: the agent can do everything a person sitting at that machine could do."

**"Is this production ready?"**
> "It's public beta. The warning on the site is real - this thing has full system access and runs autonomously. I'd run it in production for personal workflows on a dedicated machine. I wouldn't run it inside a corporate network without a security review. Know what you're running."

**"Who built this?"**
> "Me. I'm Andy. I run a crypto events consultancy called birdmania, I spend too much time in Claude Code at 3am, and I built GhostClaw because I wanted a co-worker I could trust. It's forked from NanoClaw, built on the Anthropic SDK, MIT licensed. Come talk to me afterwards."

---

## Timing Breakdown

| Slide | Topic | Duration |
|-------|-------|----------|
| 1 | Title | 0:30 |
| 2 | The Haunting | 3:00 |
| 3 | What is GhostClaw | 2:00 |
| 4 | The Landscape | 5:00 |
| 5 | The Spicy Take | 5:00 |
| 6 | Leroy Jenkins | 1:00 |
| 7 | The Real Differentiator | 5:00 |
| 8 | The Ghost Metaphor | 3:00 |
| 9 | Mission Control | 2:00 |
| 10 | Call to Action | 2:00 |
| 11 | Closing | 0:10 |
| **TOTAL** | | **28:40** |

Add buffer for audience reactions, laughter, etc. Target **25 minutes** spoken + Q&A.

---

## Energy & Persona Notes

**What works:**
- Confident but not polished
- Chaotic but grounded
- Generous to competitors
- Honest about trade-offs
- Theatrical but not performative

**What doesn't work:**
- Apologizing for code size
- Overselling features
- Roasting EasyClaw
- Pretending it's finished
- Trying to beat Hermes on memory

**The brand:**
- b1rdmania as a handle signals "not corporate"
- The ghost aesthetic is intentional
- Dark, minimal, capable
- The talk should feel like the brand

---

## After The Talk

**Stand near the door.**

**Have your phone out** with the GitHub repo on screen.

**Don't pitch.** Answer questions. Be genuinely interested.

**The goal:** Leave three people with the repo starred and one person with it running by tomorrow.

---

## Sources & Credits

- Leroy Jenkins video: [Internet Archive](https://archive.org/details/LeeroyJenkins)
- [Leeroy Jenkins Wikipedia](https://en.wikipedia.org/wiki/Leeroy_Jenkins)
- OpenClaw ecosystem data
- Built with python-pptx

**Presentation created:** March 18, 2026
**For:** OpenClaw Lisbon Meetup
**By:** b1rdmania / GhostClaw
