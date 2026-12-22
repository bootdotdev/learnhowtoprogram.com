Write a program with a `word_sort` method that takes an array of lowercase words as an input and returns them in alphabetical order. The `sort` method makes this pretty easy.

Unit test:

> `word_sort(['snake', 'cantaloupe', 'grandmother'])` should equal `['cantaloupe', 'grandmother', 'snake']`.

Here's a good habit to get into: whenever you open something that needs to be closed - such as a `def` or a `do`, close it before writing what comes inside. For example, I might start out by writing:

``` prettyprint
if power > 10

else

end
```

and then go back and fill it in:

``` prettyprint
if power > 10
  puts "That's a lot of power!"
else
  puts "You need more power."
end
```

This will help you avoid the common syntax error of forgetting to close something.

Half of the people reading this won't take my advice, thinking that they are smart enough to not need this silly trick that will slow them down by a few microseconds. To those people: I will laugh at your expense when you spend half an hour debugging your code, just to find that you didn't close something. You may [email me](http://www.cloudflare.com/email-protection#deb3b7bdb6bfbbb29eb2bbbfacb0b6b1a9aab1aeacb1b9acbfb3f0bdb1b3) when you make that mistake, and I will send you a video of me laughing. ;)
