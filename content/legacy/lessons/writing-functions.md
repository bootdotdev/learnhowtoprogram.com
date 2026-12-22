Now that we know how to use a couple JavaScript functions, let's write some ourselves.

We're going to write a very simple function to start:

``` prettyprint

  var sayHi = function() { alert('Hello from Epicodus!'); };
  sayHi();
```

`sayHi()` simply pops up a dialog box with the text *Hello from Epicodus!*. This isn't terribly useful, so let's write a slightly more interesting function:

``` prettyprint

  var saySomething = function(whatToSay) { alert(whatToSay); };
  saySomething("hello");
```

As you know, we call `"hello!"` an **argument** to the function `saySomething()`. In the `saySomething()` function, that argument is assigned to the variable `whatToSay` - we call that variable a **parameter**. If you're confused about the difference between arguments and parameters, just remember that the argument is the information you pass in, and the parameter is the variable that receives the argument. In this case, `"hello!"` is the argument, and `whatToSay` is the parameter. The parameter can then be used just like any other variable.

Okay, on to another, slightly more complex function:

``` prettyprint

  var add = function(number1, number2) { return number1 + number2; };
  add(3, 5);
```

The `return` keyword tells JavaScript to return the result from that line of code. Without a `return`, JavaScript will return `undefined` from the function, which is JavaScript's way of saying something does not have a value.

Let's step through exactly what happens if we call `add(3, 5)`:

1.  We call the `add` function with the arguments `(3, 5)`.
2.  The `add` function is run. The parameter `number1` is set equal to 3, and the parameter `number2` is set equal to 5.
3.  `3 + 5` is run.
4.  The result of `3 + 5` is returned.
5.  The `add` function ends.

Notice our variables names: `number1` and `number2`. We could have called them `n1` and `n2`, and it would have taken less typing. But the name `number1` very clearly expresses what the variable is for, whereas `n1` will require another programmer (or your future self, when you come back to your code in a few months and don't remember exactly how it works) to figure it out from context. In this example, it would be pretty obvious what `n1` is for. But if you practice choosing descriptive names now and resisting the temptation to abbreviate, you will be in the habit of doing it when you're writing more complex code where it matters more.

## Cheat sheet

Example function:

``` prettyprint
var add = function(number1, number2) { return number1 + number2; };
add(1, 2);
```

An **argument** is what you pass into a function or method; a **parameter** is a variable that's assigned to the argument. Above, `number1` and `number2` are parameters, and `1` and `2` are arguments.

Use descriptive variable names so that your code is easily readable. Don't be tempted to abbreviate.
