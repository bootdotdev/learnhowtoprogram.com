## Convert legacy data

Often, you'll have to work with inputs to your programs that aren't in a nice, easy-to-use format. A common pattern is to transform that data into a more usable form.

Write a method that takes data formatted as a hash whose values are arrays, and transform it into a hash where each element in the arrays has its value as the key of the array to which it originally belonged

Don't try to make sense of that previous sentence. Instead, look at this example of Scrabble letter scores. Here's the original data:

``` prettyprint
{ 1  => ["A", "E", "I", "O", "U", "L", "N", "R", "S", "T"],
  2  => ["D", "G"],
  3  => ["B", "C", "M", "P"],
  4  => ["F", "H", "V", "W", "Y"],
  5  => ["K"],
  8  => ["J", "X"],
  10 => ["Q", "Z"]
}
```

And here's the transformed data:

``` prettyprint
{ "A" => 1, "B" => 3,  "C" => 3, "D" => 2, "E" => 1,
  "F" => 4, "G" => 2,  "H" => 4, "I" => 1, "J" => 8,
  "K" => 5, "L" => 1,  "M" => 3, "N" => 1, "O" => 1,
  "P" => 3, "Q" => 10, "R" => 1, "S" => 1, "T" => 1,
  "U" => 1, "V" => 4,  "W" => 4, "X" => 8, "Y" => 4,
  "Z" => 10
}
```

Need I remind you to use BDD as you go?

## Clock angle

*Time* for something a little more complicated. Let's write a method that tells us, given a certain time, the distance between the minute and hour hands on an analog clock. For example, 12 o'clock would return 0º and 6 o'clock would return 180º. Always return the smaller distance and be as precise as possible.

## Prime sifting

Given a number, write a method that returns all of the prime numbers less than that number.

This is a tricky problem, and I want you to use the Sieve of Eratosthenes to solve it. Here's how the Sieve of Eratosthenes works to find a number up to a given `number`:

- Create a list of numbers from 2 through n: 2, 3, 4, ..., `number`. In Ruby, you can run `(1..5)` to create a **range** of numbers 1 through 5, and then convert it into an array by running `(1..5).to_a`.
- Initially, let `prime` equal 2, the first prime number.
- Starting from `prime`, remove all multiple of `prime` from the list.
- Increment `prime` by 1.
- When you reach `number`, all the remaining numbers in the list are primes.

Now, implement this in Ruby, using BDD to guide you.

## nth prime

Let's go in the other direction now. Write a method that takes a number as an argument, and returns the `n`th prime of that number.

If you don't understand what `n`th prime means, here's an example. Here are the first eight prime numbers: 2, 3, 5, 7, 11, 13, 17, 19. 19 is the 8th prime. 17 is the 7th prime. Your program should find the `n`th prime, where `n` is any number given to it.
