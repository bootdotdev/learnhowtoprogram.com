At this point, we're going to start writing significantly more challenging methods. Don't give up!

If you've been pairing but haven't felt like it's given you a huge benefit so far, you will probably begin to appreciate it much more soon. (If you have been appreciating pairing, then good work!) If you aren't pairing, now's a great time to find somebody else, teach them everything you've learned so far, and get yourself a pair.

If pairing isn't possible, remember my earlier advice: explain what your program does to a friend or family member. Break it down in language they can understand, and tell them about the problem you're having. If you don't have anybody to turn to, get a rubber ducky and explain the problem to it. The answer will often come to you as you're explaining.

Okay, ready?!

Leap years are divisible by 4 (like 1992 and 1996). There is an exception, though, and an exception to the exception: if a year is divisible by 100, it's not a leap year (like 1900), unless it is also divisible by 400 (like the year 2000).

Write a `leap_year?` method that takes a year as an argument and returns `true` if the year is a leap year and `false` if it is not.

The `%` operator will come in handy here.

Here are your unit tests:

> `leap_year?(1983)` should equal `false`.  
> `leap_year?(1992)` should equal `true`.  
> `leap_year?(1900)` should equal `false`.  
> `leap_year?(2000)` should equal `true`.

This program is more complicated than anything you've done yet. Instead of trying to write the whole program at once, focus on one unit test at a time. Make the first one pass, then the second, then the third, and finally the fourth. Don't even think about the third until you've finished the second, or the fourth until you've finished the third; you will move faster and write better code if you only try to solve one problem at a time.
