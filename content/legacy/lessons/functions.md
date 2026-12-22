So far, none of the JavaScript we've learned has let us do anything with a web page. Let's try something a little more interesting:

``` prettyprint

  alert("Hello world!");
```

Wow! When you press enter, the page pops open a dialog box that says "Hello world!". Exciting stuff!

`alert()` is a **function**. A function is something that performs an action. Just like a method, a function can take an argument. The `alert()` function pops up a dialog box with the string that you pass in as an argument.

Here's another JavaScript function:

``` prettyprint

  prompt("What is the air-speed velocity of an unladen swallow?"); // I'm going to type "African or European?"

"African or European?"
```

In JavaScript, everything after the `//` is a **comment**, and is ignored. Comments are a convenient way to leave notes in your code for yourself or other programmers.

This dialog box lets you type in a response, and then that response is returned from the function. One cool thing we can do here is a set a variable equal to the response, like this:

``` prettyprint

  var favoriteColor = prompt("What is your favorite color?"); // I'm going to type "green"
  favoriteColor;

"green"
```

Just like we could chain methods to each other, we can also chain methods to a function:

``` prettyprint

  prompt("Type something in lowercase:").toUpperCase(); // I'm going to type "lowercase"

"LOWERCASE"
```

Try the `confirm()` function yourself, now.

You should have seen that `confirm()` returns one of two values: `true` or `false`. Notice that there are no quotes around these values. `true` and `false` aren't strings - they're called **booleans**. They simply represent being true or false.

And on that note, you might have noticed that `alert()` returned `undefined`, also without quotes. `undefined` simply represents that nothing has been returned from the function, or that a variable hasn't been assigned a value.

Having now used numbers, strings, booleans, and `undefined`, you've come across four of the five basic JavaScript data types, or **primitives**. The last one is `null`, which represents nothingness. Don't worry about `null` for now - we'll learn more about it down the road.

## Cheat sheet

A function is something that performs an action.

A boolean is `true` or `false`.

- `alert()` opens a dialog box and returns `undefined`.
- `confirm()` opens a dialog box and returns a boolean.
- `prompt()` opens a dialog box and returns a string.

The five JavaScript primitives are numbers, strings, booleans, `undefined`, and `null`.

Everything after `//` is a comment and ignored by JavaScript.
