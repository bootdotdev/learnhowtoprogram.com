Let's learn about inheritance. Try these:

``` prettyprint
> 5.class
> 53478290674382906753829067528923506.class
```

In Ruby, small integers are Fixnums, big integers are Bignums. But here's the interesting thing:

``` prettyprint
> Fixnum.superclass
> Bignum.superclass
```

The Fixnum and Bignum classes inherit from the `Integer` class. If you look at the Ruby documentation for [Fixnum](http://www.ruby-doc.org/core-2.0/Fixnum.html) and [Bignum](http://www.ruby-doc.org/core-2.0/Bignum.html), you can see that there are some methods in Bignum that aren't in Fixnum. But they both inherit from `Integer`, and so all of the methods in `integer` are available to `Fixnum` and `Bignum`.

Let's create a class of our own that inherits all of the properties of another class:

``` prettyprint
> class AwesomeArray < Array
>   # Awesome stuff eventually goes here
> end
```

Any methods in `Array` are now available in our `AwesomeArray` class. For example, we can say:

``` prettyprint
> class AwesomeArray < Array
> end
> aa = AwesomeArray.new
> aa.push('hi')
```

When you create a new class, by default it inherits from Object. Object inherits from BasicObject.

You can see all of the classes any class inherits from using the `ancestors` method:

``` prettyprint
> AwesomeArray.ancestors
```

Try this:

``` prettyprint
> Array.ancestors
> Array.superclass
> Array.superclass.superclass
> Array.superclass.superclass.superclass
```

`ancestors` says that the `Array` inheritance chain includes `Enumerable` and `Kernel`, but when we reach the end of the inheritance chain at `BasicObject`, we haven't seen either of those classes. What's going on?

`Enumerable` and `Kernel` actually aren't classes; they're **modules**. Modules are bundles of methods and constants that can be added to multiple classes. The `Kernel` module is included in the `Object` class, and since every other class inherits from `Object`, every class gets the `Kernel` functionality. Check out the Ruby documentation for `Kernel`; you'll see that you've been using many `Kernel` methods without realizing it.

To understand `Enumerable`, take a look at `Hash.ancestors`. Hey, it's there, too! Enumerable is a module that can be included in any class that contains collections of things. Many of the array methods we learned will also work on hashes, because the methods are actually part of the `Enumerable` module. Take a look at the [Ruby documentation](http://ruby-doc.org/core-2.1.0/Enumerable.html) for `Enumerable`.

Here's a trick to take out the methods that all objects have: `3.methods - Object.new.methods`.

Now, I want to give you a preview of what's coming next. Do you see how you could use inheritance to DRY up your database interactions? Imagine you had a class like this:

``` prettyprint
class DatabaseBackedObject
  def initialize(hash_of_attributes)
    # set instance variables from hash_of_attributes
  end

  def save
    # do stuff to save the object to a table with its name
  end

  def self.all
    # do stuff to pull all records from the corresponding table
  end

  # etc
end
```

Every time you wanted to create a database-backed class, you could just inherit from this class:

``` prettyprint
class Task < DatabaseBackedObject
end
```

and it would have `#save`, `.all`, and every other common method we've been writing. Wouldn't that be nice?

## Cheat sheet

Find an object's class: `5.class`

When one class inherits from another, it has all of the methods available to it from the parent class.

Every class inherits from `Object`. `Object` inherits from `BasicObject`. `BasicObject` inherits from `nil`.

See the inheritance chain for a class: `Array.ancestors`

See the class directly above a class: `Array.superclass`

Make a class inherit from another class:

``` prettyprint
class AwesomeArray < Array
  # awesome stuff goes here
end
```

See the methods on an object: `3.methods`.

Remove methods all objects have: `3.methods - Object.new.methods`.

Modules are collections of methods and constants that can be included in any class.
