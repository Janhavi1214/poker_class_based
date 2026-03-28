import random
from collections import Counter

class PokerGame:
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    suits = ['♠', '♥', '♦', '♣']
    hand_ranking = {
        "High Card": 1,
        "Pair": 2,
        "Two Pair": 3,
        "Three of a Kind": 4,
        "Straight": 5,
        "Flush": 6,
        "Full House": 7,
        "Four of a Kind": 8,
        "Straight Flush": 9
    }

    def __init__(self):
        self.deck = [rank + suit for rank in self.ranks for suit in self.suits]
        random.shuffle(self.deck)

        self.player_hands = {
            'Player 1': [self.deck.pop(), self.deck.pop()],
            'Player 2': [self.deck.pop(), self.deck.pop()],
            'Player 3': [self.deck.pop(), self.deck.pop()],
            'Player 4': [self.deck.pop(), self.deck.pop()]
        }

        self.community = [self.deck.pop(), self.deck.pop(), self.deck.pop()]  

        self.chips = {player: 20 for player in self.player_hands}
        self.bets = {}
        self.pot = 0
        self.active_players = set(self.player_hands)

    def get_rank(self, card):
        return card[:-1]

    def get_suit(self, card):
        return card[-1]

    def evaluate_hand(self, cards):
        ranks_only = [self.get_rank(c) for c in cards]
        suits_only = [self.get_suit(c) for c in cards]
        rank_counts = Counter(ranks_only)
        suit_counts = Counter(suits_only)

        is_flush = max(suit_counts.values()) >= 5
        is_straight = False
        for i in range(len(self.ranks) - 4):
            if all(self.ranks[i + j] in ranks_only for j in range(5)):
                is_straight = True
                break

        if is_flush and is_straight:
            return ("Straight Flush", 9)
        if 4 in rank_counts.values():
            return ("Four of a Kind", 8)
        if 3 in rank_counts.values() and 2 in rank_counts.values():
            return ("Full House", 7)
        if is_flush:
            return ("Flush", 6)
        if is_straight:
            return ("Straight", 5)
        if 3 in rank_counts.values():
            return ("Three of a Kind", 4)
        if list(rank_counts.values()).count(2) == 2:
            return ("Two Pair", 3)
        if 2 in rank_counts.values():
            return ("Pair", 2)
        return ("High Card", 1)

    def show_player_info(self):
        while True:
            player = input("\nEnter player name to view cards and chips (Player 1, Player 2, Player 3, Player 4) or 'done' to continue: ").strip()
            if player.lower() == 'done':
                break
            if player in self.player_hands:
                print(f"{player}'s cards: {self.player_hands[player]}")
                print(f"{player}'s available chips: {self.chips[player]}")
            else:
                print("Invalid player name. Try again.")

    def betting_round_1(self):
        print("\nBetting Round 1")
        print("Each player has total 20 chips")
        for player, chip_count in self.chips.items():
            bet = int(input(f"{player}, enter your bet: "))
            self.bets[player] = bet
            self.pot += bet
            self.chips[player] -= bet

        print("\nBetting Summary")
        for player, bet in self.bets.items():
            print(f"{player} bet: {bet} chips (Remaining chips: {self.chips[player]})")

        print(f"\nTotal pot is now: {self.pot} chips")

    def betting_round_2(self):
        print("\nCommunity Cards:", self.community)
        print("\nBetting Round 2")
        current_bet = max(self.bets.values())

        for player in list(self.active_players):
            print(f"\n{player}'s turn. Current bet to call: {current_bet} chips")
            action = input(f"{player}, do you want to 'pass', 'call', or 'raise'? ").strip().lower()

            if action == 'pass':
                print(f"{player} passes and folds.")
                self.active_players.remove(player)
                self.bets.pop(player)

            elif action == 'call':
                call_amount = current_bet - self.bets[player]
                if call_amount > self.chips[player]:
                    call_amount = self.chips[player]
                self.chips[player] -= call_amount
                self.pot += call_amount
                self.bets[player] += call_amount
                print(f"{player} calls and adds {call_amount} chips.")

            elif action == 'raise':
                raise_amount = int(input(f"{player}, enter raise amount (must be > {current_bet}): "))
                if raise_amount <= current_bet:
                    print(f"Raise must be greater than current bet ({current_bet}). Treating as call.")
                    raise_amount = current_bet
                diff = raise_amount - self.bets[player]
                if diff > self.chips[player]:
                    diff = self.chips[player]
                    raise_amount = self.bets[player] + diff
                self.chips[player] -= diff
                self.pot += diff
                self.bets[player] = raise_amount
                current_bet = raise_amount
                print(f"{player} raises to {raise_amount} chips.")

            else:
                print(f"Invalid action by {player}, treated as pass.")
                self.active_players.remove(player)
                self.bets.pop(player)

        print("\nBetting Summary after Round 2")
        for player, bet in self.bets.items():
            print(f"{player} bet: {bet} chips (Remaining chips: {self.chips[player]})")
        print(f"\nTotal pot is now: {self.pot} chips")

    def evaluate_and_declare_winner(self):
        print("\n--- Hand Evaluation ---")
        results = []
        for player in self.active_players:
            total_cards = self.player_hands[player] + self.community
            rank_name, rank_score = self.evaluate_hand(total_cards)
            results.append((player, rank_name, rank_score))
            print(f"{player}: {rank_name}")

        results.sort(key=lambda x: x[2], reverse=True)
        if not results:
            print("All players folded. No winner.")
        else:
            winner_score = results[0][2]
            winners = [player for player, _, score in results if score == winner_score]

            if len(winners) == 1:
                print(f"\nWinner: {winners[0]} wins the pot of {self.pot} chips!")
                self.chips[winners[0]] += self.pot
            else:
                split = self.pot // len(winners)
                print(f"\nTie between: {', '.join(winners)}. Each gets {split} chips.")
                for w in winners:
                    self.chips[w] += split

    def play(self):
        self.show_player_info()
        self.betting_round_1()
        self.betting_round_2()
        self.evaluate_and_declare_winner()


game = PokerGame()
game.play()
