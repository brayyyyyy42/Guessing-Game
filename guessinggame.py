# # this is guessing game 1
import math
import random
#
# #the original
#
# # thenumber = 18
#
# # while True:
# #     try:
# #         number = int(input("Guess a number between 1 and 100: "))
# #
# #         if number not in range(1, 100):
# #             print("That's not a valid number")
# #         elif number == thenumber:
# #          print(" Congratulations, you guessed the number!")
# #          break
# #         else:
# #             print(" sorry your'e wrong")
# #     except:
# #         print("Sorry, that's not a valid number")
#
# # 1.1 number guesser if you let the user guesses the count
# #
# # print("Welcome to my slot machine, try to win! ")
# # lower = int(input("Enter a lower bound: "))
# # upper = int(input("Enter a upper bound: "))
# #
# # x = random.randint(lower, upper)
# #
# # total = math.ceil(math.log(upper - lower + 1, 2)) # likes u = 100, low = 1 become 100-1 99 +1 = log (100,2) = 6,xx ceil -> 7
# #
# # print(f"Your total guesses is {total}, you have {total} guesses left.")
# #
# # count = 0
# # counts = 7
# # while count < total:
# #     guess = int(input(f"Guess a number between {lower} and {upper}: " ))
# #     if guess == x:
# #
# #         print(f"Congratulations, you guessed the number in {counts} count left.")
# #         break
# #     elif guess != x:
# #         count += 1
# #         counts -= 1
# #
# #         print(f"Sorry, you guessed wrong, you have  {counts} count left.")
# #
# #     else:
# #         print("Invalid guess.")
# #
# # print(f"You have {counts} guesses left. The actual number is {x}.")
#
#2.2 Word Guesser


print("Welcome to Guessing Game 2.0\n")
name = input("What's your name: ")

print(f"Hello {name}, good luck for you! ")

words = ["Apple" ,"Banana", "Chair", "Window", "Ocean", "Cloud", "Tiger", "Guitar", "Castle", "Robot",
    "Candle", "Bridge", "Pizza", "Moon", "Elephant", "Rainbow", "Mountain", "Camera", "Dragon", "Spider",
    "Balloon", "Treasure", "Laptop", "Airplane", "Clock", "Chocolate", "Mirror", "Diamond", "Jellyfish", "Volcano",
    "Forest", "Book", "Pencil", "Train", "Circus", "Pirate", "Snowman", "Rocket", "Turtle", "Starfish",
    "Iceberg", "Blanket", "Unicorn", "Sandwich", "Desert", "Castle", "Bottle", "Magic", "Planet", "Butterfly",
    "Crown", "Ghost", "Hammer", "Radio", "Witch", "Soap", "Flower", "Cloud", "Ring", "Cookie",
    "Shark", "Doctor", "Monster", "Lion", "Key", "Garden", "Treasure", "Phone", "Backpack", "Candle",
    "Pizza", "Camera", "Banana", "Balloon", "Ice cream", "Ladder", "Hospital", "Jelly", "Shadow", "King",
    "Queen", "Chess", "Circus", "Wizard", "Cave", "Clock", "Bread", "Tower", "Cave", "Tent",
    "Sword", "Candy", "Storm", "Whale", "Bridge", "Piano", "Mountain", "River", "Treasure", "Castle"]

word = random.choice(words)


guesses = ''
count = 12

while count > 0: # selama count lebih dari 0, yg di bwah bakal ngulang terus
    guess = input("Guess the characters: ")

    if len(guess) != 1: # karnea cuma ambil 1 char
        print("Please enter a single character.")
        continue # balik ke awal loop

    guesses += guess # guesses yg tadiny kosong ditambahin char yg kita input

    display = "" # display kosong
    for c in word: # untuk setiap character di dalam word ( brrti smw)
        if c.lower() in guesses: # apabila ada semua character di dalam guesses
            display += c  # display ny nambah char jadi misalnya display = "A"
        else: #selain itu display menambahkan _
            display += "_"
    print(f"Word, {display}")

    if "_" not in display:
        print(f"Congratulations, You guessed the word!, the word was {word} ")
        break
    count -= 1
    if count == 0:
        print(f" Game Over! The word was {word} ")



# this is guessing game 3


