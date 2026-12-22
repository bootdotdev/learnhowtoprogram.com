## Calculator in words

Write a method that takes math questions in English and solves them. For example, `calculate('What is 5 plus 3?')` should return `8`.

Start simple, and work your way to more complex, implementing these behaviors:

1.  Addition, e.g. "What is 5 plus 3?".
2.  Other arithmetic operators (subtraction, multiplication, and division). For division, don't forget about floats and integers!
3.  Powers, e.g. "What is 4 to the 3rd power?"
4.  Multiple operations, e.g. "What is 4 plus 6 divided by 2?"
5.  Multiple questions, e.g. "What is 2 plus 3? What is 7 divided by 4?"

Finally, refactor your code to use regular expressions. [Rubular](http://rubular.com/) is a great site to experiment with regular expressions in Ruby.

## Binary

Write a method to convert numbers from binary to decimal. The input should be a string, and the output an integer.

Decimal is the normal system we use for counting. We start at 0, increment until we reach 9, and then reset back to 0 and add another number to the left.

In binary, we also start at zero, but we only increment until we reach 1. Then we reset back to zero and add another number to the left.

Here are some example of numbers in decimal and binary:

``` prettyprint
Decimal  Binary
  0        0
  1        1
  2       10
  3       11
  4      100
...      ...
```

## Trinary

You get where I'm going, right?

## Hexadecimal

Here's what happens after 9:

``` prettyprint
Decimal  Hexadecimal
...      ...
 9        9
10        a
11        b
12        c
13        d
14        e
15        f
16       10
17       11
...     ...
```
