Now that you've had a chance to practice using objects to store information, let's turn to the second primary function of objects: adding behavior. Objects are often said to embody *state* and *behavior*; properties store their state, and methods give them behavior.

What do we mean by behavior? Well, for example, an array is actually a type of object. It has behaviors like looping (`forEach()`), and adding and removing elements (`push()` and `pop()`). (It also has one property: `length`.)

JavaScript also wraps primitives (like strings and numbers) in objects. Numbers have behaviors like converting between fixed-point and exponential notation (`toFixed()` and `toExponential()`). Strings have behaviors like returning the character at an index (`charAt()`) and determining whether it contains another string (`contains()`).

Let's make our own methods on an object. For example, we could have an object that represents a person, and create a method for it to say hello:

``` prettyprint
var suzy = {
  name: "Suzy McSuzerson",
  sayHello: function() {
    alert("Hello there!");
  }
};

suzy.sayHello();
```

Similarly, we could create another method for it to say goodbye:

``` prettyprint
suzy.sayGoodbye = function() {
  alert("Goodbye now!");
};

suzy.sayGoodbye();
```

A method is just a property whose value is a function. To call the method, we use the same notation as a property, but add the `()` to the end so that JavaScript runs the method, rather than just returning the function itself.

Now, let's customize our method a little bit:

``` prettyprint
var suzy = {
  name: "Suzy McSuzerson",
  sayHello: function() {
    alert("Hello there! I'm Suzy McSuzerson.");
  }
};
```

The problem here is that Suzy might end up changing her name:

``` prettyprint
suzy.name = "Suzy McSousaphone";
suzy.sayHello();
```

We should insert her name into her greeting based on whatever value her `name` property happens to have at the moment:

``` prettyprint
var suzy = {
  name: "Suzy McSuzerson",
  sayHello: function() {
    alert("Hello there! I'm " + this.name + ".");
  }
};
```

The `this` keyword refers to the object in which it's used. Any time you want to reference an object's properties from within one of its methods, you use `this`.

Now, if we change Suzy's name, our method will stay up to date:

``` prettyprint
suzy.name = "Suzy McSousaphone";
suzy.sayHello();
```

Let's check out another example now:

``` prettyprint
var rectangle = {
  length: 22,
  width: 10,
  area: function() {
    return this.length * this.width;
  }
};

rectangle.area();
```

Pretty straightforward: we make an object for a rectangle, with a couple properties for length and width, and a method that calculates the rectangle's area.

Now, let's incorporate a couple methods into our address book:

scripts.js

``` prettyprint
...
var newContact = { firstName: inputtedFirstName,
                   lastName: inputtedLastName,
                   addresses: [],
                   fullName: function() {
                     return this.firstName + " " + this.lastName;
                   }
                 };
...
var newAddress = { street: inputtedStreet,
                   city: inputtedCity,
                   state: inputtedState,
                   fullAddress: function() {
                     return this.street + " " this.city + " " + this.state;
                   }
                 };
...
$("ul#contacts").append("<li><span class='contact'>" + newContact.fullName() + "</span></li>");
...
$("#show-contact h2").text(newContact.fullName());
...
$("ul#addresses").append("<li>" + address.fullAddress() + "</li>");
...
```

## Cheat sheet

Methods are properties whose value is a function:

``` prettyprint
var rectangle = {
  length: 22,
  width: 10,
  area: function() {
    return this.length * this.width;
  }
};
```

Methods can refer to properties on the object on which they are called using `this`.

Call methods by adding `()` to the end of the property:

``` prettyprint
rectangle.area();
```
