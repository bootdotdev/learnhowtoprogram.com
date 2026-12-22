## Title case

Make a web page where a user can input a name and it converts it to title case (the first letter of each word capitalized). There are a lot of rules to title casing - think about words like *the* and *and*.

Remember to start off simple. I like to pick the simplest possible behavior and write a spec for it, make it pass, and then pick the next simplest behavior. Here, I might start with a one-word title, and then return it back with the first letter capitalized. Next, I might write a spec for a one-word title that's all lower-case, and return back in title case. And so on.

Here's a way to think about your specs. When you get to the `it()` function, you should be answering the question "What does this code do?" The behavior for your first spec might read something like, `it("capitalizes the first letter of a word")`. Here's the first spec written out for you:

``` prettyprint
describe("titleCase", function() {
  it("capitalizes the first letter of a word", function() {
    titleCase("cat").should.equal("Cat");
  });
});
```

By the time you finish, make sure your code can handle inputs in all lowercase, all uppercase, a mix of different cases, one word, multiple words, and anything else you can think of.

### Comparing arrays

At some point today, you might run into the need to compare two arrays in a test. Here's a trivial example:

``` prettyprint
it('is the same array', function() {
  [1, 2, 3].should.equal([1, 2, 3]);
});
```

This test will fail! Here's why. In JavaScript, primitives are the same: for example, "abc" is the same as any other "abc". But arrays are different - no two arrays are the same, even if they have the same elements inside. So, we need to tell JavaScript not to compare the two arrays themselves, but rather to look through them and see if all of the elements inside are the same. In our testing, we do it with the `eql()` method:

``` prettyprint
it('is the same array', function() {
  [1, 2, 3].should.eql([1, 2, 3]);
});
```

## Anagram

Write a web page where a user can input a single word, and a list of other words that may be anagrams. After submitting the form, the user should be told which of the list of words were anagrams.

The `.sort()` method on arrays may come in handy.

If you finish this, modify your function to handle partial matches - in other words, *hat* should match *path*.
