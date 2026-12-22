## Scrabble score

Make a page that takes a word and returns the Scrabble score for it. Here are the values of letters in Scrabble:

``` prettyprint
A, E, I, O, U, L, N, R, S, T       1
D, G                               2
B, C, M, P                         3
F, H, V, W, Y                      4
K                                  5
J, X                               8
Q, Z                               10
```

### Objects

Objects are a bit like dictionaries - you provide a property with a name and a value, and you can retrieve the value using the name. Here's an example:

``` prettyprint
var dictionary = {"fish": "ocean animal"};
dictionary.fish
dictionary['fish'] // this is the alternate, less-used syntax for retrieving a value
dictionary.caterpillar = 'long tiny animal'; // this adds a new value to the object
dictionary.caterpillar
```

Refactor your Scrabble project to use objects.

## Numbers in words

Create a webpage that translates numbers in numeric form into written words. For example, it would translate 384 into "three hundred eighty four".

Object will be very useful for this problem. Note, though, that you can't use the dot notation when a property's name is a number. To use a number as a key, you need to use the less-used square bracket syntax for retrieving and setting values:

``` prettyprint
var numbers = {1: "one"};
numbers[1] // returns "one"
numbers[2] = "two";
```

Start small, and then get your code working for numbers up to 1 trillion.
