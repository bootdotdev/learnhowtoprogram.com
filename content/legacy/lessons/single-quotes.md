Strings also work with single quotes:

``` prettyprint

  'I am a string, too.'
```

Now, try these:

``` prettyprint

  'I am a "double quote" in a single quote string.'
  "I am a 'single quote' in a double quote string."
```

Try this:

``` prettyprint

  'This won't work.'
```

Notice how your prompt has now switched from `>` to `'>`? You're in an unclosed string, like I warned you about in the first lesson on strings. Type `'` and hit enter. Now you'll get an error and return back to your normal prompt.

Figure out how to deal with this:

``` prettyprint

  "This "won't" work, either."
```

You can't use string interpolation in single quotes.

``` prettyprint

  string_interpolation = "a string to be interpolated"
  'In single quotes, you cannot use #{string_interpolation}.'
```

- [Previous lesson](/lessons/string-interpolation-and-comments)
- [Next lesson](/lessons/changing-strings)

- [Table of contents](/chapters)
- [Section contents](/sections)

- Sign up
- Sign in
