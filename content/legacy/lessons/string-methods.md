You can call methods on strings, just like you can with numbers:

``` prettyprint

  "supercalifragilisticexpialidocious".length
```

Or even:

``` prettyprint

  long_word = "supercalifragilisticexpialidocious"
  long_word.length
```

Play around with these methods: `upcase`, `downcase`, `swapcase`, `capitalize`, `reverse`.

Do these methods change the value of the original variable?

Try adding a **!** (Rubysts call an exclamation point a **bang**) on the end (e.g., `upcase!`) and see what effect that has on this question.

In Ruby, a method ending with `!` usually replaces the variable on which it is called. We call this a **convention**: there's no rule that a method ending with `!` must act this way, but that's how Rubyists tend to name things.

``` prettyprint

  my_word = "kitten"
  my_word.upcase
  my_word
  my_word.upcase!
  my_word
```

Get a better idea of the difference between `5` and `"5"` by calling a string method on the integer, and an integer method on the string.

Check out the [Ruby documentation for strings](http://ruby-doc.org/core-1.9.3/String.html). You might just read down the list of methods on the left side for any that seem like they might be easy to understand.
