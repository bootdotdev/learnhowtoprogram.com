Check this out:

``` prettyprint

  result = 4.52.round
  result.even?
```

Wouldn't it be nice if there were a way to eliminate the extra step of creating the `result` variable? Well:

``` prettyprint

  4.52.round.even?
```

This is called chaining methods. You can chain together as many methods as you'd like, and they'll be evaluated from left to right.

Chain a few methods together yourself. Just as a reminder, here are some methods you know: `+` `-` `*` `/` `even?` `odd?` `abs` `round` `floor` `ceil` `equal?` `between?` `to_f` `to_i`.
