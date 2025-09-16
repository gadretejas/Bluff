from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from .models import Card, Deck, format_hand, parse_rank
from .utils import clear_screen, pause
import random

@dataclass
class Player:
    name: str
    hand: List[Card] = field(default_factory=list)

    def draw(self, cards: List[Card]) -> None:
        self.hand.extend(cards)
        # shuffle to avoid positional “memory”/bias
        random.shuffle(self.hand)

    def remove_indices(self, indices: List[int]) -> List[Card]:
        # Remove given indices safely (descending pop, then reverse to preserve original selection order)
        taken: List[Card] = []
        for idx in sorted(indices, reverse=True):
            if idx < 0 or idx >= len(self.hand):
                raise ValueError("Card index out of range.")
            taken.append(self.hand.pop(idx))
        taken.reverse()
        return taken

    def has_no_cards(self) -> bool:
        return len(self.hand) == 0

@dataclass
class LastPlay:
    player_idx: int
    declared_rank: str
    cards: List[Card]

class BluffGame:
    """
    Free-rank variant:
      - On their turn, a player may declare ANY rank.
      - Others (in order) may call Bluff; first 'y' triggers reveal.
      - If ANY card != declared rank => bluffer takes pile; next player after bluffer continues.
      - If ALL match => accuser takes pile; next player after the (successful) bluffer continues.
      - Win when a player has 0 cards after resolution.
    """
    def __init__(self, player_names: List[str], num_decks: int = 1, max_play: int = 4):
        if len(player_names) < 2:
            raise ValueError("Need at least 2 players.")
        self.players: List[Player] = [Player(n) for n in player_names]
        self.max_play = max_play
        self.pile: List[Card] = []
        self.last_play: Optional[LastPlay] = None
        self.current_idx: int = 0

        deck = Deck(num_decks)
        deck.shuffle()
        hands = deck.deal_evenly(len(self.players))
        for p, h in zip(self.players, hands):
            p.draw(h)

        # randomize starting player
        self.current_idx = random.randrange(len(self.players))

    # ---------- Core helpers ----------
    def next_idx(self, idx: Optional[int] = None) -> int:
        if idx is None:
            idx = self.current_idx
        return (idx + 1) % len(self.players)

    def any_mismatch(self, cards: List[Card], declared_rank: str) -> bool:
        return any(c.rank != declared_rank for c in cards)

    def give_pile_to(self, player_idx: int) -> None:
        target = self.players[player_idx]
        target.draw(self.pile)
        self.pile = []

    def winner_idx(self) -> Optional[int]:
        for i, p in enumerate(self.players):
            if p.has_no_cards():
                return i
        return None

    # ---------- Turn flow (I/O handled by CLI) ----------
    def perform_play(self, player_idx: int, declared_rank: str, selected_indices: List[int]) -> None:
        """Active player chooses cards and declares any rank. This pushes cards into pile and sets last_play."""
        player = self.players[player_idx]
        chosen = player.remove_indices(selected_indices)
        self.pile.extend(chosen)
        self.last_play = LastPlay(player_idx=player_idx, declared_rank=declared_rank, cards=chosen)

    def resolve_challenge(self, accuser_idx: int) -> Tuple[bool, int]:
        """
        Returns (truthful, next_player_idx).
        truthful=True  => accuser picks up pile; next = player after the (successful) bluffer.
        truthful=False => bluffer picks up pile;  next = player after the bluffer.
        """
        assert self.last_play is not None, "No play to challenge."
        bluffer_idx = self.last_play.player_idx
        declared = self.last_play.declared_rank
        lied = self.any_mismatch(self.last_play.cards, declared)

        if lied:
            # bluffer lied: bluffer takes pile
            self.give_pile_to(bluffer_idx)
            self.last_play = None
            return (False, self.next_idx(bluffer_idx))
        else:
            # truthful: accuser takes pile
            self.give_pile_to(accuser_idx)
            self.last_play = None
            return (True, self.next_idx(bluffer_idx))

    def no_challenge_next(self) -> int:
        """If no one challenges, next player after the current actor."""
        assert self.last_play is not None
        nxt = self.next_idx(self.last_play.player_idx)
        self.last_play = None
        return nxt
