import random
from collections import Counter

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

def get_rank(card): 
    return card[:-1]
def get_suit(card):
    return card[-1]

def evaluate_hand(cards):
    ranks_only = [get_rank(c) for c in cards]
    suits_only = [get_suit(c) for c in cards]
    rank_counts = Counter(ranks_only)
    suit_counts = Counter(suits_only)

    is_flush = max(suit_counts.values()) >= 5
    is_straight = False
    for i in range(len(ranks) - 4):
        if all(ranks[i + j] in ranks_only for j in range(5)):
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

deck = [rank + suit for rank in ranks for suit in suits]
random.shuffle(deck)

player_hands = {
    'Player 1': [deck.pop(), deck.pop()],
    'Player 2': [deck.pop(), deck.pop()],
    'Player 3': [deck.pop(), deck.pop()],
    'Player 4': [deck.pop(), deck.pop()]
}

community = [deck.pop(), deck.pop(), deck.pop()]  # flop only

chips = {
    'Player 1': 20,
    'Player 2': 20,
    'Player 3': 20,
    'Player 4': 20
}

def show_player_info():
    while True:
        player = input("\nEnter player name to view cards and chips (Player 1, Player 2, Player 3, Player 4) or 'done' to continue: ").strip()
        if player.lower() == 'done':
            break
        if player in player_hands:
            print(f"{player}'s cards: {player_hands[player]}")
            print(f"{player}'s available chips: {chips[player]}")
        else:
            print("Invalid player name. Try again.")

show_player_info()

print("\nBetting Round 1")
print("Each player has total 20 chips")
bets = {}
pot = 0

for player, chip_count in chips.items():
    bet = int(input(f"{player}, enter your bet: "))
    bets[player] = bet
    pot += bet
    chips[player] -= bet
        
print("\nBetting Summary")
for player, bet in bets.items():
    print(f"{player} bet: {bet} chips (Remaining chips: {chips[player]})")

print(f"\nTotal pot is now: {pot} chips")

print("\nCommunity Cards:", community)

print("\nBetting Round 2")
current_bet = max(bets.values())
active_players = set(player_hands.keys())  

for player in list(active_players):
    print(f"\n{player}'s turn. Current bet to call: {current_bet} chips")
    action = input(f"{player}, do you want to 'pass', 'call', or 'raise'? ").strip().lower()
    
    if action == 'pass':
        print(f"{player} passes and folds.")
        active_players.remove(player)
        bets.pop(player)
        
    elif action == 'call':
        call_amount = current_bet - bets[player]
        if call_amount > chips[player]:
            call_amount = chips[player]  
        chips[player] -= call_amount
        pot += call_amount
        bets[player] += call_amount
        print(f"{player} calls and adds {call_amount} chips.")
        
    elif action == 'raise':
        raise_amount = int(input(f"{player}, enter raise amount (must be > {current_bet}): "))
        if raise_amount <= current_bet:
            print(f"Raise must be greater than current bet ({current_bet}). Treating as call.")
            raise_amount = current_bet
        diff = raise_amount - bets[player]
        if diff > chips[player]:
            diff = chips[player]  
            raise_amount = bets[player] + diff
        chips[player] -= diff
        pot += diff
        bets[player] = raise_amount
        current_bet = raise_amount
        print(f"{player} raises to {raise_amount} chips.")
    else:
        print(f"Invalid action by {player}, treated as pass.")
        active_players.remove(player)
        bets.pop(player)

print("\nBetting Summary after Round 2")
for player, bet in bets.items():
    print(f"{player} bet: {bet} chips (Remaining chips: {chips[player]})")

print(f"\nTotal pot is now: {pot} chips")

print("\n--- Hand Evaluation ---")
results = []
for player in active_players:
    total_cards = player_hands[player] + community
    rank_name, rank_score = evaluate_hand(total_cards)
    results.append((player, rank_name, rank_score))
    print(f"{player}: {rank_name}")
    
results.sort(key=lambda x: x[2], reverse=True)
if not results:
    print("All players folded. No winner.")
else:
    winner_score = results[0][2]
    winners = [player for player, _, score in results if score == winner_score]

    if len(winners) == 1:
        print(f"\nWinner: {winners[0]} wins the pot of {pot} chips!")
        chips[winners[0]] += pot
    else:
        split = pot // len(winners)
        print(f"\nTie between: {', '.join(winners)}. Each gets {split} chips.")
        for w in winners:
            chips[w] += split
