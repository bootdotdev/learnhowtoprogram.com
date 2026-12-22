Try:

``` prettyprint

  5.class
  53478290674382906753829067528923506.class
```

Did I lie about these being integers? From the [Ruby Documentation](http://www.ruby-doc.org/core-1.9.3/Fixnum.html): "A Fixnum holds Integer values that can be represented in a native machine word (minus 1 bit). If any operation on a Fixnum exceeds this range, the value is automatically converted to a Bignum". In other words, small integers are Fixnums, big integers are Bignums.

Plus, check it out:

``` prettyprint

  1.class.superclass
```

The Fixnum and Bignum classes inherit from the Integer class.

You can create a new type of class that inherits all of the properties of another class like this:

``` prettyprint

  class AwesomeArray < Array
    # Awesome stuff goes here
  end
```

Any methods in Array are now available in our AwesomeArray class. This is called **inheritance**.

You can see which class any class inherits directly from using the `superclass` method:

``` prettyprint

  AwesomeArray.superclass
```

When you create a new class, by default it inherits from Object. Object inherits from BasicObject.

You can see all of the classes any class inherits from using the `ancestors` method:

``` prettyprint

  AwesomeArray.ancestors
```

Check out `ancestors` for arrays, hashes, and ranges. Then check it out for fixnums, bignums, and floats. Shoot, check it out for all the classes you know about!
