# Input: a complete deck of 52 playing cards represented as a list of strings.
# Output: 2 lists - the deck of cards before shuffling and the deck of cards after shuffling.

import random

def create_deck():
    suits = ['s', 'h', 'd', 'c']
    values = ['2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K', 'A']
    deck = []
    for suit in suits:
        for value in values:
            deck.append(value + suit)
    return deck

def shuffle_deck(deck):
    shuffled_deck = deck[:]
    random.shuffle(shuffled_deck)
    return shuffled_deck

def main():
    deck = create_deck()
    print("Original deck:")
    print(deck)
    
    shuffled_deck = shuffle_deck(deck)
    print("\nShuffled deck:")
    print(shuffled_deck)

if __name__ == "__main__": # isolate the main program
    main()