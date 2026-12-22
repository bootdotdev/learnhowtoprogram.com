Here's where we're at with our `Rectangle` class:

``` prettyprint
class Rectangle
  def initialize(length, width)
  end
end
```

Now let's open up `Rectangle` and create a method to give us the perimeter of a rectangle (do this in a text editor now that it's getting a bit more complicated):

``` prettyprint
class Rectangle
  def initialize(length, width)
  end

  def perimeter
    2 * (width + length)
  end
end
```

Uh oh. If we try to run `Rectangle.new(5,3).perimeter`, we get an error something like `` NameError: undefined local variable or method `width' for #<Rectangle:0x007fe08227caa8> ``.

Variables like `length` and `width` in our `initialize` method are called **local variables**. Local variables only last until the method in which they were defined finishes running, and are only available within that method. Since they were defined as arguments in `initialize`, they aren't available in `perimeter`.

There's another kind of variable called an **instance variable**. It looks like this:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end

  def perimeter
    2 * (@width + @length)
  end
end
```

Instance variables start with `@` and last as long as the object does (remember, an object is an **instance** of a class, hence the name **instance variable**). They are available to any method called on the object. Instance variables are usually used when there is some property of an object that should be available to all the object's methods.

Now that we are using instance variables, we can run `Rectangle.new(5,3).perimeter` successfully.

``` prettyprint
my_rectangle = Rectangle.new(3, 5)
puts my_rectangle.perimeter
```

Now, you create a perimeter method for the `Square` class you worked on before. Do it for `Triangle`, too.
