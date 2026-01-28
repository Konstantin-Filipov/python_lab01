    # create_deck()
    #   return deck[]
    #         |
    #         V
    # shuffle_deck(deck)
    #   return shuffled_deck[]
    #         |
    #         V
    # handsNum = int((input))
    # cardsPerHand = int((input))
    #         |
    #         V
    # deal_cards(cardsPerHand, cardsInHand, shuffled_deck)
    #   shuffled_deck[] -= dealt_cards[]
    #   return dealt_cards = []

import shuffle_cards

#-----------------------------------------------------------------------
class cards():
    cards=[] # Class variable cards[]

    def create (self):  
        self.cards = shuffle_cards.create_deck() 
        print("Original deck:")
        print(self.cards)

    def shuffle (self):
        self.cards = shuffle_cards.shuffle_deck(self.cards)
        print("\nShuffling deck...")
        print(self.cards)

    def deal (self,hands,card_num):
        dealt = [] # empty list to hold dealt hands
        
        for hand in range(hands):
            cards_in_hand = [] # current hand
            
            for card in range(card_num):
                cards_in_hand.append(self.cards.pop(0)) # deal card from top of deck
            dealt.append(cards_in_hand) # add current hand to dealt

        return dealt
#-----------------------------------------------------------------------

card_01 = cards() # create deck object
card_01.create()    # init class variable deck[]
card_01.shuffle()   # shuffle class var deck[]

handsNum = int(input("Enter number of hands to deal: "))
cardsPerHand = int(input("Enter number of cards per hand: "))

while (handsNum * cardsPerHand) > 52: # validate input
    print("Not enough cards in the deck. Please enter again.")
    handsNum = int(input("Enter number of hands to deal: "))
    cardsPerHand = int(input("Enter number of cards per hand: "))

print ("\nDealt hands:")
print(card_01.deal(handsNum,cardsPerHand))

print ("\nRemaining cards in deck:")
print(card_01.cards)