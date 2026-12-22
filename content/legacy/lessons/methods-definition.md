Now that you've got the basics of numbers down, let's learn how to manipulate them a bit.

First, let's find the absolute value (the distance from zero, regardless of whether it's positive or negative) of a couple numbers:

``` prettyprint

  -5.abs
  4.abs
```

You can think of `abs` as a message that you send to a number, and the result that Ruby gives you as a response to that message.

Here's a little terminology. When we say `-5.abs`, `abs` is a **method**, `8.6` is an **object**, and we can say "Call the `abs` method on the object `8.6`." or just "Call `floor` on `8.6`."

Now try the `floor` method:

``` prettyprint

  8.6.floor
  -7.3.floor
```

Now try these methods: `ceil`, `even?`, `odd?`. Try them on floats and integers. Some of these won't work all the time. Figure out when and why.

Try the `to_i` method on a float, and the `to_f` method on an integer.

Don't worry about memorizing these. You’ll gain familiarity with them as you go. It’s far better to understand what’s going on than to memorize a list without building an intuition.
