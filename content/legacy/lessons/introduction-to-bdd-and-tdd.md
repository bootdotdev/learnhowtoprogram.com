To review, here's our understanding of the BDD process so far:

1.  We write a spec that contains a description and example of a behavior. This helps us think through *what* our code should do before getting caught up in *how* to write it.
2.  We implement the behavior that the spec describes.

When we use BDD to guide our programming, we only write one spec at a time. This helps us break our problem down into small, manageable pieces, and focus on one thing at a time. Let's update our BDD flow:

1.  **We choose *one* behavior to build. This helps us break down our problem and stay focused.**
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  We implement the behavior that the spec describes.

The next rule of BDD is to write the simplest possible code to satisfy the spec you're currently working on. If we write code that is any more complex, then we've done more than the spec describes, and we should write another spec first. For example, let's say we wrote a spec that says "The soda machine sounds an alarm if somebody tries to tip it over." Now, as we're building our soda machine, we realize that the alarm should stop sounding if the machine stops tipping. Before implementing that behavior, we need to write a spec first!

1.  We choose *one* behavior to build. This helps us break down our problem and stay focused.
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  We implement the behavior that the spec describes **with the simplest code possible to make the spec pass. This forces us to always write a spec before building anything.**

Now, you can imagine that, if we had a way to automatically run the specs above to insert quarters, press buttons, and check for sodas, we could use them for quality control of our vending machines. And in fact, the specs we're about to start writing for our code double as automated tests to make sure that our programs are working properly. BDD is also (in fact, more commonly) called test-driven development, or TDD, for this reason. Here's how we integrate testing into our BDD flow:

1.  We choose *one* behavior to build. This helps us break down our problem and stay focused.
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  We implement the behavior that the spec describes with the simplest code possible to make the spec pass. This forces us to always write a spec before building anything.
4.  **We check that the spec we're working on passes, to make sure the behavior is implemented correctly.**
5.  **We check that all the specs pass, to make sure we haven't broken anything else by implementing the most recent behavior.**

These automated tests are a huge benefit of BDD. When you strictly follow the practice of only using the simplest code possible to make the spec pass, and always writing a spec before coding a behavior, you can change your code with great confidence, knowing that if you accidentally break something, you'll know immediately.

One way that we make sure we're always writing specs before writing our code is by running our most recent spec before coding the behavior. The spec should fail, because the behavior isn't coded yet. This has the added benefit of making sure we're testing the right thing: if the spec passes unexpectedly, then we wrote our test wrong.

1.  We choose *one* behavior to build. This helps us break down our problem and stay focused.
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  **We run our spec and make sure it fails.**
4.  We implement the behavior that the spec describes with the simplest code possible to make the spec pass. This forces us to always write a spec before building anything.
5.  We check that the spec we're working on passes, to make sure the behavior is implemented correctly.
6.  We check that all the specs pass, to make sure we haven't broken anything else by implementing the most recent behavior.

The final step of BDD is *refactoring*: improving the implementation of the code without changing its interfaces. Often, you'll find that it's difficult to figure out how to solve a problem at first, and you end up writing sloppy, hard-to-understand code to get it working. Once it's working and your spec passes, you can go back and clean it up. And because your specs double as tests, you can be sure that if you accidentally break something while you're cleaning up, you'll know and can fix it quickly.

1.  We choose *one* behavior to build. This helps us break down our problem and stay focused.
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  We run our spec and make sure it fails.
4.  We implement the behavior that the spec describes with the simplest code possible to make the spec pass. This forces us to always write a spec before building anything.
5.  We check that the spec we're working on passes, to make sure the behavior is implemented correctly.
6.  We check that all the specs pass, to make sure we haven't broken anything else by implementing the most recent behavior.
7.  **We refactor our code.**

The BDD cycle is often called the red-green-refactor cycle: we writing a failing test (red), we write just enough code to get it to pass (green), and we improve it (refactor).

## Cheat sheet

The BDD cycle:

1.  We choose *one* behavior to build. This helps us break down our problem and stay focused.
2.  We write a spec that contains a description and an example of that behavior. This helps us think through *what* we're building before getting caught up in *how* to build it.
3.  We run our spec and make sure it fails.
4.  We implement the behavior that the spec describes with the simplest code possible to make the spec pass. This forces us to always write a spec before building anything.
5.  We check that the spec we're working on passes, to make sure the behavior is implemented correctly.
6.  We check that all the specs pass, to make sure we haven't broken anything else by implementing the most recent behavior.
7.  We refactor our code.