# print("Guessing game 3.0")
# print("==========================")
#
# name = input("What is your name? ")
# print(f"Hello, welcome to the game! {name}")
#
# words = ["Apple"] #,"Banana", "Chair", "Window", "Ocean", "Cloud", "Tiger", "Guitar", "Castle", "Robot",
# #       "Candle", "Bridge", "Pizza", "Moon", "Elephant", "Rainbow", "Mountain", "Camera", "Dragon", "Spider",
# #       "Balloon", "Treasure", "Laptop", "Airplane", "Clock", "Chocolate", "Mirror", "Diamond", "Jellyfish", "Volcano",
# #       "Forest", "Book", "Pencil", "Train", "Circus", "Pirate", "Snowman", "Rocket", "Turtle", "Starfish",
# #       "Iceberg", "Blanket", "Unicorn", "Sandwich", "Desert", "Castle", "Bottle", "Magic", "Planet", "Butterfly",
# #       "Crown", "Ghost", "Hammer", "Radio", "Witch", "Soap", "Flower", "Cloud", "Ring", "Cookie",
# #       "Shark", "Doctor", "Monster", "Lion", "Key", "Garden", "Treasure", "Phone", "Backpack", "Candle",
# #       "Pizza", "Camera", "Banana", "Balloon", "Ice cream", "Ladder", "Hospital", "Jelly", "Shadow", "King",
# #       "Queen", "Chess", "Circus", "Wizard", "Cave", "Clock", "Bread", "Tower", "Cave", "Tent",
# #       "Sword", "Candy", "Storm", "Whale", "Bridge", "Piano", "Mountain", "River", "Treasure", "Castle"]
#
# word = random.choice(words).lower()
# print(f"DEBUG CHOSEN : {word} ")
# guesses = set()
# live = 3
#
# while live > 0: # di bawah akan ngulang terus selama count > 0
#
#     guess = input("Guess the characters! ").lower()
#
#
#     if guess in word:
#         guesses.add(guess)
#         print(f"DEBUG GUESSED : {guesses} ")
#
#     if all(c in guesses for c in word): #this means if all c from guesses in words, then below will happen , its like ex apple, if all character u've guessed for a,p,p,l,e in word (apple)
#         print(f"You guessed the word! {word}")
#         break
#
#     elif guess not in word:
#         live -= 1
#         print(f"Sorry, that's not the word.")
#
#     if live == 0:
#         print(f"You lose! the word was {word}! ")
#
#     for c in word:
#         if c in guesses:
#             print(c)
#         else:
#             print("_")

#Guessing game 4.0 (new feature)
# print("Guessing game 4.0")
# print("==========================")
#
# name = input("What is your name? ")
# print(f"Hello, welcome to the game! {name}")
#
# words = ["Apple""Banana", "Chair", "Window", "Ocean", "Cloud", "Tiger", "Guitar", "Castle", "Robot",
#        "Candle", "Bridge", "Pizza", "Moon", "Elephant", "Rainbow", "Mountain", "Camera", "Dragon", "Spider",
#         "Balloon", "Treasure", "Laptop", "Airplane", "Clock", "Chocolate", "Mirror", "Diamond", "Jellyfish", "Volcano",
#         "Forest", "Book", "Pencil", "Train", "Circus", "Pirate", "Snowman", "Rocket", "Turtle", "Starfish",
#         "Iceberg", "Blanket", "Unicorn", "Sandwich", "Desert", "Castle", "Bottle", "Magic", "Planet", "Butterfly",
#         "Crown", "Ghost", "Hammer", "Radio", "Witch", "Soap", "Flower", "Cloud", "Ring", "Cookie",
#         "Shark", "Doctor", "Monster", "Lion", "Key", "Garden", "Treasure", "Phone", "Backpack", "Candle",
#        "Pizza", "Camera", "Banana", "Balloon", "Ice cream", "Ladder", "Hospital", "Jelly", "Shadow", "King",
#         "Queen", "Chess", "Circus", "Wizard", "Cave", "Clock", "Bread", "Tower", "Cave", "Tent",
#         "Sword", "Candy", "Storm", "Whale", "Bridge", "Piano", "Mountain", "River", "Treasure", "Castle"]
#
# word = random.choice(words).lower()
# guesses = set()
# guessed_c = [False] * len(word) # - > it become [false], [false], [false], [false], [false], et cetera
# live = 3
#
# while live > 0: # di bawah akan ngulang terus selama count > 0
#
#     guess = input("Guess the characters! ").lower()
#
#
#     if guess in word:
#         for i, c in enumerate(word): # untuk setiap indeks dan character di dalam word apple - > 0, a: 1, p et cetera
#             if guess == c and not guessed_c[i]: # kalau input == character di dalam apple, lalu yg satuny ngecek kalo index yg ini uda pernah di guess apa blm
#                 guessed_c[i] = True
#                 guesses.add(guess) # menambahkan guess ke dalam list guesses
#                 break
#
#
#     if all(guessed_c): #this means if all c from guesses in words, then below will happen , its like ex apple, if all character u've guessed for a,p,p,l,e in word (apple)
#         print(f"You guessed the word! {word}")
#         break
#
#     elif guess not in word:
#         live -= 1
#         print(f"Sorry, that's not the word.")
#
#     if live == 0:
#         print(f"You lose! the word was {word}! ")
#
#     for i, c in enumerate(word):
#         if guessed_c[i]:
#             print(c)
#         else:
#             print("_")








      # guesses += guess
    #
    #  for c in word: # for a p p l e in the apple word, if else below will loop
    #    if c.lower() not in word: # if a p p l e not in apple, below will do
    #      print("You're wrong. Try again! ")
    #      live -= 1
    #      count -= 1
    #
    #      #elif c in word:
    # #     print(f"Current guess: {guess}, keep going!")
    # #     count -= 1
    # # else:
    # #     print("Invalid guess. Try again.")



