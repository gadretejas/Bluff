from typing import List, Optional
from .game import BluffGame
from .models import format_hand, parse_rank, RANKS
from .utils import clear_screen, pause

def prompt_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except Exception:
            print("Please enter a number.")

def prompt_indices(n_required: int, hand_len: int) -> List[int]:
    while True:
        raw = input(f"Enter {n_required} card indices (space-separated): ").strip().replace(",", " ")
        parts = [p for p in raw.split() if p]
        if len(parts) != n_required:
            print(f"Please enter exactly {n_required} indices.")
            continue
        try:
            indices = [int(x) for x in parts]
        except Exception:
            print("Indices must be numbers.")
            continue
        if len(set(indices)) != len(indices):
            print("Duplicate indices detected.")
            continue
        if any(i < 0 or i >= hand_len for i in indices):
            print("One or more indices are out of range.")
            continue
        return indices

def prompt_rank() -> str:
    while True:
        try:
            val = input(f"Declare a rank {RANKS}: ").strip()
            return parse_rank(val)
        except Exception as e:
            print(e)

def challenge_phase(game: BluffGame, current_idx: int) -> Optional[int]:
    """
    Offer each other player a private chance to call BLUFF.
    Return the first accuser's index, or None if no challenge.
    """
    n = len(game.players)
    for step in range(1, n):
        idx = (current_idx + step) % n
        name = game.players[idx].name
        print(f"Private prompt for {name}.")
        choice = input(f"{name}, do you call BLUFF? (y/N): ").strip().lower()
        clear_screen()
        if choice == "y":
            return idx
    return None

def print_reveal(game: BluffGame, truthful: bool) -> None:
    assert game.last_play is not None  # reveal happens before clearing last_play in resolve; caller should print first
    lp = game.last_play
    played = " ".join(str(c) for c in lp.cards) or "(none)"
    print("Revealing last play:")
    print(f"Declared rank: {lp.declared_rank}")
    print(f"Cards played:  {played}")
    print("Result:", "TRUTHFUL ✅" if truthful else "A LIE ❌")

def run() -> None:
    clear_screen()
    print("Bluff (Cheat) — Free-Rank Pass-and-Play\n")

    # Setup players
    while True:
        num = prompt_int("How many players? (2–8): ")
        if 2 <= num <= 8:
            break
        print("Please pick between 2 and 8.")

    names: List[str] = []
    for i in range(1, num + 1):
        nm = input(f"Enter name for Player {i}: ").strip() or f"Player {i}"
        names.append(nm)

    game = BluffGame(names)
    print(f"\n{game.players[game.current_idx].name} will start.")
    pause()

    while True:
        clear_screen()

        # Winner check (rare early)
        w = game.winner_idx()
        if w is not None:
            print(f"🎉 {game.players[w].name} WINS! (no cards left)")
            break

        # Active player's turn
        p = game.players[game.current_idx]
        print(f"=== {p.name}'s TURN ===")
        print(f"Your hand ({len(p.hand)}): {format_hand(p.hand)}")

        # Choose how many to play (1..max or limited by hand)
        max_play = min(game.max_play, len(p.hand))
        while True:
            count = prompt_int(f"How many cards will you play? (1–{max_play}): ")
            if 1 <= count <= max_play:
                break
            print("Invalid count.")

        declared = prompt_rank()
        indices = prompt_indices(count, len(p.hand))

        # Lock in the play
        game.perform_play(game.current_idx, declared, indices)
        pause(f"\n{p.name}, your play is locked in. Pass the device. ")
        clear_screen()

        # Challenge phase
        accuser = challenge_phase(game, game.current_idx)

        if accuser is not None:
            # Print reveal BEFORE resolution (last_play is cleared inside resolve)
            print_reveal(game, truthful=True)  # temp; will be corrected after resolve
            # Resolve and print accurate result
            truthful, next_idx = game.resolve_challenge(accuser_idx=accuser)
            clear_screen()
            # We already printed a placeholder; print correct reveal now:
            # (In a real UI we’d show once; here we re-show correctly.)
            # NOTE: last_play is None now, so we can only print summary:
            print("Challenge resolved.")
            if truthful:
                print(f"Play was TRUTHFUL. {game.players[accuser].name} picks up the pile.")
            else:
                print(f"Play was a LIE. {p.name} picks up the pile.")
            game.current_idx = next_idx
            pause()
        else:
            # No challenge: advance to next player after the one who played
            next_idx = game.no_challenge_next()
            game.current_idx = next_idx

        # Winner check after resolution
        w = game.winner_idx()
        if w is not None:
            clear_screen()
            print(f"🎉 {game.players[w].name} WINS! (no cards left)")
            break

if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\nGame aborted by user.")
