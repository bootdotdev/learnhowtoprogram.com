Let's open up IRB and run some Ruby.

``` prettyprint

  1 + 2

 => 3 
```

Pretty similar to Javascript, huh?

Now let's try these:

``` prettyprint

  4 - 3
  5 * 6
  7 + 8 * 9
  (7 + 8) * 9
  9 % 2
  2 ** 3
```

Nothing much new here, except there's a power operator at the end.

If you have a really big number, instead of using commas, you can use underscores:

``` prettyprint

  4_346_678_467
```

Here's where Ruby gets different from JavaScript:

``` prettyprint

  6 / 2
  7 / 2
  7.0 / 2.0
```

If you put a decimal in your numbers, you’ll get a decimal back. If you don’t put a decimal, it will round down.

Numbers without decimals are called **integers**; numbers with decimals are called **floats**. JavaScript just had one type of number; Ruby has two. You have to be careful to keep the two straight.

Just like in JavaScript, you can assign numbers to a variable. But unlike JavaScript, you don't need to use the `var` keyword, and you don't need to end statements with semicolons. Yay!

``` prettyprint

  my_number = 45
  my_number
```

Also, in Ruby, it's conventional to use underscores to separate words in variable names, rather than capital letters.

Just like in JavaScript, you can change the value of a variable:

``` prettyprint

  my_number = 45
  my_number
  my_number = 50
  my_number
```

And you can do arithmetic with your variables:

``` prettyprint

  favorite_number = 13
  favorite_number * 4
```

Does the variable change when you perform arithmetic on it?

``` prettyprint

  favorite_number = 7
  favorite_number + 1
  favorite_number
```

Nope. Just like Javascript. Just as a reminder, Ruby works the same way if we do want to overwrite a variable with a new value:

``` prettyprint

  favorite_number = 6
  favorite_number = favorite_number + 1
  favorite_number
```

And it lets you use the same shortcut as JS: `favorite_number += 1`.

Integers and floats in Ruby also have methods, and Ruby provides a lot more methods than JavaScript does. Here are some examples.

First, let's find the absolute value (the distance from zero, regardless of whether it's positive or negative) of a couple numbers:

``` prettyprint

  -5.abs
  4.abs
```

Now try the `floor` method:

``` prettyprint

  8.6.floor
  -7.3.floor
```

In Ruby, if a method doesn't take an argument, you don't need to include the `()` at the end.

If you'd like, you can try these methods: `ceil`, `even?`, `odd?`. Note that `even?` and `odd?` won't work on floats. Also, note that they return booleans, which act very similarly as in JavaScript. In Ruby, methods that end with a `?` usually return a boolean. We call this a **convention**: there's no rule that a method ending with `?` must act this way, but that's how Rubyists tend to name things.

If a method does take arguments, it look very similar in Ruby as in Javascript:

``` prettyprint

  5.eql?(8 - 3)
  5.between?(1, 4)
```

You can also chain methods in Ruby:

``` prettyprint

  4.52.round.even?
```

I've shown you a handful of methods for numbers, but there are many, many more! One of the best places to find new methods and learn more about existing ones is the [Ruby documentation](http://www.ruby-doc.org/). It will probably look mostly like gibberish right now, but check out the documentation for a couple methods you know, like [`even?`](http://www.ruby-doc.org/core-2.1.1/Integer.html#method-i-even-3F) and [`round`](http://www.ruby-doc.org/core-2.1.1/Float.html#method-i-round). Then browse the pages for [integers](http://www.ruby-doc.org/core-2.1.1/Integer.html) and [floats](http://www.ruby-doc.org/core-2.1.1/Float.html), and see if you can find some other methods you can understand and play around with. They may be helpful down the road.

Strings in Ruby work very similarly to strings in JavaScript. Here are some strings:

``` prettyprint

  "Hello world!"
  "5674"
  "!?&"
  "I am 25 years old! (At least I was when I wrote that ;)"
```

We can set variables equal to strings:

``` prettyprint

  my_string = "Strings can contain characters like @, $, and %."
  my_string
```

If IRB stops running your code, and you notice your prompt has changed to look like `">`, you have opened a string that you didn't close. Type `"` to close the string and press enter; you'll probably get an error, and then IRB will start behaving as you expect again.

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

None of these methods change the value of the original variable. Now, try adding a **!** (Rubysts call an exclamation point a **bang**) on the end (e.g., `upcase!`). In Ruby, a method ending with `!` conventionally does something potentially dangerous, such as changing the variable on which it is called.

``` prettyprint

  my_word = "kitten"
  my_word.upcase
  my_word
  my_word.upcase!
  my_word
```

