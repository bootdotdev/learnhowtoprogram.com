Now that we know about classes, we can write more interesting methods. So far, we've only created global methods, but almost all of the methods we've seen provided by Ruby have been called on an objects (except `puts` and `rand`). These methods are called **instance methods** because they're called on an instance of a class.

You should have already done this, but as a reminder:

``` prettyprint

  Float.superclass
  Integer.superclass
```

All numbers belong to the class `Numeric`.

Remember how we made a global method for `add`? Let's write a similar instance method now.

``` prettyprint

  class Numeric
    def add(num)
      self + num
    end
  end
  5.add(3)
```

`self` refers to the object the method was called on.

Write your own instance methods in `Numeric` for `subtract`, `multiply`, and `divide`.

- [Previous lesson](/lessons/state-and-behavior)
- [Next lesson](/lessons/recursion)

- [Section contents](/sections)
- Table of contents

- Sign up
- Sign in
