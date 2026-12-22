Make a program to play the Hangman game.

If you're not familiar with Hangman, it works something like this:

        ________________
       /\               |
       \/               |
        |               |
     -------            |
        |               |
        |               |
       /\               |
      /  \              |
                  ______|_____

    __ __ __ __ __ __

The spaces at the bottom represent letters of a word - in this case, the word is six letters long. On each turn, the player must guess the a letter. If the letter is in the word, it's added to the bottom, like this:

        ________________
        |               |
                        |
                        |
                        |
                        |
                        |
                        |
                        |
                  ______|_____

    b __ b b __ __

If the letter isn't in the word, a body part is added to the hangman and the letter is added below the word:

        ________________
       /\               |
       \/               |
                        |
                        |
                        |
                        |
                        |
                        |
                  ______|_____

    b __ b b __ __

    a

If the player gets all the letters in the word, they win. If the hangman's body is completed before the player guesses the word, they lose.

Build an app for playing Hangman. The computer can generate the words from a pre-set list you provide.

Think carefully about the objects you'll use before starting.
