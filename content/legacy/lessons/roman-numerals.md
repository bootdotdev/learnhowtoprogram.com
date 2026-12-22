## Roman numerals

Roman numerals are based on seven symbols:

``` prettyprint
Symbol  Value
I       1
V       5
X       10
L       50
C       100
D       500
M       1,000
```

The most basic rule is that you add the value of all the symbols: so II is 2, LXVI is 66, etc.

The exception is that you can't have more than three of the same character is a row: instead, you switch to subtraction. So instead of writing IIII for 4, you write IV (for 5 minus 1); and instead of writing LXXXX for 90, you write XC.

You also have to separate ones, tens, hundreds, and thousands. In other words, 99 is XCIX, not IC.

You can't count higher than 3,999 in Roman numerals.

Write a method to convert numbers into roman numerals. Let BDD be your guiding light.

## Reverse Roman numerals

If you finish early, write another method that converts Roman numerals back into regular numbers.

## Make a gem

Finally, [make a gem](http://guides.rubygems.org/make-your-own-gem/) out of your code, so that other people can easily convert decimals to and from Roman numerals.

## Luck check

In some countries of former Soviet Union there was a belief about lucky tickets. A transport ticket of any sort was believed to be lucky if the sum of the digits on the left half of its number was equal to the sum of digits on the right half. Here are some examples:

``` prettyprint
003111    # 3 = 1 + 1 + 1
813372    # 8 + 1 + 3 = 3 + 7 + 2
17935     # 1 + 7 = 3 + 5
56328116
```

After using these tickets, people would often collect them or even eat them.

Your task is to write a `luck_check` method that takes a string containing a number as an argument. It should returns `true` if the argument is a lucky ticket number, or `false` for all other numbers or invalid numbers.
