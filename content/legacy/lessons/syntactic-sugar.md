Try this:

``` prettyprint

  5.+(2)
```

Hey, isn't that the same as:

``` prettyprint

  5 + 2
```

Turns out `5 + 2` is just a shortcut for `5.+(2)`. If you want to get fancy, you can say "The `+` operator is *syntactic sugar* for the `+` method." Syntactic sugar refers to programming syntax that makes code easier to read and work with.

Rubyists would never use the syntax `5.+(2)` because it's harder to read, but it's good for you to understand what's really going on.

Now, try these methods: `-`, `*`, `/`.

Get fancy and try these methods: `**`, `%`, `modulo`.

You should also note that Ruby's syntactic sugar is doing some fancy business here. Check out the difference between `5 + 3 * 4` and `5.+(3).*(4)`. The arithmetic operators aren't just wrapping the methods - they're taking order of operations into account, too. When you chain the methods, they're simply evaluated from left to right.
