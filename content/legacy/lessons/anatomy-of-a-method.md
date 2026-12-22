Here's a method for you to write:

``` prettyprint

  def add(number1, number2)
    return number1 + number2
  end
```

Every method starts with the keyword `def` (to "define" a method) and ends with the keyword `end`. Keywords are reserved by Ruby for special purposes and can't be used as a variable name.

Method names must start with a lowercase letter. Conventionally, they are all lowercase, and words are separated by underscores. This style is called **snake case**, probably because the underscores look vaguely snakes between the words. Don't look at me that way. I didn't make it up.

Side note: IRB will indent your code automatically, and it may be slightly different from how I write the indentation here. The IRB prompt may also change after the first line to look like `?>`, indicating that it's waiting for you to type the `end` keyword before running your code. Just like with unclosed strings, if you get stuck and IRB doesn't seem to be doing anything, check to see if you forgot to close a `def` with an `end`.

Let's step through exactly what happens if we call `add(3,5)`:

1.  We call the `add` method with the arguments `(3,5)`.
2.  The `add` method is run. `number1` is set equal to 3, and `number2` is set equal to 5.
3.  `3 + 5` is run.
4.  The result of `3 + 5` is returned.
5.  The `add` method ends.

Notice my variables names: `number1` and `number2`. I could have called them `n1` and `n2`, and it would have taken less typing. But the name `number1` very clearly expresses what the variable is for, whereas `n1` will require another programmer (or my future self, when I come back to my code in a few months and don't remember exactly how it works) to figure it out from context. In this example, it would be pretty obvious what `n1` is for. But if you practice choosing descriptive names now and resisting the temptation to abbreviate, you will be in the habit of doing it when you're writing more complex code where it matters more.

Now, create a `subtract` method, based on the `add` method above. Don't be tempted to call it `sub`. Think about what else the name **sub** could mean: substitute, for example.
