Try this:

``` prettyprint

  var myNumber = 45;
  myNumber;
```

`myNumber` is a **variable** that we set equal to 45. On the second line, when we type `myNumber` and press Enter, JavaScript returns the value of the variable. In JavaScript, it's conventional to give variables names that start with a lowercase letter, and if they are more than one word, to capitalize the first letter of subsequent words. This is called *lower camelcase*, because the capitalized letters look like a camel's humps... or something.

Sometimes you'll see a variable initially set without the `var` keyword, like this:

``` prettyprint

  myNumber = 45;
```

This works... most of the time, but it can cause really bad bugs down the road. Get in the habit of using the `var` keyword whenever you create a new variable, and you'll save yourself some massive headaches later.

You can change the value of a variable:

``` prettyprint

  var myNumber = 45;
  myNumber;
  myNumber = 50;
  myNumber;
```

You can do arithmetic with your variables:

``` prettyprint

  var favoriteNumber = 13;
  favoriteNumber * 4;
```

Does the variable change when you perform arithmetic on it?

``` prettyprint

  var favoriteNumber = 7;
  favoriteNumber + 1;
  favoriteNumber;
```

Nope. But what if we do:

``` prettyprint

  var favoriteNumber = 6;
  favoriteNumber = favoriteNumber + 1;
  favoriteNumber;
```

Here’s a shortcut: `favoriteNumber += 1`.

You can use more than one variable at a time, too:

``` prettyprint

  var num1 = 5;
  var num2 = 6;
  var num3 = num1 + num2;
  num3;
```

## Cheat sheet

Set a variable equal to a number:

``` prettyprint
var myNumber = 45;
```

Use lower camelcase for variable names.

Use a variable without modifying its value:

``` prettyprint
favoriteNumber * 4;
```

Use a variable and modify it:

``` prettyprint
favoriteNumber = favoriteNumber * 4;
```

Shortcut:

``` prettyprint
favoriteNumber *= 4;
```

Use multiple variables:

``` prettyprint
var myNumber = 45;
var otherNumber = 12;
myNumber + otherNumber;
```
