# Get 6 chances to guess a 5-letter word

import random
words = []

with open("better_words.txt") as file:
    for word in file:
        words.append(word)

# print(words)

text = """Welcome to this game
Rules : 'Get 6 chances to guess a 5-letter word'
Good luck
Type a 5-letter word and press enter (it should only have letters)
    Green  -> Exists in the final word and is in it's correct position
    Yellow -> Exists in the final word and is in the wrong position
    Red    -> Doesn't exist in the final word
To exit  -> type 'quit'"""

def play():
    word = words[random.randint(0,len(words))]
    # word = "water"
    word = word.strip()
    # print(word)
    print("\033[93m" + text + "\033[0m")

    letters = ['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']
    guessed_correctly_pos = []
    guessed_correctly = []
    guesses = []

    def print_word(guessed_word):
        print(f"\033[{guess_no-1}A", end="") # magnificaun as the frénch say
        print_temp = ''
        for i in range(len(guessed_word)):
            if(guessed_word[i] in word):
                if guessed_word[i] == word[i]:
                    print_temp += "\033[92m" + " " + guessed_word[i] + " " +  "\033[0m"
                    guessed_correctly_pos.append(word[i])
                else:
                    print_temp += "\033[93m" + " " + guessed_word[i] + " " +  "\033[0m"
                    guessed_correctly.append(word[i])
            else:
                print_temp += "\033[31m" + " " + guessed_word[i] + " " +  "\033[0m"
        guesses.append(print_temp)
        if(guessed_word == word):
            won = True
        for i in range(len(guesses)):
            print(i+1,guesses[i])
        # print(guessed_correctly_pos)
        # print(guessed_correctly)
        

    guess_no = 1
    won = False

    while(guess_no < 7):
        guess = input("\t>").strip()
        if(guess == 'quit'):
            print("\033[A\033[2K", end="")
            break
        if(len(guess) != 5):
            print("\033[A\033[2K", end="")
            continue
        bad = 0
        for letter in guess:
            if(letter not in letters):
                print("\033[A\033[2K", end="")
                bad = 1
                break
        if bad:
            continue
        guess_no += 1
        print_word(guess)
        if(guess == word):
            print("You have won !")
            break

play()