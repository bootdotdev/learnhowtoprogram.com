Does it strike you as a bit tedious that we have to create special methods to read and write our instance variables? Wouldn't it be nice if there were just one short piece of code you could use to make your instance variables readable, writable, or both?

Let's start with readable:

``` prettyprint
class Rectangle
  attr_reader :length

  def initialize(length, width)
    @length = length
    @width = width
  end
end
```

That funny `:length` thing is called a **symbol**. Symbols are very lightweight objects that are used to pass around data. Here, the `attr_reader` method uses the symbol to know which attribute to make readable.

Now try creating a rectangle and using the `length` method to read the length. Nifty, huh?

If you guessed that there's an `attr_writer` method, you guessed correctly:

``` prettyprint
class Rectangle
  attr_reader :length
  attr_writer :length

  def initialize(length, width)
    @length = length
    @width = width
  end
end
```

Create a rectangle and change the length. Still works!

And now, to bring it all together:

``` prettyprint
class Rectangle
  attr_accessor :length

  def initialize(length, width)
    @length = length
    @width = width
  end
end
```

Now, try `attr_accessor` for `width`.

For your `Square` and `Triangle` classes, make the lengths of the sides accessible.

`attr_reader` is sometimes called a **getter**, or a **reader**; `attr_writer` a **setter**, or **writer**; and `attr_accessor` an **accessor**.
