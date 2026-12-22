Now you know about numbers, strings, and arrays, and you've learned how to loop. Let's add some logic to our code.

Open IRB and try this:

``` prettyprint

  age = 21
  if age < 21
    "Sorry, you can't buy alcohol."
  else
    "What would you like to drink?"
  end
```

That's branching. Here's a more intricate version:

``` prettyprint

  age = 21
  if age < 21
    "Sorry, you can't buy alcohol."
  elsif age == 21
    "Can I see your ID?"
  else
    "What would you like to drink?"
  end
```

When we're asking whether something is equal, we use `==`. When we're setting a variable equal to something, we use `=`. Mixing these up is one of the easiest syntax errors to make.

Write some branches using these comparison operators: `>=`, `<=`, `!=`.

In addition to the keywords `if`, `else`, and `elsif`, there's one more comparison keyword: `unless`. Try it out for yourself.

Side note: Remember how arithmetic operators (like `+` and `-`) were actually syntactic sugar for methods of the same name? I wonder if the comparison operators (like `==`, `<`, and `>`) are also syntactic sugar for similarly-named methods...
