## Leap year

Here's your first assignment for class:

- Follow along with the leap year lesson, building the app with the guidance of the lesson.
- There's one final rule for leap years: if a year is divisible by 400, it is a leap year. Write a test, make it pass, then refactor your code.
- There's a bug in the code! If you enter a year that isn't a leap year, and then enter a year that is, it incorrectly tells you that that the year is not a leap year. Fix this bug.

Don't worry about finishing all of the exercises on this page! People come to Epicodus with different levels of experience and different speeds of learning, and you should go at the pace that's right for you. It's better to really understand what you're working on than try to rush through anything. If you don't finish all the exercises today, no need to do them for homework. We're all going to start with new exercises tomorrow - the idea is that we cover the same *breadth* of knowledge, but there are enough exercises that everybody can go to different *depths*.

## Queen attack

If you finish the leap year project, here's another one for you. In chess, a queen can move horizontally, vertically, and diagonally, making it the most powerful piece on the board. If another piece is within its line of sight, the queen can attack it. We're going to make a page that lets the user choose two positions on a chess board, and tell whether a queen can attack one position from the other.

Here's your first test:

``` prettyprint
describe('queenAttack', function() {
  it('is false if the coordinates are not horizontally, vertically, or diagonally in line with each other', function() {
    queenAttack([1, 1], [2, 3]).should.equal(false);
  });
});
```

After you make that one pass, write a spec for a queen attacking horizontally, and get it to pass; then one for vertically, and get it to pass; and finally one for diagonally. Remember to refactor if appropriate. Don't be tempted to write a singe test for the `true` case (e.g., it 'is true if it can attack horizontally or vertically or diagonally') - there are three separate behaviors here for horizontal, vertical, and diagonal.

Once you have the `queenAttack()` function working, create a web page where users can enter sets of coordinate and find out if a queen can attack from them.

## Triangle

Okay, here's one more, if you get through the other two and have time left in your day. Make a web page that lets the user input the lengths of the sides of a triangle, and tells whether they form an equilateral, isosceles, or scalene triangle. If you're not familiar with these terms, here are definitions:

- equilateral: all sides are equal;
- isosceles: exactly 2 sides are equal;
- scalene: no sides are equal.

Keep in mind that not all combinations of three numbers make valid triangles. For example, (2, 2, 8) does not make a triangle. The general rule is that if one side is at least as long as the other two combined, the lengths do not form a triangle.
