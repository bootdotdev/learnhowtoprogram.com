Now that you've got the basics of arrays under your belt, let's turn to a more advanced concept: **looping**.

We've written a program to add two numbers, but what if we wanted to add an arbitrary amount of numbers? We'd use the `each` method:

``` prettyprint
total = 0
summands = [1,2,3,4,5]
summands.each do |summand|
  total += summand
end
total
```

This is a little complicated, so let's step through it:

1.  Create a variable called `total` with the value `0`.
2.  Create an array of numbers called `summands`.
3.  Call the `each` method on `summands`.
4.  Take the first element in `summands` and assign it to a variable called `summand`.
5.  Add the current `summand` to `total`.
6.  Repeat 4 and 5 for the other elements in `summands`.

The code between `do` and `end` is called a **block**. A block is a lot like a method without a name; the variable in between the `|`s is like an argument to the method.

It's conventional that an array name is plural, and that the argument to the block have a singular name (e.g., `summands` for the array and `summand` for the argument to the block). But for all Ruby cares, the array could be called `summands` and the argument to the block could be called `sofa`.

Your turn. Write a loop to multiply an arbitrary amount of numbers. This should look very similar to the code to sum numbers.
