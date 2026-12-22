You've learned how to do some pretty cool things with HTML, CSS, and JavaScript. Now, we're going to start working on how to solve more difficult problems in programming. Programmers often face a few related challenges when we're building software:

- We have to solve a problem but don't understand it fully, so we can't figure out the solution all at once in our heads.
- The code we write is complicated and difficult to understand, both for other developers and for ourselves, especially if we have to revisit the code after a while of not working on it.
- When we try to add or change something in the code we write, we accidentally break something else - and often don't realize it until our users complain.

In the last decade or so, an approach called behavior-driven development, or BDD, has gained popularity to help overcome these problems. The idea behind BDD is simple: first, we describe the way our program should behave; second, we make our program behave that way; and finally, we clean up the code we wrote.

To make an analogy in the physical world, let’s say we're building a vending machine. Here’s a description of one behavior of the machine:

1.  Someone inserts four quarters.
2.  She presses the button labeled Diet Dr. Mountain Cola.
3.  A bottle of Diet Dr. Mountain Cola should come out the bottom hatch.

Notice that nowhere in this description do we include anything about *how* the vending machine works; we are only describing *what* it does. This is perhaps the most important thing to understand about BDD: each time we want to build something, we describe what it should do *before* we figure out how to make it do that thing. In our vending machine example above, we’ve said nothing about how the machine goes from receiving a few quarters and the press of a button to dispensing the appropriate soda; there’s no explanation of the gears, scales, or machinery that makes it work. We only know the inputs - 4 quarters and a button press - and the output - a bottle of Diet Dr. Mountain Cola.

In BDD, this kind of description is referred to as a **spec**, short for *specification*. Specs usually come with a description of the general behavior they illustrate. For the spec above, the description might be “The vending machine dispenses a soda after the user deposits four quarters and chooses a beverage."

Here’s another spec:

"The vending machine does not dispense a soda if less than 4 quarters are inserted."

1.  Someone inserts 3 quarters.
2.  She presses the button labeled Diet Dr. Mountain Cola.
3.  Nothing should come out the bottom hatch.

Specs are sometimes referred to as **examples**, because the step-by-step instructions contain an example of how the system should work.

Think about vending machines you've used. In some, you press a button with a picture of what you want. In others, you have to use a more complex system menus, letters, and numbers. Leaving aside the question of what's actually in the vending machines, which would you rather use? Most people would agree that pressing a single button with a pictorial representation is preferable to entering letters and numbers on a keypad.

The biggest reason we use BDD is so that we think through the **interfaces** to our program before we build the **implementation**. The interfaces refer to what we put in and what comes out - in our vending machine example, the inputs are quarters and buttons, and the output is a soda (or nothing). We want our code to resemble vending machines that have buttons with pictures, not vending machines with menus, letters, and numbers. When you start by writing the code first, you'll find that you end up with complex, hard-to-understand interfaces. Writing specs first will help you design easy-to-understand interfaces before you get caught up in the code.

## Cheat sheet

In behavioral-driven development, or BDD, first, we describe the way our program should behave; second, we make our program behave that way; and finally, we clean up the code we wrote.

Each time we want to build something, we describe what it should do *before* we figure out how to make it do that thing.

In BDD, the descriptions of a behavior is referred to as a **spec**, short for *specification*.

Specs are sometimes referred to as **examples**, because their step-by-step instructions contain an example of how the system should work.

Writing specs first will help you design easy-to-understand interfaces before you get caught up in the code.
