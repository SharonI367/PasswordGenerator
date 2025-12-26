# module necessary for the random password generator
import random
# Letters, Numbers and symbols for passwords
Letters = ['a','b','c','d','e','f','g','h','i','j','k','l','m',
           'o','p','q','r','s','t','u','v','w','x','y','z','A','B','C',
           'D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R',
           'S','T','U','V','W','X','Y','Z']
Numbers = ['1','2','3','4','5','6','7','8','9','0']
Symbols = ['#','&','£','$','@','%','*','!']

# User input for number of letters,symbols and numbers desired
nr_letters = int(input("Enter the number of letters desired: "))
nr_numbers = int(input("Enter the number of numbers desired: "))
nr_symbols = int(input("Enter the number of symbols desired: "))

shuffled = []
#random.shuffle shuffles the values in shuffled to create a unique password
random.shuffle(shuffled)
# loops through the number given previously by the user
for i in range(nr_letters):
    # selects a random letter from the list Letters and appends it to unshuffled
        shuffled.append(random.choice(Letters))
for j in range(nr_numbers):
        shuffled.append(random.choice(Numbers))
for k in range(nr_symbols):
        shuffled.append(random.choice(Symbols))

password = ''
for i in shuffled:
    # concatenation of values in unshuffled to create the password
    password += i
print(f'your password is: {password}')
