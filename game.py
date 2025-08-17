class Game :
  def __init(self):
    self.claim = 6
    self.remainingClaim = 6
    self.word = ""
    self.tempList = []
    self.char = ""
    self.encryptedWord = ""
    self.index = (int)(0)
    self.newGame = ""

  def encryptWord(self):
      self.encryptedWord = "_" * len(self.word)

  def getGuess(self):
      self.char = input("Enter a char :").upper()

  def checkChar(self):
    if self.char in self.word:
        for i in range(len(self.word)):
            if (list(self.word)[i] == self.char):
                self.tempList = list(self.encryptedWord)
                self.tempList[i] = self.char
                self.encryptedWord = "".join(self.tempList)
    else:
        self.remainingClaim = self.remainingClaim -1

    self.writeHangman(self.claim - self.remainingClaim)
    print('Your remaining claims : {0}'.format(self.remainingClaim))
    print(self.encryptedWord)

  def checkWinOrLose(self):
       self.checkChar()

       if (self.remainingClaim > 0 and self.encryptedWord == self.word):
         print("Congratulations you win.")
         self.newGame = input("Do you want to play a new game ? (Y/N)").upper()
         if (self.newGame == "Y"):
             self.playGame()
         else:
            print("Game is over. See you.")
            self.char = "-1"

       elif (self.remainingClaim > 0 and self.encryptedWord != self.word):
           self.getGuess()
       
       else:
        print("You lost !")
        self.newGame = input("Do you want to play a new game ? (Y/N)").upper()
        if (self.newGame == 'Y'):
            self.playGame()
        else:
            print("Game is over. See you.")
            self.char = "-1"

  def playGame(self):
    self.claim = 6
    self.remainingClaim = 6
    self.word = "HANGMAN"
    self.char = ""
    self.encryptedWord = ""
    self.index = 0
    self.newGame = ""

    self.encryptWord()
    self.getGuess()
    
    while(self.char != "-1"):
        self.checkWinOrLose()

  def writeHangman(self,counter):
      if (counter == 0):
          print("----")
          print("|   |")
          print("|")
          print("|")
          print("|")
          print("--")

      elif (counter == 1):
          print("----")
          print("|   |")
          print("|   O")
          print("|")
          print("|")
          print("|")
          print("--")

      elif (counter == 2):
          print("----")
          print("|   |")
          print("|   O")
          print("|   |") 
          print("|")
          print("|")
          print("|")
          print("--")

      elif (counter == 3):
          print("----")
          print("|   |")
          print("|   O")
          print("|  /|") 
          print("|")
          print("|")
          print("|")
          print("--")

      elif (counter == 4):
          print("----")
          print("|   |")
          print("|   O")
          print("|  /|\\") 
          print("|")
          print("|")
          print("|")
          print("--")

      elif (counter == 5):
          print("----")
          print("|   |")
          print("|   O")
          print("|  /|\\") 
          print("|  /")
          print("|")
          print("|")
          print("--")

      elif (counter == 6):
          print("----")
          print("|   |")
          print("|   O")
          print("|  /|\\") 
          print("|  / \\")
          print("|")
          print("|")
          print("--")


if __name__ == "__main__":
    game = Game()
    game.playGame()
      


