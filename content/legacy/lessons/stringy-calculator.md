When you built your `divide` method, did you remember to convert you integers to floats? If you don't know what I'm talking about, trying running `divide(7,2)`. Do you get `3.5` or `3`? If you got `3`, go back and re-write your method using `to_f`.

To help us think through a method's design before we write it, we're going to start using **unit tests**. A unit test looks something like this:

> `divide(7,2)` should return `3.5`.

You should write your unit tests *before* you write your method. This helps you think through the design of your method before you get lost in the weeds implementing it. It also helps you think through many different scenarios of using it; in this case, thinking through the fact that you'll need to support dividing two integers but returning a float.

For our next program, I'm going to write the first unit test. Then, you write the method it describes, and use the example in the test to make sure the method behaves as described.

> `add(2,3)` should equal `"The sum of 2 and 3 is 5."`

Okay, go write your method!

Now, let's finish out our fancier, stringy calculator:

> `subtract(7,3)` should equal `"The difference between 7 and 3 is 4."`.  
> `multiply(3,4)` should equal `"The product of 3 and 4 is 12."`.  
> `divide(9,4)` should equal `"The quotient of 9 and 4 is 2.25."`.
