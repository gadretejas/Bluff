# Bluff (Cheat) – Free-Rank Pass-and-Play (Python)

A hot-seat, pass-the-device version of the classic card game **Bluff** (also known as Cheat, I Doubt It, or Bullshit).  
Players may **declare any rank** on their turn—no fixed A→K sequence.

This repository is being built incrementally (docs → specs → implementation) so each commit cleanly captures one stage of the project.

---

## 🎯 Project Goals
- **Free-rank declaration**: on your turn, call any rank you like.
- **Pass-and-play privacy**: screen clears between turns so only the active player sees their hand.
- **Challenge flow**: any opponent can call **“Bluff!”**; cards are revealed and the pile is reassigned.
- **Straightforward terminal UX** with clean prompts and validation.

---

## 🕹️ How to Play

Full rules are in [`docs/RULES.md`](docs/RULES.md).  
Here’s the quick version:

1. **Setup** – Deal a standard 52-card deck evenly. Choose a starting player (random).
2. **Play a turn** – Current player secretly selects 1-4 cards, declares any rank (e.g., “Queens”), and places them face-down.
3. **Challenge** – In clockwise order, each other player may call **Bluff!** once. First call stops the round.
4. **Reveal & Resolve**
   - **If any card is not the declared rank:** the **player who played** takes the entire pile; next player clockwise from that bluffer starts.
   - **If all cards match the declared rank:** the **accuser** takes the pile; next player clockwise from the successful player starts.
5. **Win** – The first player to have zero cards after any challenge resolution wins.

---

## 🏗️ Repository Structure
bluff-pass-and-play/
├─ docs/
│ ├─ RULES.md # Complete game rules and house rules
│ ├─ ROADMAP.md # Milestones and feature roadmap
│ └─ SPEC.md # Detailed design decisions (to be added)
├─ src/ # Game source code (added during implementation)
├─ tests/ # Automated tests
├─ .gitignore
├─ LICENSE
└─ README.md

yaml
Copy code

---

## 🚦 Development Roadmap

See [`docs/ROADMAP.md`](docs/ROADMAP.md) for detailed milestones.  
**Highlights:**
- **v0.1.0 (MVP)** – Core game loop (free-rank, bluff calls, pile transfer, win detection) with basic tests.
- **v0.2.0 (Polish)** – Optional timers, skip-turn house rule, configurable card limits, and save/restore.
- **v0.3.0 (Quality)** – Colorized terminal output, CI pipeline, and improved input ergonomics.

---

## 🧑‍💻 Local Development

Clone the repo and set up a Python environment:
```bash
git clone https://github.com/<your-username>/bluff-pass-and-play.git
cd bluff-pass-and-play
python3 -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt  # (later, when requirements exist)
To run the game (after code implementation):

bash
Copy code
python -m src.bluff
🤝 Contributing
Contributions are welcome!
Please:

Open an issue to discuss significant changes.

Follow the planned milestones in docs/ROADMAP.md.

Add or update tests for any new functionality.

🪪 License
This project is licensed under the MIT License – see the LICENSE file for details.