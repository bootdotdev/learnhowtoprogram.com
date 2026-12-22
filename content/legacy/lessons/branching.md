Now that we've learned the basics of how to manipulate web pages with jQuery, let's add some logic to our pages with branching. Here's an example:

drinks.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <link href="css/styles.css" rel="stylesheet" type="text/css">
    <script src="js/jquery-1.10.2.js"></script>
    <script src="js/scripts.js"></script>
    <title>Drinks</title>
  </head>
  <body>
    <div class="container">
      <div id="drinks">
        <h1>Drink menu</h1>

        <h2>Beer</h2>
        <ul>
          <li>The King of Beer</li>
          <li>The Queen of Beer</li>
          <li>Real cold beer</li>
        </ul>

        <h2>Wine</h2>
        <ul>
          <li>Red wine</li>
          <li>White wine</li>
          <li>Blue wine</li>
        </ul>
      </div>

      <div id="under-21">
        <h1>Sorry, we can't serve you.</h1>

        <p>It's illegal in the US. Try Mexico or Europe.</p>
      </div>
    </div>
  </body>
</html>
```

styles.css

``` prettyprint
#drinks, #under-21 {
  display: none;
}
```

scripts.js

``` prettyprint
$(document).ready(function() {
  var age = parseInt(prompt("How old are you?"));

  if (age >= 21) {
    $('#drinks').show();
  } else {
    $('#under-21').show();
  }
});
```

Since `prompt()` returns a string, we have to change it into a number using the `parseInt()` function. (The *Int* bit is short for *integer*, which means it's a whole number. If we wanted to convert something into a number with a decimal, we'd use `parseFloat` - *floating point* numbers are numbers with decimals.)

The new part of the JavaScript is called an `if...else` statement, or a **branch**. If the condition in the parentheses is true, then the first statement is run. If not, the statement following the `else` keyword is run.

The curly braces after the `if` statement don't end with a semicolon. This is because an `if` statement isn't a statement itself; rather, it's a collection of statements. Or something like that. Just know that it's a rule: no semicolons after the curly braces for `if` statements.

Also, once again, note the indentation: everything that inside the `if` and `else` gets indented in two spaces.

You can even make the logic a little more complex:

scripts.js

``` prettyprint
$(document).ready(function() {
  var age = parseInt(prompt("How old are you?"));

  if (age > 21) {
    $('#drinks').show();
  } else if (age === 21) {
    alert("Now don't go crazy!");
    $('#drinks').show();
  } else {
    $('#under-21').show();
  }
});
```

Notice the triple equals operator. When we're asking whether something is equal, we use `===` (3 equal signs). When we're setting a variable equal to something, we use `=`. Mixing these up is one of the easiest syntax errors to make.

JavaScript also has an operator with 2 equal signs, but it is almost never used, and you should generally avoid it. It does things like return `true` for `"2" == 2`, but many of its rules are confusing, inconsistent, and hard to remember.

When JavaScript tries to figure out if the condition is true, it's looking for a boolean. Remember booleans - `true` and `false`? They were returned from the `confirm()` function. Check out what's going on here in the JavaScript console:

``` prettyprint

  var age = 22;
  age > 21;
```

We're getting a boolean, just like with `confirm()`. We could write the JavaScript for our drinks page like this:

scripts.js

``` prettyprint
$(document).ready(function() {
  var over21 = confirm("Are you over 21? Click OK for yes or Cancel for no.");

  if (over21) {
    $('#drinks').show();
  } else {
    $('#under-21').show();
  }
});
```

In other words, when I earlier said "If the condition in the parentheses is true, then the first statement is run," it's more precise to say "If the condition in the parentheses *evaluates to `true`*, then the first statement is run." (Note: this isn't 100% correct, as we'll see in the next lesson, but don't worry about that for now.)

## Cheat sheet

One branch:

``` prettyprint
if (age > 21) {
  $('#drinks').show();
}
```

Two branches:

``` prettyprint
if (age > 21) {
  $('#drinks').show();
} else {
  $('#under-21').show();
}
```

Three branches:

``` prettyprint
if (age > 21) {
  $('#drinks').show();
} else if (age === 21) {
  $('#drinks').show();
} else {
  $('#under-21').show();
}
```

Branching can use a variable whose value is a boolean:

``` prettyprint
var over21 = true;
if (over21) {
  $('#drinks').show();
}
```

Comparison operators: `===`, `>`, `<`, `>=`, `<=`.

Comparison operators return booleans:

``` prettyprint
3 > 2;
// returns true
```

`=` sets a variable; `===` compares two things. Don't use `==`.
