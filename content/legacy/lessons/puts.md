Let's loop through some countries and say what their capitals are:

``` prettyprint

  countries_with_capitals = [['Bangladesh', 'Dhaka'], ['Belize', 'Belmopan'], ['Bulgaria', 'Sofia']]
  countries_with_capitals.each do |country_with_capital|
    "The capital of #{country_with_capital[0]} is #{country_with_capital[1]}."
  end

 => [["Bangladesh", "Dhaka"], ["Belize", "Belmopan"], ["Bulgaria", "Sofia"]]
```

Um, that was useless. We didn't get anything back except for the original array. What happened?

Let's take another look at our code for summing an array of numbers:

``` prettyprint

  sum = 0
  summands = [1,2,3,4,5]
  summands.each do |summand|
    sum += summand
  end
  sum
```

What did the `each` method actually return? Looks like in both cases it returned the original array. So how do we print what's inside the array?

I'm glad you asked. Let's learn about the `puts` method:

``` prettyprint

  countries_with_capitals = [['Bangladesh', 'Dhaka'], ['Belize', 'Belmopan'], ['Bulgaria', 'Sofia']]
  countries_with_capitals.each do |country_with_capital|
    puts "The capital of #{country_with_capital[0]} is #{country_with_capital[1]}."
  end
```

The original array is still returned, but `puts` prints each line to the screen, followed by a line break. If you're wondering what exactly `puts` is, it's a global method. Add parentheses to the arguments (e.g. `puts('hi')`) and you'll see it looks more like one that way.

Play around with `puts`. What happens if you pass in a number or an array as an argument?

Loop through an array of your family members and tell them you love them.

- [Previous lesson](/lessons/the-each-method)
- [Next lesson](/lessons/map-and-refactoring)

- [Table of contents](/chapters)
- [Section contents](/sections)

- Sign up
- Sign in
