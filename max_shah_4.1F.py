import random
import time

def displayTitle(titleFilePath):
    ''' Displays the ASCII art title of the game retrieved from a file. The function attempts to open the file
    and prints each line of the file, removing newline characters ('\n'). The paramater titleFilePath is the
    path to the file containing the ASCII title. If the file is not found or there is an I/O error, the function
    displays an appropriate error message and exits the application. '''
    try:
        fo = open(titleFilePath)
        for line in fo:
            print(line.rstrip())
        fo.close()
    except FileNotFoundError:
        print("An error occurred while trying to access", titleFilePath, "...Exiting application.")
        exit()
    except IOError:
        print("An error occurred while trying to access file...Exiting application.")
        exit()
        

def displayMenu():
    ''' Displays a menu interface and continuously presents a menu of options. It prompts the user to input a
    number between 1 and 4 to make a selection. If an invalid number or input is provided, it displays an error
    message and prompts the user for a valid choice. The function then returns the choice. '''
    menu = ['Enter Personal Details', 'Start Game', 'Add words', 'Quit Game']
    while True:
        try:
            count = 1
            for item in menu:
                print(count,'-', item)
                count += 1

            print('')
            userIn = int(input('Enter your choice(1-4): '))
            if userIn >=1 and userIn <=4:
                return userIn
            else:
                print('\nInvalid Choice. Please enter a number between 1 and 4.')
                print('')
        except ValueError:
            print('\nInvalid input. Please enter a valid number.')
            print('')
            

def generateRandomWord(wordsFilePath):
    ''' Generates a random word to be used in the game. If the file is found, the function reads a random word
    from it. If the file is not found, it generates a random word from a backup list. The paramater wordsFilePath is
    the path to the file containing the list of words. If there is an I/O error
    it displays an apporpraite message and exits the application. '''
    try:
        fo = open(wordsFilePath, 'r')
        lines = fo.readlines()
##        numberOfLines = len(lines) #testing purposes
        fo.close()
        
        return random.choice(lines).strip().lower()

    except FileNotFoundError:
        print("\nWords file not found. Backup words will be used instead.")
        backupWords = ['apple', 'banana', 'orange', 'strawberry', 'pineapple', 'grape', 'watermelon', 'kiwi', 'peach', 'mango']
        return random.choice(backupWords)
    
    except IOError:
        print("An error occurred while trying to fetch the word. Exiting application...")
        exit()

##    else:
##
##        lines = fo.readlines()
##        numberOfLines = len(lines)
##        fo.close()
## 
##        cnt = 0
##        line = randint(1,numberOfLines)
##
##        #print(line) # testing purposes
##            
##        while cnt != line:
##            contents = fo.readline()
##            cnt += 1
##        return contents
##        #print('\n'+str(cnt),contents) # testing purposes
    

myList = []

def loadGameUIImages(FilePath):
    '''Loads UI images from the specified file and stores them in a list. The parameters is FilePath wich is the
    path to the file containing the UI images. Handles FileNotFoundErrors and IOError and display an appropriate
    message.'''
    global myList
    try:
        fo = open(FilePath)
        myList = fo.read().split("\n\n")  # creates a new item in the list when it encounters 2 newline characters
        fo.close()
    except FileNotFoundError:
        print("File", FilePath, "not found. Exiting application...")
        exit()
    except IOError:
        print("An error occurred while trying to access file. Exiting application...")
        exit()


def updateUI(stage):
    '''Updates UI based on game stage. The parameter stage is the current stage of the game'''
    global myList
    if stage < len(myList):
        print(myList[stage])
    else:
        print("No image available for stage", stage)


def enterPersonalDetails():
    ''' Collects personal details from the user. Asks the user to input personal details including
    username, name, surname, and age. Username is necessary for highscore display. Age must be a valid number. '''
    
    print("\nNote: Nobody can access your personal data. \nThe username will be displayed on the highscore table if you earned enough score to be displayed. \nIf you don't enter a username, you will not be displayed on the highscore table, even if you are egligible. ")
    print('')
    username = input('Please enter a username: ').strip()
    name = input('Please enter your name: ').capitalize().strip()
    surname = input('Please enter your surname: ').capitalize().strip()

    while True:
        try:
            age = int(input('Please enter your age: '))
            break
        except ValueError:
            print('Invalid input! Please enter a valid age as a number.')
    print('\nThank You!')


