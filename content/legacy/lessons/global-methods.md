Now that you know the basics of Ruby syntax and logic, the next step is to write our own methods. We don't know enough yet to create methods that act on objects, but there's another, simpler kind of method: a **global method**. (Global methods actually do act on an object, but it's a bit technical. I'll give you a more accurate description later on.)

Here's a global method to try out:

``` prettyprint

  rand(6)
```

This gives a random integer greater than or equal to 0 and less than 6. `puts` is also a global method:

``` prettyprint

  puts('hello world!')
```

In Ruby, the parentheses around method arguments are actually optional, so long as it's clear what you're trying to do without them there. For example, `puts` is usually written like this:

``` prettyprint

  puts 'hello world!'
```

Now, let's make a global method of our own:

``` prettyprint

  def add(number1, number2)
    number1 + number2
  end
```

Every method starts with the keyword `def` (to "define" a method) and ends with the keyword `end`.

Method names must start with a lowercase letter. Conventionally, they are all lowercase, and words are separated by underscores. This style is called **snake case**, probably because the underscores look vaguely snakes between the words. Don't look at me that way. I didn't make it up.

Side note: IRB will indent your code automatically, and it may be slightly different from how I write the indentation here. The IRB prompt may also change after the first line to look like `?>`, indicating that it's waiting for you to type the `end` keyword before running your code. Just like with unclosed strings, if you get stuck and IRB doesn't seem to be doing anything, check to see if you forgot to close a `def` with an `end`.

Let's step through exactly what happens if we call `add(3,5)`:

1.  We call the `add` method with the arguments `(3,5)`.
2.  The `add` method is run. `number1` is set equal to 3, and `number2` is set equal to 5.
3.  `3 + 5` is run.
4.  The result of `3 + 5` is returned.
5.  The `add` method ends.

In Ruby, the last line of code that is evaluated is automatically returned from the method - no need to use the `return` keyword.

For practice, you should create `subtract`, `multiply`, and `divide` methods, based on the `add` method above.

## Cheat sheet

In Ruby, nothing is a function; everything is a method. If a method isn't called on something, it's called a global method:

``` prettyprint
puts('hello world!')
rand(6)
```

Defining a global method:

``` prettyprint
def add(number1, number2)
  number1 + number2
end
```

The last line of code that is evaluated is automatically returned from the method.
