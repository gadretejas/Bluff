from dataclasses import dataclass
from typing import List, Tuple
import random

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

@dataclass(frozen=True)
class Card:
    rank: str
    suit: str

    def __str__(self) -> str:
        return f"{self.rank}{self.suit}"

class Deck:
    def __init__(self, num_decks: int = 1):
        self.cards: List[Card] = []
        for _ in range(num_decks):
            self.cards.extend(Card(rank, suit) for suit in SUITS for rank in RANKS)

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def deal_evenly(self, num_players: int) -> List[List[Card]]:
        hands: List[List[Card]] = [[] for _ in range(num_players)]
        i = 0
        while self.cards:
            hands[i % num_players].append(self.cards.pop())
            i += 1
        return hands

def format_hand(hand: List[Card]) -> str:
    if not hand:
        return "(empty)"
    return " ".join(f"[{i}] {hand[i]}" for i in range(len(hand)))

def parse_rank(s: str) -> str:
    s = s.strip().upper()
    if s not in RANKS:
        raise ValueError("Invalid rank. Use one of: " + ", ".join(RANKS))
    return s