def addWords(FilePath):
    ''' Adds a specified number of words to a file. Asks the user to enter the number of words (up to 10) to
    add to the file specified by 'FilePath'. FilePath is the path to the file where the words will be added.
    Each word entered will be written on a new line in the file. '''
    while True:
        try:
            numberOfWords = int(input('How many words would you like to add (up to 10 at a time): '))
            if 0 < numberOfWords <=10:
                fo = open(FilePath, "a")
                
                for i in range(numberOfWords):
                    word = input('Enter a word: ').capitalize().strip()
                    fo.write(word+'\n')
                fo.close()
                print('\nWord/s successfully added!')
                break
            
            else:
                print("Please enter a number between 1 and 10.\n")

        except ValueError:
            print('Invalid input! Please enter a valid number.\n')

        except IOError:
            print('An error occurred while trying to write to the file.\n')


def quitGame():
    '''  Asks the user for confirmation to exit the game. Accepts 'Yes'/'y' or 'No'/'n' input.
    If the user types ('Yes'/'y'), the function exits the game. If the user types ('No'/'n'),
    it returns to the main menu. '''
    while True:
        choice = input('\nAre you sure you want to quit? (Type Yes/y or No/n): ').strip().lower()

        if choice != 'yes' and choice != 'no' and choice !='y' and choice !='n':
            print('Invalid Input! Please check that you typed either Yes or No')
        else:
            if choice == 'yes' or choice == 'y':
                print('Exiting... Please press Ok to Exit. \nIf you do press Cancel, you can press the X in the top right corner to Exit.')
                time.sleep(1)
                exit()
            else:
                print('Returning to Main Menu...')
                time.sleep(1)
                return


def hangman():
    ''' Loads a random word for the game from a file and displays the game's UI. The player has 6 attempts to
    guess the word or can exit the game by typing 'quit'. The game ends when the player wins, loses, or types 'quit'.
    Scoring: 
        - Winning: +25 points
        - Correct Guess: +10 points
        - Incorrect Guess: -2 points '''

    wordsFilePath = 'ListOfWords.txt'
    randomWord = generateRandomWord(wordsFilePath)

    uiFileName = 'hangmanDrawings.txt'
    loadGameUIImages(uiFileName)

    score = 0
    attempts = 6
    guessed = []

    print("\nYou have 6 guesses.\n\nScoring:\nWin - 25 points\nCorrect Guess - 10 points\nIncorrect Guess - -2 points\n\nType 'quit' to return to the Main Menu\nGood Luck!\n")

    current_stage = 0
    updateUI(current_stage)

    print('')

    #print('\n'+generateRandomWord(wordsFilePath)+'\n')# testing purposes

    #print(len(randomWord) * '_ ')

    while attempts > 0:
        display = ''
        for letter in randomWord:
            if letter in guessed:
                display += letter + ' '
            else:
                display += '_ '

        print(display)

        guess = input('\nGuess a letter: ').lower().strip()
        #print('')

        if guess == 'quit':
            break

        if len(guess) != 1:
                print("Invalid input. Please enter a single letter.")
                print('')
                continue

        if not guess.isalpha() :
            print('Invalid input. Please enter a letter.')
            #print('')
            continue

        if guess in guessed:
                print("You already guessed that letter.")
                print('')
                continue

        guessed.append(guess)
        if guess not in randomWord:
            attempts -= 1
            if score == 0:
                print('Incorrect guess! Attempts left: ' + str(attempts))
                print('Score: ' + str(score) + '\n')
            else:
                score -= 2
                print('Incorrect guess! Attempts left: ' + str(attempts))
                print('-2 score. Score: ' + str(score) + '\n')
            current_stage += 1
            updateUI(current_stage)      
            print('')
            if attempts == 0:
                print('Sorry, you lost! You had ' + str(score) + ' The word was:', randomWord.capitalize())
                break
        else:
            score += 10
            print('That is a correct letter!')
            print('+10 score. Score: ' + str(score) + '\n')
            updateUI(current_stage)
            print('')
            if all(letter in guessed for letter in randomWord):
                score += 20
                print('Congratulations! You won with ' + str(score) + ' score and ' + str(attempts) + ' attempts left! The word was ' + randomWord.capitalize() +'.')
                break

    print('\nThank you for playing!\n\nReturning to Main Menu...\n')
    time.sleep(1.5)
 
             
# main code starts here
wordsFilePath = 'ListOfWords.txt'
filename = 'hangman.txt'

displayTitle(filename)

while True:
    userChoice = displayMenu()
    #print('\n'+str(userChoice)) #testing purposes

    if userChoice == 1:
        enterPersonalDetails()
        print('')
        
    elif userChoice == 2:
        hangman()
        
    elif userChoice == 3:
        addWords('ListOfWords.txt')
        print('')
        
    elif userChoice == 4:
        quitGame()
        print('')

#generateRandomWord(wordsFilePath)
##print('\n'+generateRandomWord(wordsFilePath)) # testing purposes
##
##uiFileName = 'hangmanDrawings.txt'
##loadGameUIImages(uiFileName)
##
##current_stage = 0
##updateUI(current_stage)
##         
##for item in myList:
##    print(item)       #testing purposes

