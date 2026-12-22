We've done a lot with numbers, but there's more to this world than just math (thank goodness). Let's look at words.

``` prettyprint

  "Hello world!";
```

The stuff inside the quotes is called a **string**. Strings can include letters, punctuation, and even numbers. These are all strings:

``` prettyprint

  "5674";
  "!?&";
  "Strings are crazy! ;)";
```

What happens if we don't surround our string with quotes?

``` prettyprint

  hello;
```

This doesn't work because JavaScript doesn't know what *hello* means when it's not a string. It looks to see if it's a variable or something similar, and then doesn't find it defined anywhere.

We can set variables equal to strings:

``` prettyprint

  var myString = "Strings can contain characters like @, $, and %.";
  myString
```

You can call methods on strings, just like you can with numbers:

``` prettyprint

  "supercalifragilisticexpialidocious".toUpperCase();
```

Or even call the method on a variable assigned to a string:

``` prettyprint

  var word = "foo";
  word.concat("bar");
```

Methods can be **chained** like this:

``` prettyprint

  "foo".concat("bar").toUpperCase();
```

The `concat()` method (which *concatenates*, or combines, two strings) returns a string, which then has `toUpperCase()` called on it. Then, `toUpperCase()` returns the final result.

By the way, here's a nice shortcut for the `concat()` method:

``` prettyprint

  "I love" + " " + "Epicodus";
```

Back to arguments. String methods can take numbers as arguments, too:

``` prettyprint

  "caterpillar".charAt(5);
```

Did you notice something funny about this example? What's the fifth character of the word "caterpillar"? Well, with the way we normally count, "c" is the first letter, and "r" is the fifth. But JavaScript says that the character at the 5th position is "p". That's because computers start counting at zero. So "c" is the zeroth letter, and "r" is the sixth.

If you want to put a quote inside a string, you have two options. Here's the first:

``` prettyprint

  "Quoth the raven, \"Nevermore.\"";
```

The `\\` is called an **escape**. It tells JavaScript the the `"` that comes right after it is not the end of the string, but just a character inside the string.

You can also use single quotes:

``` prettyprint

  '"Programming is fun!", she exclaimed.';
```

JavaScript generally doesn't care if you use single or double quotes to indicate a string. If you have a lot of double quotes within the string, using single quotes to indicate the string saves you from having to escape all of the double quotes inside.

I could describe many more of the methods available to strings, but I'm instead going to refer you the Mozilla Developer Network. The MDN is one of the best sources of documentation on JavaScript, and you should start to get familiar with it. Take a look at their [documentation of string methods](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype#Methods).

By the way, MDN is awesome, but you should be wary of other resources you find online. There is a *lot* of bad information out there, especially on JavaScript, so you should always look to MDN first.

[Stack Overflow](http://stackoverflow.com/) is another good resource; it's a site for asking and answering questions about programming. You do need to be careful about what you find there, as there is plenty of bad information, but it's a great resource. Just make sure you search to see if somebody has already answered your question before posting. And give back by answering questions for other people!

Finally, if you're stuck on something, chances are, somebody has gotten stuck on it, too - try a search engine. To make sure you get up-to-date results, may find it helpful to limit your results to the past year (in Google, click *Search tools* in the bar above your search results, and then change *All time* to *Past year*).

## Cheat sheet

``` prettyprint
"Strings can contain letters, numbers like 1, 14.5, and 5784329, and characters like @, $, and %."
```

You can call methods on strings, or variables assigned to strings:

``` prettyprint
"supercalifragilisticexpialidocious".toUpperCase();
var word = "foo";
word.concat("bar");
```

Methods can be chained (for strings, numbers, or anything else):

``` prettyprint
"foo".concat("bar").toUpperCase();
```

A few useful string methods:

- `charAt();`
- `toUpperCase();`
- `toLowerCase();`
- `concat();`

Combine strings with `+` instead of `concat()`:

``` prettyprint
"I love" + " " + "Epicodus";
```

Include quotes in strings by either escaping them with `\\`, or by using single quotes outside:

``` prettyprint
"Quoth the raven, \"Nevermore.\"";
'"Programming is fun!", she exclaimed.';
```

For reference, use Mozilla's [documentation of string methods](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype#Methods).

Ask and answer questions on [Stack Overflow](http://stackoverflow.com/).

Search for other people who had your same problem. Limit results to the past year: in Google, click *Search tools* in the bar above your search results, and then change *All time* to *Past year*.
