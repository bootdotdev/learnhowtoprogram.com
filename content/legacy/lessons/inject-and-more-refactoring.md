Let's do another refactor and learn about another **iterator**, as methods like `each` and `map` that run a loop over a collection are called.

Here's how we calculated a sum before:

``` prettyprint

  sum = 0
  summands = [1,2,3,4,5]
  summands.each do |summand|
    sum += summand
  end
  sum
```

First, let's re-write this as a method that takes an array as an argument:

``` prettyprint

  def sum(summands)
    total = 0
    summands.each do |summand|
      total += summand
    end
    total
  end
```

Next, let's use the curly braces syntax:

``` prettyprint

  def sum(summands)
    total = 0
    summands.each {|summand| total += summand}
    total
  end
```

Now, let's use the `inject` iterator:

``` prettyprint

  def sum(summands)
    summands.inject(0) {|total, summand| total += summand}
  end
```

`inject` is a bit tricky to understand at first, but it's great for situations like this where you need a variable that's modified with each iteration through the loop. Let's take the example of calling `sum([2,4,6])` and see how it works. Note that the block takes two arguments, which I have named `total` and `summand`.

1.  `summands` is set equal to `[2,4,6]`.
2.  `inject` is called on `summands`.
3.  `total` is set to the argument to `inject`: `0`.
4.  `summand` is set equal to the zeroth element in `summands`: `2`.
5.  `summand` is added to `total`: `0 + 2 = 2`.
6.  `inject` moves to the next iteration through the loop. The new value of `total` (`2`) is "injected" into this next iteration, and `summand` is set to the next element of the array (`4`).
7.  Steps 5 and 6 are repeated for each element in the array.
8.  The final value of `total` is returned: `12`.

Just like `summand`, `total` is just a variable name, which you can change to whatever you like depending on the circumstance.

If you don't pass an argument to `inject`, the first argument to the block is set equal to the zeroth element of the array. So we can write:

``` prettyprint

  summands.inject {|total, summand| total += summand}
```

Play around with `inject`. Use it to multiply several numbers together.
