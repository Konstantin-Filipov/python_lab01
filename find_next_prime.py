# find the next prime number after a given number

import prime

def nextPrime(number):
    primeFound = False
    while (primeFound == False):
        number += 1
        primeFound = prime.checkIfPrime(number) # imported from prime.py
    return number

def Main():
    number = int(input("enter a number: "))
    nextPrimeNumber = nextPrime(number)
    print("The next prime number after", number, "is", nextPrimeNumber)

Main()