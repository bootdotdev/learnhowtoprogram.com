Now that you've got a handle on the basics of Ruby and RSpec syntax, let's learn about object-oriented design in Ruby.

Objects in Ruby are totally different from objects in JavaScript. Forget everything you know for the moment ;)

In Ruby, everything is an object. Strings are objects. Integers are objects. Arrays are objects. Hashes are objects. `nil` is an object. `true` and `false` are objects. Etc.

Any particular object we say is an **instance** of some \*\*class\*\*.

If you ever want to know what class an object is, here's how (save integers for a few minutes):

``` prettyprint

  1.23.class
  "hello".class
  [1,2,3,2,1].class
  (1..5).class
  {"key" => "value"}.class
  nil.class
```

Classes start with an uppercase letter. If a class name has multiple words (like `NilClass`), Rubyists conventionally capitalize the first letter of each word. Fun fact: this is called *upper camel case*, I suppose because the capital letters look a bit like humps on a camel. Again, I didn't make this up. Don't blame me.

Want to get meta?

``` prettyprint

  Float.class
  String.class
  Array.class
  Range.class
  Hash.class
```

Crazy - even classes are objects. They're objects of the `Class` class.

Even more meta:

``` prettyprint

  Class.class
```

To find out what methods an object has, you can run the `methods` method on it:

``` prettyprint

  "".methods
  1.methods
  [].methods
```

You've probably gotten an error like this before:

``` prettyprint

  true.upcase

NoMethodError: undefined method `upcase' for true:TrueClass
```

This error is saying that there is no method called `upcase` for objects in the `TrueClass` class.

Okay, let's contrast Ruby with JavaScript for a moment.

In JavaScript, objects are bundles of properties and their values. Some properties are methods that do some kind of work. JavaScript also has five primitive data types. Primitives also have methods and properties.

In Ruby, everything is an object. Each object has a class that tells you what type of object it is. That class contains methods that do some kind of work. There are no primitives - the Ruby equivalent of the JavaScript primitives are just objects themselves.

Now, let's go about seeing how to create a new object. Here are a couple examples:

``` prettyprint

  String.new
  Array.new
  Hash.new
```

Each of these creates a new instance of that class. Almost all classes have a `new` method that creates a new instance.

Again, let's compare to JavaScript. In JavaScript, we create a new object by running `Object.create()` and passing in another object to use as a prototype. In Ruby, we create a new object by calling the `new` method on its class.

Now, let's learn how to create a class of our own:

``` prettyprint
class Foo
  def say_hi
    puts 'hi'
  end
end

f = Foo.new
puts f.say_hi
```

If you're having trouble wrapping your head around this, here's what the equivalent code might look like in JavaScript:

``` prettyprint
Foo = {
  sayHi: function() {
    alert('hi')
  }
};

f = Object.create(Foo);
f.sayHi();
```

Let's contrast JavaScript and Ruby here. With JavaScript, we create an object that we use as a prototype to create another object. A method on that object is a property whose value is a function. In Ruby, we create a class that we call `new` on to create an object. A method is defined in the class, which we then can call on an instance of the class.

One of the cool things about classes is that you can open them up and add more methods. Let's open up one of Ruby's core classes and add a method of our own.

All numbers belong to the class `Numeric`. Remember how we made a global method for `add`? Let's write a similar instance method now.

``` prettyprint
class Integer
  def add(num)
    self + num
  end
end
puts 5.add(3)
```

`self` refers to the object the method was called on. It's analogous to JavaScript's `this`.

## Cheat sheet

Everything in Ruby is an object.

Every object is an instance of a class.

To find out the instance of a class, run `.class` on it; e.g., `{}.class`.

To find out what methods an object has, run `.methods` on it; e.g., `{}.methods`.

To create an instance of a class, run `.new` on the class; e.g., `Hash.new`.

Create a class like this:

``` prettyprint
class Foo
  def say_hi
    puts 'hi'
  end
end
```

Add a method to an existing class like this:

``` prettyprint
class Integer
  def add(num)
    self + num
  end
end
```
