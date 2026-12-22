You know how to output information, but how about getting input from a user? Try this in IRB:

      gets

    Type something here and press enter.

`gets` captures whatever the user types. You can set it equal to a variable for later use:

      user_input = gets

    Type something here and press enter.

      user_input

It's annoying, though, that `gets` captures when you press Enter as a newline. The `chomp` method can deal with that for us:

``` prettyprint

  "Can you remove this newline, please?\n".chomp
```

Use `gets.chomp` to capture user input without a newline.
