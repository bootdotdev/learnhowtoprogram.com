We can read values from our Rectangle, but what if we want to change the length?

``` prettyprint
class Rectangle
  def length=(new_length)
    @length = new_length
  end
end
```

Now we can call `my_rectangle.length=(7)` to change the length of the rectangle.

You can also use the syntactic sugar `my_rectangle.length = 7` to make it almost look like you're changing the variable directly, rather than calling a method with an argument. This is the conventional syntax in Ruby.

Here's my entire Rectangle class now:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end

  def length
    @length
  end

  def length=(new_length)
    @length = new_length
  end
end
```

Now, you make the width writable.

For your `Square` and `Triangle` classes, make the lengths of the sides writable.
