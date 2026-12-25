# the-mystery-calculator

A Christmas cracker gift expressed as code.

I got this game as the prize from a Christmas cracker. I didn't pay much attention to it until my sister started playing with it and took me through it. Watching her debug a maths error she made when calculating my number got me thinking about the data structure of the cards. Once I realised it's a collection of matrices, and we only care about two variables, I realised I could express the game as code.

It took two and a half hours to build the MVP, and another hour or so the next day to refine it into what is the Python version of the game you can play in the terminal. V2 will be a rewrite in JavaScript so I can put it up on GitHub Pages as a static site anyone can play.

## Instructions

The complete set consists of 6 cards, printed with a series of numbers, Show all the cards to a friend and ask him or her to select one number from any one card. Show the other five cards to your friend asking him or her to say whether the number appears on these cards. Take all the cards on which your friend says the number appears, add together the top left-hand corner number of each card and the total is the number your friend entered.
