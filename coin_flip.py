# Create a program that uses Python’s random number generator to simulate flipping a coin several times. 
# The simulated coin should be fair, meaning that the probability of heads is equal to the probability of tails.

# Each time the program is run, your program should flip simulated coins until either 3 consecutive heads or 3 consecutive tails occur.
# Display an H each time the outcome is heads, and a T each time the outcome is tails, with all of the outcomes shown on the same line. 
# Then display the number of flips needed to reach 3 consecutive flips with the same outcome.  

import random

a = ["H", "T"]

consecutive = 0
totalFlips = 0
lastFlip = None

while consecutive < 3:
    currentFlip = random.choice(a)
    print(currentFlip, end=" ")
    totalFlips += 1

    if currentFlip == lastFlip:
        consecutive += 1
    else:
        consecutive = 1
    
    lastFlip = currentFlip
        
print("\n", totalFlips, "(flips)")