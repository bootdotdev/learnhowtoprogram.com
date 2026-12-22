One way to think about an object is that it has **state** and **behavior**: state, meaning that there is certain data that an object has about itself, and behavior, meaning that you can call certain methods on an object. For example, `5.8` contains data telling you that this object represents the number 5.8; and `5.8` accepts method calls like `round` and `abs`.

In this mindset, you can think of a class as a blueprint for an object, defining what its state and behavior can be.

If you've ever tried to do something like this:

``` prettyprint

  5.even?
  "hummingbird".even?
```

Now you can understand what this error means: `NoMethodError: undefined method even?' for "hummingbird":String`. We can't call `even?` on "hummingbird", because there is no `even?` method in the String class.

Same with:

``` prettyprint

  "i am a string".reverse
  782349.reverse
```

However, sometimes a method with the same name is defined in multiple classes:

``` prettyprint

  "i am a string".length
  ["i", "am", "an", "array"].length
```

Or, a method may be in a module that is included in multiple classes, such as the `Enumerable` methods.

You can see which methods an object has with the `methods` method:

``` prettyprint

  3.methods
```

Here's a trick to take out the methods that all objects have: `3.methods - Object.new.methods`.