You should check out the [Ruby documentation for strings](http://ruby-doc.org/core-2.1.1/String.html). You might just read down the list of methods on the left side for any that seem like they might be easy to understand.

Like JavaScript, Ruby lets you combine strings with the `+` operator:

``` prettyprint

  age = "five"
  "I am " + age + " years old."
```

Ruby doesn't have the same type coercion that JavaScript does, so you can't do this for example:

``` prettyprint

  age = 5
  "I am " + age + " years old."
```

Instead, you need to call the `to_s` method to turn the number into a string:

``` prettyprint

  age = 5
  "I am " + age.to_s + " years old."
```

You can put variables in your strings:

``` prettyprint

  age = 5
  "I am #{age} years old."
```

Get it? Anything in the `#{ }` bit gets evaluated by Ruby and then put into the string. This is called **string interpolation**.

You can run any Ruby expressions in the string interpolation:

``` prettyprint

  age = 25
  from_now = 8
  "In #{from_now} years, I will be #{age + from_now} years old."
```

When the `#` is within a string, it signals string interpolation. However, if it's not within a string, it signals a **comment**, and anything after it on that line is ignored.

``` prettyprint

  "do something" # here's a comment
  # here's another comment
  "do something else"
```

Just like with JavaScript, you can use single or double quotes for strings. However, you can't use string interpolation in single quotes.

``` prettyprint

  string_interpolation = "a string to be interpolated"
  'In single quotes, you cannot use #{string_interpolation}.'
```

Like in JavaScript, you can access elements from a string with square brackets:

``` prettyprint

  my_string = "symphony"
  my_string[4]
```

Indexes still start at 0.

If you want to get multiple elements from a string:

``` prettyprint

  my_string[2..5]
```

This says to return the second through fifth elements.

What happens if you use negative numbers? Try it!

You can also use this syntax:

``` prettyprint

  my_string[4,5]
```

This would start at the fourth element and return the next five characters.

Ruby also has arrays, much like JavaScript:

``` prettyprint

  months = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "november", "december"]
  [2, 5, 7, 3423, 85, 65]
  ["m", "i", "c", "h", "a", "e", "l"]
  ["word", 45, "blah", 123]
```

You can get an element from an array with the square brackets notation:

``` prettyprint

  my_array = ["peanut", "almond", "walnut", "cashew"]
  my_array[2]
```

If you try to access an array element that doesn't exist, you get `nil`:

``` prettyprint

  my_array = ["peanut", "almond", "walnut", "cashew"]
  my_array[9]
```

`nil` is similar to JavaScript's `undefined`.

By now, you should be able to figure out how to call a method on an array. Here are some methods to play around with: `sort`, `length`, `reverse`, `first`, `last`, `pop`, and `push`.

Check out the [Ruby documentation for arrays](http://www.ruby-doc.org/core-2.1.1/Array.html).

You can also use the shovel `<<` operator to add elements to an array:

``` prettyprint

  my_array = []
  my_array << "hello world"
  my_array
```

A particularly useful method for manipulating text and arrays is `split`:

``` prettyprint

  "I am a programmer".split
```

By default, `split` uses a space as the **delimiter**. But you can pass any delimiter as an argument:

``` prettyprint

  "I,am,a,programmer".split(",")
```

Now try this:

``` prettyprint

  ["Please", "join", "me", "back."].join(" ")
```

In JavaScript, we used objects to represent key-value pairs, and to embody logic in our programs through creating methods on the objects. This is where Ruby and JavaScript depart greatly. Ruby has a key-value pair called a **hash**, but it's not used to embody logic the way JavaScript objects are. You can't write a method on a Ruby hash. Here's an example of a hash:

``` prettyprint

  phones = {"Elizabeth" => 4155551212, "Robert" => 6505551212, "Christopher" => 5105551212}
  phones["Elizabeth"]
```

The `=>` is called a **hash rocket**; the key is on its left, and the value is on the right.

You can update values in an existing hash like this:

``` prettyprint

  phones["Elizabeth"] = 3105551212
  phones
```

You can't use the dot notation like in JavaScript.

Here are some exercises for you to get familiar with Ruby:

- divide two that don't go into each other evenly, making sure to return a number with a decimal
- set a variable equal to an integer
- set a variable equal to a float
- call a method on an integer
- call a method on a float
- create a string
- set a variable equal to a string
- call a method on a variable equal to a string
- combine two strings together using the `+` operator
- interpolate a variable into a string
- access the characters in a string using the square brackets notation
- create an array with several strings and numbers inside
- create an array with several other arrays inside
- add an element to an array, using both `push` and the `<<` operator
- split a string into an array, and join it back
- create a hash that contains a dictionary with several words and their definitions

Go through each of these until you feel comfortable with them. Then, take a long walk or make yourself a nice meal, and do it again ;)

## Cheat sheet

Arithmetic with Ruby:

- `4 - 3`
- `5 * 6`
- `7 + 8`
- `(7 + 8) * 9`
- `9 % 2`
- `2 ** 3`

No semicolons in Ruby :)

Division is different with integers and floats:

- `7 / 2` returns 3
- `7.0 / 2` returns 3.5

Use underscores in variable names. Variables don't need to be declared with `var`. You can leave off the `()` if a method doesn't have arguments:

- `my_name = 'michael'`
- `my_name.upcase`
- `5.between?(1, 4)`
- `4.52.round.even?`

Methods that end with `?` usually return a boolean, and methods that end with `!` do something potentially dangerous, like change the thing they were called on.

A couple ways to insert data into strings:

- `"I am " + age.to_s + " years old."`
- `"I am #{age} years old."` (*string interpolation*)

String interpolation doesn't work in single quotes.

Access string and array elements with square brackets:

- `"kitten"[2]`
- `"kitten"[2..5]`
- `['a', 'b', 'c'][0]`

Hashes store key-value pairs:

- `phones = {"Elizabeth" => 4155551212, "Robert" => 6505551212, "Christopher" => 5105551212}`
- `phones["Elizabeth"] = 3105551212`

`nil` is nothingness in Ruby - kind of like `undefined` in JavaScript.

Use the [Ruby documentation](http://ruby-doc.org/core-2.1.1/#class-index) to look up the huge library of methods Ruby includes.
