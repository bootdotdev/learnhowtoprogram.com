Try this:

``` prettyprint

  'First string ' + 'Second string'
```

And this:

``` prettyprint

  'First string ' << 'Second string'
```

`<<` is called a **shovel**.

In most cases, string interpolation is your best choice - it's very clear what's going on, and it's faster in terms of system performance.

Add and shovel some strings together yourself.

Also, try multiplying a string by a number.

``` prettyprint

  'a' * 100
```

You might use this when you need to create a string of a certain length, such as for testing. You also might use something like `'*' * 100` to create a line of stars in your output.
