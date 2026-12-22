Until now, we've always dealt with one piece of information at a time: one number, one string, one element on a page. But often, we need to group things together. For example, what if we wanted to have a list of the months of the year? We'd use an **array**, which is just a list of things grouped together. An array looks like this:

``` prettyprint

  var months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "november", "december"];
```

Here are some more arrays for you to try in the JavaScript console:

``` prettyprint

  [2, 5, 7, 3423, 85, 65]
  ["e", "p", "i", "c", "o", "d", "u", "s"]
  ["word", 45, "blah", 123]
```

You can put variables and expressions in your arrays, or even other arrays:

``` prettyprint

  var variable = "i'm a variable";
  [variable, "i'm not a variable"]
  [62, 62 / 2]
  ["string", 123, ["another string", 456], 321, "yet another string"]
```

Just like numbers and strings, arrays have methods. Here are a couple for you to start with:

``` prettyprint

  ["apple", "orange", "kiwi"].pop();

"kiwi"

  [1, 2, 3].reverse();

[3, 2, 1]
```

You can also add elements to an array, or combine two arrays:

``` prettyprint

  var greetings = [];
  greetings.push('hi');
  greetings.push('hello');
  greetings.concat(['hola', 'buenos dias']);
```

Note that `concat()` doesn't actually change the original array, but rather returns a new array that combines the two.

If you want to access an element from an array, the syntax is a bit different from anything we've seen before:

``` prettyprint

  var letters = ['e', 'p', 'i', 'c', 'o', 'd', 'u', 's'];
  letters[0]
  letters[4]
```

Just like with strings, we count array elements starting with zero. So the zeroth element of the array is `'e'`, and the fourth element is `'o'`.

## Cheat sheet

Arrays can have just about anything as elements:

``` prettyprint
["string", 123, true, ["another string", 456], 321, 52 / 3]
```

Common array methods:

- `pop()`: remove the last element
- `push()`: add an element to the end
- `concat()`: combine with another array
- `reverse()`

Access elements using square brackets:

``` prettyprint
var letters = ['a', 'b', 'c'];
letters[0] // returns 'a'
```

Start counting elements at 0.
