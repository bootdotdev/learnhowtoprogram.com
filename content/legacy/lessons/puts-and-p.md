We're going to learn about a more powerful alternative to `puts`. First, create a `Square` class like this:

``` prettyprint
class Square
  def initialize(length)
    @length = length
  end
end
```

Run `puts Square.new(5)`. An ugly representation of the `Square` object is printed to the screen, and `nil` is returned. Not very helpful.

Now try `p Square.new(5)`. `p` is similar to `puts` in that it prints to the screen. `p`, however, calls `.inspect` on the object, which returns the same ugly representation, but also includes the instance variables and their values. `p` also returns the object instead of returning `nil`. That's a bit nicer.

Let's do one more thing before moving on. Both `puts` and `p` work by calling `to_s` on the object; `to_s` returns that ugly series of letters and numbers if it is not overwritten by another definition. So, let's overwrite it:

``` prettyprint
class Square
  def initialize(length)
    @length = length
  end

  def to_s
    "A square with sides of length #{@length}."
  end
end
```

Try `puts` and `p` now. Nifty, huh?
