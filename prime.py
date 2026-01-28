# Write a main program that reads an integer from the user and displays a message indicating whether or NOT it is prime.
import random 

def checkIfPrime(number):
    isPrime = True
    for i in range(2, number, 1):
        if (number % i == 0):
            isPrime = False
            break
    if isPrime and number > 1:
        isPrime = True
    else:
        isPrime = False
    return isPrime
    

def Main():
    number = int(input("enter a number: "))

    isPrime = checkIfPrime(number)
    
    if isPrime:
        print(number, "is a prime number")
    else:
        print(number, "is NOT a prime number")

if __name__ == "__main__": # isolate the main program
    Main()