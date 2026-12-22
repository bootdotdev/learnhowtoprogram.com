Try this:

``` prettyprint

  if 5 > 3
    "it was true"
  else
    "it was false"
  end
```

Not too surprising. But what about:

``` prettyprint

  loves_cake = "i love cake"
  if loves_cake
    "it was truth-y"
  else
    "it was false-y"
  end
```

Whoa. How does Ruby know that I love cake?

First, let's take a step back. When we say if `if 5 > 3`..., here's what's actually happening. First, Ruby runs `5 > 3`, which returns `true`. Then, the if statement looks at the result, and only runs the block of code if `true` is returned.

But there are times when we want to control the flow of a program based on something that isn't a boolean. A very common example is to do one thing if an object is `nil`, and another thing if it's anything else. In Ruby, `nil` is "false-y": it's not actually `false`, but when it's evaluated where a Boolean is expected, it's considered the same as `false`. Everything else in Ruby is "truth-y": numbers, strings, arrays, you name it.

Play around with this a bit. Is a variable equal to `0` truth-y or false-y? (Well, I just told you, but prove it to yourself.)
