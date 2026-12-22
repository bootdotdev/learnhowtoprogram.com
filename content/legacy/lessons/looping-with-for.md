`forEach()` is a nice, easy-to-read, easy-to-understand method, but it's actually a pretty new addition to JavaScript. Here's how loops traditionally have looked:

``` prettyprint
for (var index = 1; index <= 3; index += 1) {
  alert(index);
}
```

Here's how the `for` loop works:

1.  The `for` statement takes three parameters: initialization, condition, and final expression.
2.  The initialization parameter lets you initialize a variable. In this case, we've initialized a variable called `index` that starts at 1.
3.  The condition parameter tells the `for` loop when to stop running. In this case, we've said to stop looping when `index` reaches 3.
4.  The final expression parameter says to add 1 to the `index` parameter after each time through the loop.
5.  On each loop through the array, we simply pop up an alert with the number of the pass we're on.

Here's an example we saw in the last lesson re-written with a `for` loop:

``` prettyprint
var languages = ['HTML', 'CSS', 'Javascript'];
for (var index = 0; index < languages.length; index += 1) {
  alert('I love ' + languages[index] + '!');
}
```

You might have noticed I snuck something new in here: `languages.length` isn't a method - it's missing the parentheses at the end. It's a property, which we'll learn more about later. Strings also have this property, e.g. `'foobar'.length`.

The `forEach()` method is much cleaner than the `for` loop, but sometimes you'll find yourself in a situation where you need to run a loop a certain number of times, rather than looping over an array.

## Cheat sheet

Example `for` loop:

``` prettyprint
for (var index = 1; index <= 3; index += 1) {
  alert(index);
}
```

Example of using a `for` loop with an array:

``` prettyprint
var languages = ['HTML', 'CSS', 'Javascript'];
for (var index = 0; index < languages.length; index += 1) {
  alert('I love ' + languages[index] + '!');
}
```
