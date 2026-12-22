Branching in Ruby is similar to JavaScript. Here's an example:

``` prettyprint

  age = 21
  if age < 21
    "Sorry, you can't buy alcohol."
  else
    "What would you like to drink?"
  end
```

No parentheses or curly braces, but otherwise pretty similar. Also, you can hit *enter* in IRB (or repl.it) and it won't complain if you're in the middle of a statement - it will just wait until it gets to the `end` keyword before evaluating it.

Here's a more intricate branch:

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

Ruby uses `elsif` instead of `else if`. Also, Ruby doesn't have a `===` operator, just a `==` - unlike Javascript's `==` operator, Ruby's is safe to use.

In addition to the keywords `if`, `else`, and `elsif`, there's one more comparison keyword: `unless`.

Ruby also has the logic operators:

``` prettyprint

  if looks == 'handsome' && intelligence == 'smart'
    "Sure, I'd love to have dinner with you."
  elsif looks == 'handsome'
    "I'm sorry, I'm actually busy that night. But maybe some other time."
  else
    "Um, I gotta go."
  end
```

`&&` means **and**; `||` means **or**; and `!` means **not**, just like JavaScript.

In Ruby, everything is truthy except for `false` and `nil`.

Looping in Ruby is similar to JavaScript, but looks pretty different. Here's some code to add the numbers 1 through 5:

``` prettyprint

  total = 0
  summands = [1,2,3,4,5]
  summands.each do |summand|
    total += summand
  end
  total
```

`each` is similar to JavaScript's `forEach()`, but where in JavaScript we'd pass an a callback, here we pass a **block**. A block is a lot like an anonymous function; the variable in between the `|`s is like the function parameter.

An alternate way to write a block, if it's just on one line, is like this:

``` prettyprint
summands.each { |summand| total += summand }
```

Let's loop through some countries and say what their capitals are:

``` prettyprint

  countries_with_capitals = {'Bangladesh' => 'Dhaka', 'Belize' => 'Belmopan', 'Bulgaria' => 'Sofia'}
  countries_with_capitals.each do |country, capital|
    "The capital of #{country} is #{capital}."
  end

 => {'Bangladesh' => 'Dhaka', 'Belize' => 'Belmopan', 'Bulgaria' => 'Sofia'}
```

Um, that was useless. Like in JavaScript, where the `forEach()` method returns `undefined` regardless of what happens in the callback, `each` in Ruby just returns the array on which it was called.

In JavaScript we might use the `alert()` function to pop up the names of countries, but in Ruby, there's no web browser for displaying popups. Instead, we use the `puts` method to put a string on the screen:

``` prettyprint

  countries_with_capitals = {'Bangladesh' => 'Dhaka', 'Belize' => 'Belmopan', 'Bulgaria' => 'Sofia'}
  countries_with_capitals.each do |country, capital|
    puts("The capital of #{country} is #{capital}.")
  end
```

When you loop across a hash with `each`, you need to have two parameters to the block (in this case, `country` and `capital`).

This brings up an interesting point. In JavaScript, we call a function that is called on an object a method. In Ruby, there are no functions - everything is a method, even if it seems like it isn't being called on anything, like in this case of `puts`. We'll learn more about this later. (Get ready to have your mind blown!)

Anyways, you can use `puts` to display almost anything on the screen. What happens if you pass in a number or an array as an argument?

As we've gotten beyond one-line Ruby statements, it's a bit inconvenient to use IRB. Fortunately, Sublime makes it really easy to run Ruby code. Just type Ruby into a text file and press *Cmd + B*. There are two catches - the files has to be saved before this will work, and the only thing that will be displayed at the bottom of the screen is what is `puts`ed out.

Here are some exercises to get you familiar with branching and looping in Ruby:

- write a simple if/else statement
- write a simple unless/else statement
- use elsif
- use the `&&` and `||` operators
- run a loop that `puts`es some things out to the screen
- run a loop on an array of strings, and add each element to a new array with all of the strings in uppercase

## Cheat sheet

Branching:

``` prettyprint
if looks == 'handsome' && intelligence == 'smart'
  "Sure, I'd love to have dinner with you."
elsif looks == 'handsome'
  "I'm sorry, I'm actually busy that night. But maybe some other time."
else
  "Um, I gotta go."
end
```

`&&` means *and*. `||` means *or*, just like JavaScript, and `!` means *not*.

In Ruby, everything is truthy except for false and nil.

Looping:

``` prettyprint
total = 0
summands = [1,2,3,4,5]
summands.each do |summand|
  total += summand
end
total
```

A block is a lot like an anonymous function; the variable in between the `|`s is like the function parameter.

One-line block notation:

``` prettyprint
summands.each { |summand| total += summand }
```
