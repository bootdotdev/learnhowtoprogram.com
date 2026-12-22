**Goal for the day:** Practice looping in your JavaScript applications. Follow good BDD practice - red, green, REFACTOR.

## Count Up By

Create a program that takes two numbers - one to count to and what multiple to use to get there.

Here is some sample input and output:  
  
Count to: 30  
Count by: 5  
Output: 5,10, 15, 20, 25, 30  

Count to: 50  
Count by: 7  
Output: 7,14, 21, 28, 35, 42, 49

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

------------------------------------------------------------------------

------------------------------------------------------------------------

## Word order

Let's create a website that lets users input a block of text and returns a list of all the unique words and how many times they appeared. Order the list by the number of appearances - greatest to least.

For example, if the user inputs "hello world world", the page should show:

- world 2
- hello 1

For words that appear the same amount of times, order by which word appeared first.

*Hint (and sneak peek at next week): Try creating and playing with an object hash and its contents in the Javascript console:*

``` prettyprint
> words = {programming: 2, fun: 5};
Object {programming: 2, fun: 5}
> Object.keys(words);
["programming", "fun"]
>words.programming
2
>words.fun
5
>words.nothing
undefined
words.fun>words.programming
true
```

## Bases

#### Binary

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

#### Trinary

You get where I'm going, right?

#### Hexadecimal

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

If you get this far, write a method that takes two arguments: the number to be evaluated and the base you would like it to be evaluated in. Make sure to use BDD as you go.
