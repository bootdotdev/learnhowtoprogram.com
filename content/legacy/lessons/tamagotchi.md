When I was a kid, [Tamagotchis](http://en.wikipedia.org/wiki/Tamagotchi) were popular for a while. They were kind of like electronic pets that you would carry around with you and press buttons to feed it, play with it, and put it to sleep. (Or something like that - I honestly never had one.) If you didn't give it enough food or attention, it would die.

Let's make a Tomagotchi web page. You should be able to click a button to check on the pet and see how it's doing. Other buttons can be used to feed it, play with it, and put it to sleep. If you don't do any of these often enough, when you check on it, it should be dead.

Here's an example of a couple specs I might use to help design my Tomagotchi:

specs.js

``` prettyprint
describe("Tamagotchi", function() {
  describe("initialize", function() {
    it("sets the name and a few other properties", function() {
      var myPet = Object.create(Tamagotchi);
      myPet.initialize("lil dragon");
      myPet.name.should.equal("lil dragon");
      myPet.foodLevel.should.equal(10);
      myPet.sleepLevel.should.equal(10);
      myPet.activityLevel.should.equal(10);
    });
  });

  describe("timePasses", function() {
    it("decreases the amount of food the Tamogatchi has left by 1", function() {
      var myPet = Object.create(Tamagotchi);
      myPet.initialize("lil dragon");
      myPet.timePasses();
      myPet.foodLevel.should.equal(9);
    });
  });

  describe("isAlive", function() {
    it("is alive if the food level is above 0", function() {
      var myPet = Object.create(Tamagotchi);
      myPet.isAlive().should.equal(true);
    });

    it("is dead if the food level is 0", function() {
      var myPet = Object.create(Tamagotchi);
      myPet.foodLevel = 0;
      myPet.isAlive().should.equal(false);
    });
  });
});
```

It's a very rough approximation of the game, as time only passes when we tell it to - perhaps every time we check on the Tamagotchi, we can run the `timePasses()` method.
