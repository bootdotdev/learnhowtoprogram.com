Take another look at this:

``` prettyprint

  5.class
  Fixnum.class
```

When we typed `Fixnum.class`, we called a method on a class. Doesn't that strike you as a bit odd? Aren't we supposed to call methods on objects?

It turns out that classes are objects, too. Try:

``` prettyprint

  5.methods
  Fixnum.methods
```

Here's some terminology: `5` is an **instance** of the `Fixnum` class. Similarly, `"blah"` is an instance of the `String` class.

A method that's called on a class is called a **class method**. A method that's called on an instance of a class is called an **instance method**.

A really common class method is `new`. Try it on a few classes.

Now we know three kinds of methods: **instance methods**, which act on an instance of a class; **class methods**, which act on a class; and **global methods**, which don't seem to act on much of anything. (Technically, global methods are instance methods of `Object`.)

In Ruby, almost everything is an object. It's a kind of funny concept, but you'll get the hang of it over time.
