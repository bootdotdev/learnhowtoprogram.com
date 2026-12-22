You can put variables in your strings:

``` prettyprint

  age = 25
  "I am #{age} years old."
```

Get it? Anything in the `#{ }` bit gets evaluated by Ruby and then put into the string. This is called **string interpolation**.

Even cooler:

``` prettyprint

  age = 25
  from_now = 8
  "In #{from_now} years, I will be #{age + from_now} years old."
```

Use string interpolation to tell how old you will be in various years. Write how old you were several years ago.

When the `#` is within a string, it signals string interpolation. However, if it's not within a string, it signals a **comment**, and anything after it on that line is ignored.

``` prettyprint

  "do something" # here's a comment
  # here's another comment
  "do something else"
```
