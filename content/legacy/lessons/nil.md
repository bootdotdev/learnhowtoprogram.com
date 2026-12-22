Have you noticed `nil`? Here are a couple places it's popped up:

``` prettyprint

  puts 'hi'

hi
 => nil
```

Here's another:

``` prettyprint

  def some_method
    puts "I'm a method"
  end

 => nil
```

And maybe you saw it here:

``` prettyprint

  some_array = ['a', 'b', 'c']
  some_array[3]
```

`nil` is different from `0`, or an empty string `""`, or an empty array `[]`.

`nil` is Ruby's representation of nothingness. Very zen.
