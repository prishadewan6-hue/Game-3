def play_war():
    deck = create_deck()
    random.shuffle(deck)
    
    # Split the 52-card deck between two players
    player_hand = deck[:26]
    computer_hand = deck[26:]
    score = {"Player": 0, "Computer": 0}

    print("--- Welcome to the Card Game of War! ---")
    
    while player_hand:
        input("\nPress Enter to draw a card...")
        p_card = player_hand.pop()
        c_card = computer_hand.pop()
        
        print(f"You: {p_card} | Computer: {c_card}")
        
        if get_card_value(p_card) > get_card_value(c_card):
            print("You win the round!")
            score["Player"] += 1
        elif get_card_value(p_card) < get_card_value(c_card):
            print("Computer wins the round!")
            score["Computer"] += 1
        else:
            print("It's a tie!")

    print(f"\nFinal Score - You: {score['Player']}, Computer: {score['Computer']}")
    winner = "You" if score["Player"] > score["Computer"] else "Computer"
    print(f"Winner: {winner}!")

if __name__ == "__main__":
    play_war()
