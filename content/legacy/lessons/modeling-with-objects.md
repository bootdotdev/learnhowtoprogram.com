Now that you know how to write functions using test-driven development, let's start working on more complicated programs.

Remember our definition of good code being code that's easy to change? OO is a powerful way to write code that lends itself to change.

Let's learn what OO is all about by building a game. This will be significantly more complex than anything we've built so far, so it will be a good example to illustrate how OO helps us manage complexity.

*Pig* is a dice game for two players. On a turn, one player rolls a die as many times as they like, until they either choose to stop (*hold*), or until they get a one. If they hold, they add the total of all the rolls on to their existing points. If they get a one, they get zero points. The first player to make it to one hundred points wins.

I'm going to set up a new folder for this project called *pig*, and make the usual folders and files for my HTML, CSS, JavaScript, and tests.

Here's the HTML and CSS for my page:

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css" media="all">
    <link href="css/styles.css" rel="stylesheet" type="text/css" media="all">
    <script src="js/jquery-1.10.2.js"></script>
    <script src="js/scripts.js"></script>
    <title>Pig Dice</title>
  </head>
  <body>
    <div class="container">
      <h1>Pig Dice</h1>

      <p class="lead">First player to 100 wins. If you roll a 1, you lose your points for the turn.</p>

      <div class="row">
        <div class="span-4" id="game">
          <p>Player 1 score: <span id="player1-score">0</span></p>
          <p>Player 2 score: <span id="player2-score">0</span></p>
        </div>

        <div class="span-4" id="controls">
          <p>Player <span id="current-player"></span>, your turn!</p>
          <button class="btn btn-primary" id="roll">Roll</button>
          <button class="btn btn-secondary" id="hold">Hold</button>
        </div>

        <div class="span-4" id="turn">
          <p>You rolled a <span id="current-roll"></span>.</p>

          <p>So far, you've scored <span id="current-turn-score"></span> points this turn.</p>
        </div>
      </div>
    </div>
  </body>
