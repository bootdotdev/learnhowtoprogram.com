If you're anything like me, you're starting to get tired of all the steps you have to run through every time you make an instance: create the object, create various properties, create empty arrays to push other objects onto, and so on. Let's create a method to make this simpler.

We'll start with something simple: I'd like to be able to create a contact and tell it its first and last name, all in one go. We'll start out with a spec to describe this behavior:

specs.js

``` prettyprint
describe("Contact", function() {
  describe("initialize", function() {
    it("sets the first and last name", function() {
      var testContact = Object.create(Contact);
      testContact.initialize("Mary", "Jane");
      testContact.firstName.should.equal("Mary");
      testContact.lastName.should.equal("Jane");
    });
  });
});
```

Generally, you should only write one *assertion*, or `.should`, per spec. But since this is so simple, and the method sets two properties, I'm taking a shortcut and testing both in one spec.

Now, let's write the method:

scripts.js

``` prettyprint
var Contact = {
  initialize: function(initializedFirstName, initializedLastName) {
    this.firstName = initializedFirstName;
    this.lastName = initializedLastName;
  }
};
```

Notice here that we have a *parameter* called `initializedFirstName`, that accepts the first argument to `initialize()`; and we also have a *property* called `firstName`, which is set equal to that parameter. Properties store information about an object; as long as the object exists, the property value is stored. Variables (including parameters) store temporary information in a function; as soon as the function finishes running, the information disappears.

Now, we can refactor this code:

scripts.js

``` prettyprint
var newContact = Object.create(Contact);
newContact.firstName = inputtedFirstName;
newContact.lastName = inputtedLastName;
newContact.addresses = [];
```

into this:

scripts.js

``` prettyprint
var newContact = Object.create(Contact);
newContact.initialize(inputtedFirstName, inputtedLastName);
newContact.addresses = [];
```

This `initialize()` method is a good start, and I want to take it further. Let's have it set up the `addresses` property for us as well. First, the spec:

specs.js

``` prettyprint
describe("Contact", function() {
  describe("initialize", function() {
    it("sets up an empty array for the addresses property", function() {
      var testContact = Object.create(Contact);
      testContact.initialize("Mary", "Jane");
      testContact.addresses.should.eql([]);
    });
  });
});
```

Then, the code:

scripts.js

``` prettyprint
var Contact = {
  initialize: function(firstName, lastName) {
    this.firstName = firstName;
    this.lastName = lastName;
    this.addresses = [];
  }
}
```

Now, our user interface simply has to run:

scripts.js

``` prettyprint
var newContact = Object.create(Contact);
newContact.initialize(inputtedFirstName, inputtedLastName);
```

## Cheat sheet

A convenient way to create new objects and set their initial properties:

``` prettyprint
var Contact = {
  initialize: function(firstName, lastName) {
    this.firstName = firstName;
    this.lastName = lastName;
    this.addresses = [];
  }
}
```
