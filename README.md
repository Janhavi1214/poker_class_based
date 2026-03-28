# 🃏 Poker Engine

A terminal-based, multi-player Texas Hold'em poker engine built in Python — with hand evaluation, multi-round betting, pot management, and winner resolution.

---

## Features

- **4-player support** — Each player starts with 20 chips
- **Two betting rounds** — Pre-flop and post-flop (community cards)
- **Actions** — Call, raise, or fold per player each round
- **Hand evaluator** — Detects all 9 standard poker hands (High Card → Straight Flush)
- **Pot management** — Tracks bets, side pots on fold, and chip balances throughout
- **Tie handling** — Splits pot evenly among tied winners

---

## Poker Hands Supported

| Rank | Hand |
|------|------|
| 9 | Straight Flush |
| 8 | Four of a Kind |
| 7 | Full House |
| 6 | Flush |
| 5 | Straight |
| 4 | Three of a Kind |
| 3 | Two Pair |
| 2 | Pair |
| 1 | High Card |

---

## Getting Started

**Requirements:** Python 3.x (no external dependencies)

```bash
git clone https://github.com/yourusername/poker-engine.git
cd poker-engine
python poker.py
```

---

## How to Play

1. **View cards** — Enter a player name to inspect your hand and chip count. Type `done` when ready.
2. **Betting Round 1** — Each player enters a bet (pre-flop, no community cards visible).
3. **Betting Round 2** — Community cards are revealed. Players can `call`, `raise`, or `pass` (fold).
4. **Showdown** — Remaining active players' hands are evaluated and the winner takes the pot.

---

## Example Session

```
Enter player name to view cards or 'done': Player 1
Player 1's cards: ['A♠', 'K♥']
Player 1's available chips: 20

Community Cards: ['10♦', 'J♣', 'Q♠']

Player 1's turn. Current bet to call: 5 chips
Player 1, do you want to 'pass', 'call', or 'raise'? raise
Player 1, enter raise amount: 10
Player 1 raises to 10 chips.

--- Hand Evaluation ---
Player 1: Straight
Winner: Player 1 wins the pot of 34 chips!
```

---

## Project Structure

```
poker-engine/
└── poker.py       # Core engine: deck, dealing, betting, hand evaluation
```

---

## Roadmap

- [ ] Blind structure (small blind / big blind)
- [ ] Turn and river community cards (full 5-card board)
- [ ] AI/bot players
- [ ] Multi-round session with persistent chip stacks
- [ ] REST API interface for the game engine

---

## Author

Built by [Your Name](https://github.com/yourusername) — CS Engineering Student  
Interested in backend systems, FinTech, and AI/ML.

---

## License

MIT
