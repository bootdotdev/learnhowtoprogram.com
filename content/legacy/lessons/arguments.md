Let's round a number to two decimal places:

``` prettyprint

  3.14159265.round(2)
```

The `(2)` is called an argument. The method `round` takes an argument that tells it how many places to round a float to.

Try rounding some other numbers to different decimal places.

Now, try this:

``` prettyprint

  5.between?(1,4)
```

Multiple arguments are separated with commas.

You can pass code in as an argument like this:

``` prettyprint

  3.equal?(7-4)
```

When it's clear what the argument is, you can actually leave the parentheses out. Try this:

``` prettyprint

  3.14159265.round 2
```

Play around with the `round`, `between?`, and `equal?` methods until you feel comfortable with arguments.
