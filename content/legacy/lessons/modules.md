Try this:

``` prettyprint

  Array.ancestors
  Array.superclass
  Array.superclass.superclass
  Array.superclass.superclass.superclass
```

`ancestors` says that the `Array` inheritance chain includes `Enumerable` and `Kernel`, but when we reach the end of the inheritance chain at `BasicObject`, we haven't seen either of those classes. What's going on?

`Enumerable` and `Kernel` actually aren't classes; they're **modules**. Modules are bundles of methods and constants that can be added to multiple classes. The `Kernel` module is included in the `Object` class, and since every other class inherits from `Object`, every class gets the `Kernel` functionality. Check out the Ruby documentation for `Kernel`; you'll see that you've been using many `Kernel` methods without realizing it.

To understand `Enumerable`, take a look at `Hash.ancestors`. Hey, it's there, too! Enumerable is a module that can be included in any class that contains collections of things. Many of the array methods we learned will also work on hashes, because the methods are actually part of the `Enumerable` module. Take a look at the Ruby documentation for `Enumerable`.
