Now, we're at the point where we can take a step back and understand more of the big picture.

So far, we've seen a few types of objects: integers, floats, strings, arrays, and hashes. Each of these types we call a **class**.

Any particular object we say is an **instance** of some class.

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

Even more meta:

``` prettyprint

  Class.class
```
