There's so much you know how to do now! You can work with several classes of objects, call methods on them, loop, branch, and even create global and instance methods of your own. We're finally ready for the real heart of programming: creating our own classes.

Let's create a Rectangle class:

``` prettyprint

  class Rectangle
  end
```

With just these two lines of code, you can now call `Rectangle.new` and get a rectangle. Amazing!

The `new` method belongs to the `BasicObject` class. Remember when we were looking at superclasses and ancestors, we saw that every class by default inherits from `Object`, which itself inherits from `BasicObject`. You can see this for `Rectangle` by typing `Rectangle.ancestors`. So every class automatically has a `new` class method.

A rectangle isn't much good without a length and a width, though. Let's fix that.

``` prettyprint

  class Rectangle
    def initialize(length, width)
    end
  end
```

Now, we can get a 3x5 rectangle by calling `Rectangle.new(3, 5)`.

When you call `new`, it then calls the `initialize` instance method on the instance of the class that was just created. `BasicObject` has an `initialize` method, so if you don't define your own `initialize` method, the one from `BasicObject` gets called. Here, we've overridden that `initialize` method with one of our own, which takes two arguments.

You'd never call the `initialize` method directly.

Create a `Square` class.

Create a `Triangle` class with an `initialize` method that takes an array of three numbers as an argument.
