I want to take a small break from these exercises to teach you about recursion. Recursion is when a method calls itself. A classic example is computing factorials, which we can do very elegantly using recursion. The logic goes like this:

- If the number is 0, return 1.
- Otherwise:
  - take the number;
  - multiply it by the factorial of itself minus 1.

Here's my code for a recursive factorial function:

``` prettyprint
function factorial(number) {
  if (number === 0) {
    return 1;
  } else {
    return number * factorial(number - 1);
  }
}
```

Isn't this elegant?
