We've done a lot with numbers, but there's more to this world than just math. Let's look at words.

``` prettyprint

  "Hello world!"
```

The stuff inside the quotes is called a **string**. Strings can include letters, punctuation, and even numbers. These are all strings:

``` prettyprint

  "5674"
  "!?&"
  "I am 25 years old! (At least I was when I wrote that ;)"
```

Type a greeting to your best friend.

What happens if we don't surround our string with quotes?

``` prettyprint

  hello
```

This doesn't work because Ruby thinks we're telling it something about a variable or a method instead of the string "hello".

We can set variables equal to strings:

``` prettyprint

  my_string = "Strings can contain characters like @, $, and %."
  my_string
```

Set a variable equal to a string.

Make sure you're clear on the difference between `"5"` and `5`.

If IRB stops running your code, and you notice your prompt has changed to look like `">`, you have opened a string that you didn't close. Type `"` to close the string and press enter; you'll probably get an error, and then IRB will start behaving as you expect again.

- [Previous lesson](/lessons/ruby-documentation)
- [Next lesson](/lessons/string-methods)

- [Table of contents](/chapters)
- [Section contents](/sections)

- Sign up
- Sign in
