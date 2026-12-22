A **boolean** is something that represents either `true` or `false`.

We've seen booleans before but didn't acknowledge them:

``` prettyprint

  6.even?
  8.odd?
  4.between?(4,5)
```

In Ruby, a method ending with `?` conventionally returns a boolean.

You can actually refer directly to booleans by typing `true` or `false` in IRB. Try it.

If you write a method that returns a boolean, you should put a `?` at the end of your method name. For example:

``` prettyprint

  def can_vote?(age)
    if age >= 18
      true
    else
      false
    end
  end
```

Create some of your own methods that return booleans (perhaps `can_drink?`).

All of the comparison operators (and their corresponding methods) return booleans:

``` prettyprint

  3 < 5
```

This lets us shorten our `can_vote?` method:

``` prettyprint

  def can_vote?(age)
    age >= 18
  end
```

- [Previous lesson](/lessons/and)
- [Next lesson](/lessons/nil)

- [Table of contents](/chapters)
- [Section contents](/sections)

- Sign up
- Sign in
