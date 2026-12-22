Let's take another look at our code for creating a person from the last lesson:

``` prettyprint
var suzy = {
  name: "Suzy McSuzerson",
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};
```

Now, what if we need to create a couple people with that `sayHello()` method? We'd have to do something like this:

``` prettyprint
var suzy = {
  name: "Suzy McSuzerson",
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};

var larry = {
  name: "Larry McLarryson",
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};

var lilly = {
  name: "Lilly McLillyson",
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};
```

That's an awful lot of repetition of our `sayHello()` method. In our web pages we've made so far, we've only had to define the method once, but you can imagine that as our programs grow more complex, they'll need to be re-used in a number of places. It would be better if we could have a special type of "person object" that automatically had the `sayHello()` method included on it.

In JavaScript, we do this by creating a **prototype**. A prototype is an object that you can make copies of as the basis for other objects. We can define `sayHello()` on our prototype, and then whenever we need to create a new person, we can use the prototype as a starting point. Here's how it looks:

``` prettyprint
var Person = {
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};

var suzy = Object.create(Person);
suzy.name = "Suzy McSuzerson";
suzy.sayHello();

var larry = Object.create(Person);
larry.name = "Larry McLarryson";
larry.sayHello();

var lilly = Object.create(Person);
lilly.name = "Lilly McLillyson";
lilly.sayHello();
```

Conventionally, JavaScript developers tend to use a capital letter to start a variable name when the object is going to be used as a prototype. But actually, any object in JavaScript can be used as a prototype to create another object.

When you want to use a object as a prototype for another object, you simply pass that object into `Object.create()`. A new object is returned that has all of the same properties and methods as the original object. The new object is often called an **instance** of the prototype.

Let's try another example of how to use prototypal inheritance:

``` prettyprint
var BankAccount = {
  balance: 0,
  withdraw: function(amount) {
    this.balance = this.balance - amount;
  },
  deposit: function(amount) {
    this.balance = this.balance + amount;
  }
};

var myBankAccount = Object.create(BankAccount);
myBankAccount.balance;
myBankAccount.deposit(20);
myBankAccount.balance;

var yourBankAccount = Object.create(BankAccount);
yourBankAccount.balance;
yourBankAccount.withdraw(1000000);
yourBankAccount.balance;
```

Once again, we define a prototype `BankAccount` that we can use for creating new instances of bank accounts, so that they come pre-built with `withdraw()` and `deposit()` methods, as well as a default balance of 0.

Using prototypes also makes it possible to write specs for our methods:

specs.js

``` prettyprint
describe("BankAccount", function() {
  describe("deposit", function() {
    it("adds the amount to the balance", function() {
      var testBankAccount = Object.create(BankAccount);
      testBankAccount.deposit(10);
      testBankAccount.balance.should.equal(10);
    });
  });

  describe("withdraw", function() {
    it("subtracts the amount from the balance", function() {
      var testBankAccount = Object.create(BankAccount);
      testBankAccount.withdraw(10);
      testBankAccount.balance.should.equal(-10);
    });
  });
});
```

It's common to have an outer `describe` for each prototype (e.g. `BankAccount`), and then group all the specs for each method together in an inner `describe` with that method's name (e.g. `deposit`).

From now on, you should use prototypes for defining your methods (and any initial values of properties), and use BDD to help you write those methods.

## Cheat sheet

Make a prototype object with methods common to that type of object and initial property values:

``` prettyprint
var BankAccount = {
  balance: 0,
  withdraw: function(amount) {
    this.balance = this.balance - amount;
  },
  deposit: function(amount) {
    this.balance = this.balance + amount;
  }
};
```

Start prototype variable names with a capital letter.

Use the prototype to create another object, also called an instance of the prototype:

``` prettyprint
var myBankAccount = Object.create(BankAccount);
```

Call methods and properties on the instance just as if the properties were defined on the object:

``` prettyprint
myBankAccount.balance;
myBankAccount.deposit(20);
```