</html>
```

``` prettyprint
#turn {
  display: none;
}
```

I know, it's hideous. You've made much better-looking pages this past week, and I'm setting a bad example for you. I'm sorry :(

Okay, back to the code. So how do we actually go about writing the logic for this program? Object-oriented design guides us to break up our program into discrete pieces whose logic goes into objects. Let's start with something simple. We know that our game is going to have a couple players, so let's make an object for players. Each player should have a number (e.g. "Player 1" and "Player 2"), so here's my first test:

``` prettyprint
describe("Player", function() {
  it("lets you set its number", function() {
    var player = Object.create(Player);
    player.setNumber(1);
    player.number.should.equal(1);
  });
});
```

This might all look like a bunch of crazy code, but before I explain it, I want to show you how to make it pass:

``` prettyprint
var Player = {
  setNumber: function(number) {
    this.number = number;
  }
};
```

All right, so what's going on? Let's start with the `Player` object. This is an object just like the ones we used last week to solve the *Numbers in words* exercise. In *Numbers in words*, we paired names with values, like `{1: "one"}`. But here, we've set a property name to a function. This is how we create a method, just like all of those jQuery methods and array methods you've been using. So now we can call the method `Player.setNumber(1);`.

Okay, next up is the `this.number` bit. `this` refers to the object that we're currently working in. So `this.number = number` sets the `number` property on the `Player` object equal to the `number` parameter passed into the `setNumber()` method. Phew! That's a lot of *number*s. Make sure you can keep them all straight.

In our tests, we have this bit of code `player = Object.create(Player);`. This creates a new object using our `Player` object as a **prototype**. Anything in `Player` (with an uppercase *P*) is automatically available in `player` (with a lowercase *p*). Now, we have a powerful way to create as many players as we want for our game.

So to go through our test: we create `player` using the prototype `Player`. We call `setNumber(1)` on `player`. `player` reaches up through the prototype chain to `Player`, finds the `setNumber` method, and runs it. `setNumber()` sets the `number` property on `player` to `1`. Then, when the test calls `player.number`, `player` returns `1`, and our test passes.

One important thing to keep straight is that when we call `player.setNumber(1)`, it sets the number on `player`, but *not* on `Player`. This lets us use `Player` to make lots of players who act the same, but who each act independently.

Let's write another test:

``` prettyprint
describe("Player", function() {
  it("starts out with 0 points", function() {
    var player = Object.create(Player);
    player.score.should.equal(0);
  });
});
```

This is pretty easy to make pass:

``` prettyprint
var Player = {
  score: 0
};
```

Now, every object that uses `Player` as its prototype starts out with a score of 0.

Here's one last test for `Player` before we move on:

``` prettyprint
describe("Player", function() {
it("lets you add points to its score", function() {
var player = Object.create(Player);
player.addPoints(5);
player.score.should.equal(5);
});
});
```

And here's our entire `Player` object in all its glory:

``` prettyprint
var Player = {
setNumber: function(number) {
this.number = number;
},
addPoints: function(points) {
this.score += points;
},
score: 0
}
```

Now, let's move on to something a little more abstract and create an object for our game. Now, I know that our game is going to have several players, so here's my first test:

``` prettyprint
describe("Game", function() {
it("creates players", function() {
var game = Object.create(Game);
game.createPlayers(2);
game.players.length.should.equal(2);
});
});
```

And here's the code to make it pass:

``` prettyprint
var Game = {
createPlayers: function(numberOfPlayers) {
this.players = [];
for (var i = numberOfPlayers; i > 0; i--) {
var player = Object.create(Player);
player.setNumber(i);
this.players.push(player);
}
}
};
```

Great. Now we have some players in our game. The game is over when any player has 100 or more points, so let's write a couple tests for that. We'll start with the easy one, for the game not being over:

``` prettyprint
describe("Game", function() {
describe("over", function() {
it("is not over if no player has at least 100 points", function() {
var game = Object.create(Game);
game.createPlayers(1);
game.over().should.be.false;
});
});
});
```

Here, I've nested a `describe()` inside another `describe()`, since I know there will be at least two tests for `Game.over()`. Here's my code to make it pass:

``` prettyprint
var Game = {
over: function() {
return false;
}
};
```

Too easy. Let's finish this up, starting with another test:

``` prettyprint
describe("Game", function() {
describe("over", function() {
it("is over if a player has at least 100 points", function() {
var game = Object.create(Game);
game.createPlayers(1);
player = game.players[0];
player.addPoints(100);
game.over().should.be.true;
});
});
});
```

And make it pass:

``` prettyprint
var Game = {
over: function() {
return this.players.some(function(player) {
return player.score >= 100;
});
}
};
```

Here I've used the `some()` array method, which will return true if the callback returns true for at least one of the elements in the array.

Okay, we're getting closer to having some kind of working code. I think we should make a `Turn` object now. A turn has a player, so let's start with implementing that functionality:

``` prettyprint
describe("Turn", function() {
it("lets you set the player for the turn", function() {
var turn = Object.create(Turn);
var player = Object.create(Player);
turn.setPlayer(player);
turn.player.should.equal(player);
});
});
```

The code:

``` prettyprint
var Turn = {
setPlayer: function(player) {
this.player = player;
}
};
```

Now, a turn accumulates points. Let's start out by giving the turn 0 points to begin with:

``` prettyprint
describe("Turn", function() {
it("starts with 0 points", function() {
var turn = Object.create(Turn);
turn.points.should.equal(0);
});
});
```

``` prettyprint
var Turn = {
points: 0
};
```

Now, during your turn, you roll a die to get more points. Let's make an object for a die to roll:

``` prettyprint
describe("Die", function() {
it("returns a value when you roll it you roll it", function() {
var die = Object.create(Die);
die.roll().should.equal();
});
});
```

Wait, hold on, what should `die.roll()` return? It should be a value between 1 and 6, but how we can write a test when we don't know what the value will be? I know I can use `Math.random()` to get a random number between 0 and 1, and what I'd like to do is find a way to force `Math.random()` to return a predictable value each time.

What we need to do is use a **stub**. Let's download [SinonJS](http://sinonjs.org/), add it to your spec runner (with `<script src="sinon.js"></script>`), and then we can change our test to look like this:

``` prettyprint
describe("Die", function() {
it("returns a value when you roll it", function() {
var die = Object.create(Die);
sinon.stub(Math, 'random').returns(1);
die.roll().should.equal(6);
Math.random.restore();
});
});
```

This stubs out the `random` method on `Math` so that it always returns `1`. At the end of this test, we restore `Math.random()` to its original, un-stubbed state.

Now, here's the code to make this test pass:

``` prettyprint
var Die = {
roll: function() {
return Math.floor(Math.random() * 5 + 1);
}
};
```

Now that we've got a die, let's write a test for how we roll it on a turn. If you roll anything but a 1, you add the points to your turn. Here's a test for this functionality:

``` prettyprint
describe("Turn", function() {
describe("roll", function() {
it("adds the roll to the points if you roll anything but a 1", function() {
var turn = Object.create(Turn);
sinon.stub(Die, 'roll').returns(6);
turn.roll();
turn.points.should.equal(6);
Die.roll.restore();
});
});
});
```

Once again, we've used stubbing, here to eliminate the unpredictability of the die. You might be wondering why we didn't stub `Math.random()`. The reason is that we should have to know much about how `Die` works in our `Turn` tests, so that if the implementation of `Die` changes, we don't have to change our `Turn` tests as well. For example, if we discovered a more efficient way to generate random numbers than `Math.random()`, we wouldn't want to have to update our tests for `Turn` as well. Simply stubbing `Die.roll()` keeps our `Turn` tests independent of `Die`.

Here's the code to make the test pass:

``` prettyprint
var Turn = {
roll: function() {
var die = Object.create(Die);
var roll = die.roll();
this.points += roll;
}
};
```

I'm going to fast forward a bit and finish out our tests and functionality for `Die.roll()`:

``` prettyprint
describe("Turn", function() {
describe("roll", function() {
it("sets its points to 0 if you roll a 1", function() {
var turn = Object.create(Turn);
sinon.stub(Die, 'roll').returns(1);
turn.roll();
turn.points.should.equal(0);
Die.roll.restore();
});
it("is over if you roll a 1", function() {
var turn = Object.create(Turn);
sinon.stub(Die, 'roll').returns(1);
turn.roll();
turn.over.should.equal(true);
Die.roll.restore();
});
it("adds the roll to the points if you roll anything but a 1", function() {
var turn = Object.create(Turn);
sinon.stub(Die, 'roll').returns(6);
turn.roll();
turn.points.should.equal(6);
Die.roll.restore();
});
it("returns the value of the roll", function() {
var turn = Object.create(Turn);
sinon.stub(Die, 'roll').returns(6);
turn.roll().should.equal(6);
Die.roll.restore();
});
});
});
```

``` prettyprint
var Turn = {
points: 0,
setPlayer: function(player) {
this.player = player;
},
roll: function() {
var die = Object.create(Die);
var roll = die.roll();
if (roll === 1) {
this.over = true;
this.points = 0;
} else {
this.points += roll;
}
return roll;
}
};
```

Now, we need to take care of what happens when a player holds on their turn:

``` prettyprint
describe("Turn", function() {
it("adds its points to the player's score if you hold", function() {
var turn = Object.create(Turn);
var player = Object.create(Player);
turn.setPlayer(player);
sinon.stub(Die, 'roll').returns(6);
turn.roll();
turn.hold();
player.score.should.equal(6);
Die.roll.restore();
});
it("is over if you hold", function() {
var turn = Object.create(Turn);
var player = Object.create(Player);
turn.setPlayer(player);
turn.hold();
turn.over.should.equal(true);
});
});
```

``` prettyprint
var Turn = {
hold: function() {
this.player.addPoints(this.points);
this.over = true;
}
};
```

Let's take a break from all of these objects and start to build the user interface out, so that we can see what pieces we're missing. Here's my first pass:

``` prettyprint
$(function() {
var game = Object.create(Game);
game.createPlayers(2);
var currentPlayer = game.currentPlayer;
$("#current-player").append(currentPlayer.number);
var currentTurn = Object.create(Turn);
currentTurn.setPlayer(currentPlayer);
$("button#roll").click(function() {
var currentRoll = currentTurn.roll();
$("#current-roll").empty().append(currentRoll);
$("#current-turn-score").empty().append(currentTurn.points);
$("#turn").show();
if (currentTurn.over) {
alert("You rolled a 1. Your turn is over!")
$("#player" + currentPlayer.number + "-score").empty().append(currentPlayer.score);
currentPlayer = game.nextPlayer();
$("#turn").hide();
$("#current-player").empty().append(currentPlayer.number);
var currentTurn = Object.create(Turn);
currentTurn.setPlayer(currentPlayer);
}
});
$("button#hold").click(function() {
currentTurn.hold();
$("#player" + currentPlayer.number + "-score").empty().append(currentPlayer.score);
alert("You scored " + currentTurn.points + " points this turn.");
currentPlayer = game.nextPlayer();
if (game.over()) {
alert("Player " + game.winner().number + " wins!")
} else {
$("#turn").hide();
$("#current-player").empty().append(currentPlayer.number);
currentTurn = Object.create(Turn);
currentTurn.setPlayer(currentPlayer);
}
});
});
```

As I was writing this, I realized that I need to set the current player for the game, and that I need a `Game.nextPlayer()` method. Let's write a test for them, and then implement them:

``` prettyprint
describe("Game", function() {
describe("createPlayers", function() {
it("sets the current player after creating players", function() {
var game = Object.create(Game);
game.createPlayers(1);
player = game.players[0];
game.currentPlayer.should.equal(player);
});
});
describe("nextPlayer", function() {
it("changes the player to the next player", function() {
var game = Object.create(Game);
game.createPlayers(2);
var oldCurrentPlayer = game.currentPlayer;
var newCurrentPlayer = game.players.filter(function(player) {
return player !== oldCurrentPlayer;
}).pop();
game.nextPlayer();
game.currentPlayer.should.equal(newCurrentPlayer);
});
it("returns the current player", function() {
var game = Object.create(Game);
game.createPlayers(2);
var oldCurrentPlayer = game.currentPlayer;
var newCurrentPlayer = game.players.filter(function(player) {
return player !== oldCurrentPlayer;
}).pop();
game.nextPlayer().should.equal(newCurrentPlayer);
});
});
});
```

``` prettyprint
var Game = {
createPlayers: function(numberOfPlayers) {
this.players = [];
for (var i = numberOfPlayers; i > 0; i--) {
player = Object.create(Player);
player.setNumber(i);
this.players.push(player);
this.nextPlayer();
}
},
nextPlayer: function() {
this.currentPlayer = this.players.pop();
this.players.unshift(this.currentPlayer);
return this.currentPlayer;
}
};
```

While we're at it, let's take care of getting the winner of a game:

``` prettyprint
describe("Game", function() {
describe("winner", function() {
it("tells you who the winner is", function() {
var game = Object.create(Game);
game.createPlayers(1);
var winner = game.players[0];
winner.addPoints(100);
game.winner().should.equal(winner);
});
});
});
```

``` prettyprint
var Game = {
createPlayers: function(numberOfPlayers) {
this.players = [];
for (var i = numberOfPlayers; i > 0; i--) {
player = Object.create(Player);
player.setNumber(i);
this.players.push(player);
this.nextPlayer();
}
},
winner: function() {
return this.players.reduce(function(highestScorerYet, currentPlayer) {
if (highestScorerYet.score > currentPlayer.score) {
return highestScorerYet;
} else {
return currentPlayer;
}
});
}
};
```

If you haven't seen the `Array.reduce()` method yet, it will run a callback on each element of an array, letting you pass a value from one loop to the next, and returning the final value your callback returns. Here, each iteration returns the higher of the current and previous iteration, so the highest-scoring player wins.

Now, let's just clean up a little duplication in our user interface code:

``` prettyprint
$(function() {
function endTurn() {
$("#player" + currentPlayer.number + "-score").empty().append(currentPlayer.score);
currentPlayer = game.nextPlayer();
}
function newTurn() {
$("#turn").hide();
$("#current-player").empty().append(currentPlayer.number);
var currentTurn = Object.create(Turn);
currentTurn.setPlayer(currentPlayer);
return currentTurn;
}
var game = Object.create(Game);
game.createPlayers(2);
var currentPlayer = game.currentPlayer;
var currentTurn = newTurn();
$("button#roll").click(function() {
var currentRoll = currentTurn.roll();
$("#current-roll").empty().append(currentRoll);
$("#current-turn-score").empty().append(currentTurn.points);
$("#turn").show();
if (currentTurn.over) {
alert("You rolled a 1. Your turn is over!")
endTurn();
currentTurn = newTurn();
}
});
$("button#hold").click(function() {
currentTurn.hold();
endTurn();
alert("You scored " + currentTurn.points + " points this turn.");
if (game.over()) {
alert("Player " + game.winner().number + " wins!")
} else {
currentTurn = newTurn();
}
});
});
```

Here's [the entire scripts and specs](https://gist.github.com/michaelrkn/6148633) so you can read through them all yourself.

## Cheat sheet

Coming soon!
