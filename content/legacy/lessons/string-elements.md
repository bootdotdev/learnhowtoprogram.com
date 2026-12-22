Here's how to get elements from a string:

``` prettyprint

  my_string = "symphony"
  my_string[4]
```

This will return the fourth character in the string.

In computer programming, we count starting with zero. So the zeroth element of my_string is `"s"`, and the fourth element is `"h"`.

If you want to get multiple elements from a string:

``` prettyprint

  my_string[2..5]
```

This says to return the second through fifth elements.

What happens if you use negative numbers? Try it!

You can also use this syntax:

``` prettyprint

  my_string[4,5]
```

This would start at the fourth element (remember, we start with the zeroth element) and return the next five characters.

What exactly are these square brackets doing, anyways? Well, remember how operators turned out to be syntactic sugar for methods? Try this, and you'll see something similar with the square brackets:

``` prettyprint

  my_string[2,4]
  my_string.[](2,4)
```

These two commands are equivalent; the first is syntactic sugar for the second.
