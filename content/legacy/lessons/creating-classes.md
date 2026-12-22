I didn't emphasize instance variable scope enough in the video. I've added a couple extra paragraphs about it to the end of the lesson; if you're watching the video, I'd suggest reading those paragraphs as well.

Let's create a Rectangle class:

``` prettyprint
class Rectangle
  def initialize(length, width)
    puts "I am a #{length} by #{width} rectangle."
  end
end
```

In JavaScript, we'd often create an `initialize()` method that would do whatever we need to set up an object. But there was nothing magic about `initialize()`, and we could have called it whatever we wanted. In Ruby, the `initialize` method is automatically run whenever an instance of a class is created. So here, we've said that `initialize` should accept an argument for the length and the width, and then `puts` a bit about itself to the screen. Let's try it:

``` prettyprint
r = Rectangle.new(5, 3)
```

Now, we normally don't `puts` things out from our objects - this is just to show you that `initialize` is run automatically, and receives the arguments we pass into `Rectangle.new`.

Let's do something useful with our rectangle, and figure out if it's a square:

``` prettyprint
class Rectangle
  def initialize(length, width)
    puts "I am a #{length} by #{width} rectangle."
  end

  def square?
    length == width
  end
end

r = Rectangle.new(5, 3)
r.square?
```

But when we run this code, we get an error: `` undefined local variable or method `length' ``. Like in JavaScript, in Ruby, variables are scoped to the method in which they are defined, and are cleared from memory as soon as the method finishes running. Since `length` and `width` are defined in `initialize`, `square?` can't see them.

But so far, we've only worked with **local variables**. Ruby has another type of variable: an **instance variable**. Here it is:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end

  def square?
    @length == @width
  end
end

r = Rectangle.new(5, 3)
puts r.square?
```

The `@` in front of `@length` and `@width` make them instance variables. Instance variables are usually used when there is some property of an object that should be available to all the object's methods. They are a bit analogous to properties in JavaScript, except that where JavaScript properties are accessible by calling the property on the object, Ruby instance variables are still scoped within the object that contains them. If we want to expose them to other objects, we have to do so explicitly through a method. For example:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end

  def length
    @length
  end
end
```

To reiterate Instance variables are available to any method called on the object - that's why in our `Rectangle` class, the same `@length` instance variable can be used in the `initialize`, `length`, and `square?` methods. But they are not available outside of the object, so if I tried to run:

``` prettyprint
r = Rectangle.new(5, 3)
@length
```

`@length` would be `nil`.

## Cheat sheet

Ruby runs the `initialize` method automatically after you create an instance of a class.

``` prettyprint
class Foo
  def initialize
    # anything in here gets run automatically
  end
end
```

Instead of properties, Ruby objects use instance variables. Instance variables start with an `@`. Often, they're set in `initialize`:

``` prettyprint
class Rectangle
  def initialize(length, width)
    @length = length
    @width = width
  end

  def square?
    @length == @width
  end
end
```

Instance variables are available to any method called on the object, but are not visible to methods defined outside of the class.

As a reminder, local variables (the other variables) are only available in the method where they are defined.
