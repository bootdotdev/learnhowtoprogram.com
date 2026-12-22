**Refactoring** is taking working code and improving its implementation, without changing its external interfaces. Improving readability, optimizing performance, and removing duplication are all examples of refactoring. Let's write some code, learn about some new syntax and a new method, and refactor the code using our new knowledge.

First, we'll write a method to double the value of every number in an array:

``` prettyprint
def double(original_numbers)
  doubled_numbers = []
  original_numbers.each do |original_number|
    doubled_numbers << original_number * 2
  end
  return doubled_numbers
end
```

First refactor: line 6.

``` prettyprint
def double(original_numbers)
  doubled_numbers = []
  original_numbers.each do |original_number|
    doubled_numbers << original_number * 2
  end
  doubled_numbers
end
```

The value of the last line a method evaluates is returned if `return` isn't explicitly called. Rubyists rarely use `return`, and instead rely on **implicit returns** in most cases. Going forward, we'll always use implicit returns unless we need to return from a method before the last line.

Second refactor: if the code between `do` and `end` is only one line, a block can be written like this:

``` prettyprint
def double(original_numbers)
  doubled_numbers = []
  original_numbers.each {|original_number| doubled_numbers << original_number * 2}
  doubled_numbers
end
```

Okay, that's looking simpler already!

It feels kind of annoying that we have to set up a variable `doubled_numbers` just to keep track of the doubled numbers. It would be nice if`each` could somehow return the new values we compute.

That's what `map` is for:

``` prettyprint
def double(original_numbers)
  original_numbers.map {|original_number| original_number * 2}
end
```

`original_numbers` isn't changed (there's no `!` on the end to indicate that it's a **destructive method**). Map just takes whatever is returned from the block on each iteration and puts it into an array that it returns.

Now that's a good-looking method!

Play around with `map` and the curly braces syntax for `each` and `map`. Use `map` to loop through an array of strings and return them in uppercase. Practice using implicit returns.
