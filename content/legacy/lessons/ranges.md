Let's make an array of every number between 1 and 100: `[1,2,3,4,5,6,7,8,9,10,11,12,13]`. Okay, I'm bored already. There's got to be a better way to do this.

There is: it's called a **range**. A range acts very similarly to an array:

``` prettyprint

  (1..100).inject {|total, summand| total += summand}
```

There, we've added every number from 1 to 100.

Play around with ranges. Do they work for letters? Print out the ABCs, one on each line, using `puts`. What happens if you put a variable in a range? I bet that will be useful at some point. What happens if you use 3 dots instead of 2?
