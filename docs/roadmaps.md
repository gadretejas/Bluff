# Roadmap — Bluff (Cheat) Free-Rank Pass-and-Play

This roadmap outlines how the project will evolve from design to polished release.

---

## 🎯 Vision
Deliver a fun, privacy-friendly, pass-the-device experience of the classic card game **Bluff** (aka Cheat / I Doubt It) in a terminal UI, with clean documentation, automated tests, and optional upgrades (GUI, online play).

---

## 🥇 Milestone v0.1.0 — MVP CLI

**Goal:** A fully playable free-rank Bluff game in the terminal.

**Key Features**
- Free-rank declaration: a player may call **any** rank on their turn.
- Turn loop:
  - Active player secretly selects 1-4 cards and declares a rank.
  - Each other player, in turn order, may call **Bluff!** once; first call wins priority.
  - Reveal cards and transfer pile to bluffer (if lying) or accuser (if truthful).
  - Advance to next turn (player after bluffer if lie, or after successful player if truthful).
- Privacy flow: clear the screen between player actions and challenge prompts.
- Victory check: detect when a player has zero cards (after all challenges resolved).
- Minimal test suite:
  - Turn progression (no fixed rank order).
  - Truthful vs. lying bluff calls.
  - Pile transfer and reset.
  - Edge case: final turn with a challenge.

**Deliverables**
- `src/bluff/` Python package with:
  - `game.py` — core classes (Game, Player, Card helpers).
  - `cli.py` — terminal interface and I/O.
- `tests/` package with unit tests for the core game logic.
- Updated `README.md` and `docs/SPEC.md` with final implementation details.

---

## 🥈 Milestone v0.2.0 — Polish & Quality of Life

**Goal:** Make gameplay smoother and add optional house-rule flexibility.

**Enhancements**
- Configurable card limits (e.g., allow >4 cards per play if desired).
- Optional **skip turn** rule.
- Optional turn timers for faster games.
- Last-play summary banner (who played and how many cards, without revealing ranks).
- Save/restore game state for long games (simple JSON snapshot).

**Developer Quality**
- Better input validation and clearer error messages.
- More unit tests for configuration options and edge cases.
- Improved developer docs and contribution guidelines.

---

## 🥉 Milestone v0.3.0 — Advanced Features

**Goal:** Broaden appeal and polish presentation.

**Upgrades**
- Colorized and styled terminal output (e.g., using `rich`).
- CI pipeline (GitHub Actions) with linting, testing, and code coverage.
- Command-line arguments for starting player, deck size, or house rules.
- Internationalization/localization hooks.

---

## 🌟 Stretch / Future Ideas

Not required for core release, but great directions if the community wants more:
- **Graphical UI:** Tkinter desktop app or web interface (Flask/FastAPI) while keeping pass-the-device privacy.
- **Online / LAN mode:** sockets or WebSockets to let friends play from different devices.
- **AI bots:** for 2–3 player nights when fewer humans are available.
- **Statistics & leaderboards:** persistent score tracking.
- **Multiple decks / jokers** for larger groups or wilder play.

---

## ✅ Development Workflow

1. **Plan** – Open GitHub issues for each milestone feature with clear acceptance criteria.
2. **Build** – Implement and test incrementally.  
   Commit messages: `feat:`, `fix:`, `docs:`, `chore:`, etc.
3. **Review** – Pull request and code review before merge.
4. **Release** – Tag versions as `v0.x.y` and update the changelog.

---

## 🔑 Milestone Summary Table

| Milestone | Key Focus | Target Deliverables |
|-----------|-----------|----------------------|
| **v0.1.0** | MVP CLI | Core gameplay, privacy flow, minimal tests |
| **v0.2.0** | Polish | Configurable rules, optional timers, save/restore |
| **v0.3.0** | Advanced | Color output, CI/CD, CLI arguments |
| **Stretch** | Optional extras | GUI, network play, AI bots |

---

*Last updated: 2025-09-15*
