Let's create a rectangle again:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end
end
my_rectangle = Rectangle.new(4,5)
```

What if we created this rectangle but then later needed to find out its length? Let's create a `length` method to do that:

``` prettyprint
class Rectangle
  def length
    @length
  end
end
```

If we call `my_rectangle.length`, we will be given the rectangle's length.

Now, you create a `width` method.

For your `Square` and `Triangle` classes, make the lengths of the sides readable.
