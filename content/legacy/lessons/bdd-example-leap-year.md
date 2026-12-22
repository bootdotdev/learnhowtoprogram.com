Now that you have a basic understanding of the theory behind BDD, let’s use BDD to help us write a function to figure out if a year is a leap year. First, let's set up the tools we need. We'll create a project directory called `leap-year`, with the usual folders for `js` and `css`, plus a new one called `spec`.

We're going to use the [Mocha spec framework](http://visionmedia.github.io/mocha/). The project's source code is hosted on [GitHub](https://github.com/visionmedia/mocha) (which is where you'll soon host your own code). On the right side of the screen, at the bottom of the sidebar, is a button that says *Download ZIP*; click it and, in the folder that gets un-zipped from the download, copy `mocha.js` and `mocha.css` into the `spec` folder.

Alongside Mocha, we'll use the [Chai](http://chaijs.com/) assertion library. Go to its homepage, and under the *Download* section, click *Browser* and then *Download chai.js*. Save the file into your `spec` folder as well.

Finally, we need to set up a page to run our specs. The [Mocha homepage](http://visionmedia.github.io/mocha/#browser-support) has instructions on how to set up such a page, which I've slightly adapted for our purposes below. Create a file in the `spec` folder called `spec-runner.html` and copy the following code:

spec-runner.html

``` prettyprint
<html>
<head>
  <title>Mocha spec runner</title>
  <link rel="stylesheet" href="mocha.css">
</head>
<body>
  <div id="mocha"></div>
  <script src="../js/jquery-1.11.0.js"></script>
  <script src="../js/scripts.js"></script>
  <script src="mocha.js"></script>
  <script src="chai.js"></script>
  <script>mocha.setup('bdd');</script>
  <script src="specs.js"></script>
  <script>
    should = chai.should();
    mocha.checkLeaks();
    mocha.globals(['jQuery']);
    mocha.run();
  </script>
</body>
</html>
```

This should mostly look pretty familiar - we're linking our jQuery and `scripts.js` files, along with the JavaScript files for Mocha and Chai. Here's an explanation of everything that's going on here:

- We load up jQuery and the JavaScript that we're going to write in `scripts.js`. The `..` at the beginning of the path to our JavaScript files tells the browser to look in the parent directory of where we currently are. (A single `.` means to look in the current directory.)
- We load Mocha and Chai.
- The line `<script>mocha.setup('bdd');</script>` should look a little funny - we've actually included the script within the `<script>` tag, rather than linking to it. This is usually done only when there's a very small amount of code to be run, and putting it in its own file is overkill. Here, the `mocha.setup('bdd')` code tells Mocha to use the BDD style of writing specs (as opposed to the TDD style, which just uses a slightly different syntax).
- `specs.js` is where we're going to write our specs in just a minute.
- Finally, we have another inline script that finishes setting up Mocha, and then runs our specs.

Let's write our first spec now, in `specs.js`:

specs.js

``` prettyprint
describe('leapYear', function() {
  it("is false for a year that is not divisible by 4", function() {
    leapYear(1999).should.equal(false);
  });
});
```

Let's walk through this:

1.  The `describe()` function takes a string as its first argument, in which you provide a string describing the behavior you want to build. Usually, this will be the name of the function you're building out - in this case, `'leapYear'`. The second argument is a function containing the `it()` function.
2.  The `it()` function also takes a string as its first argument, in which you provide the plain-english description of the behavior you're building. The second argument is a function containing the example.
3.  The example describes the behavior we expect the function to have. In this case, we expect that when we run `leapYear()` with the argument `1999`, it will return false.

Just like with our vending machine specs, we haven’t said anything about how the `leapYear()` function works - we've only described an input and an output. In other words, we've said *what* `leapYear(1999)` should do (return `false`), but not *how* it should do it.

Let's open our spec runner in the browser and see what happens. You should get an error that says *leapYear is not defined*. This is good! We want our spec to fail, because we haven't implemented its behavior yet.

Now, let's write the code in `scripts.js` to make this spec pass:

scripts.js

``` prettyprint
var leapYear = function(year) {
  return false;
};
```

Does this bother you? I haven't even checked to make sure the year is even or odd - I'm just returning `false` no matter what. But remember, we're only writing just enough code to make our spec pass. If we checked for being even or odd, we'd be getting ahead of ourselves. This may feel like a bit of overkill for such a simple problem, but if you practice the discipline of BDD now on these easier problems, you'll be good at it when you get to more difficult situations.

If we check our spec runner, we'll see that our spec passes now. Hooray!

Let's write another spec together:

specs.js

``` prettyprint
describe('leapYear', function() {
  it("is false for a year that is not divisible by 4", function() {
    leapYear(1999).should.equal(false);
  });

  it("is true for most years divisible by 4", function() {
    leapYear(2012).should.equal(true);
  });
});
```

Our spec runner says `expected false to equal true`. As we want, our spec is failing; now, let's make it pass:

scripts.js

``` prettyprint
var leapYear = function(year) {
  if (year % 4 === 0) {
    return true;
  } else {
    return false;
  }
};
```

And our specs pass.

Let's do a couple more together:

specs.js

``` prettyprint
describe('leapYear', function() {
  it("is false for a year that is not divisible by 4", function() {
    leapYear(1999).should.equal(false);
  });

  it("is true for most years divisible by 4", function() {
    leapYear(2012).should.equal(true);
  });

  it("is false for most years divisible by 100", function() {
    leapYear(1900).should.equal(false);
  });
});
```

We'll check to make sure the spec fails, and then implement the behavior:

scripts.js

``` prettyprint
var leapYear = function(year) {
  if (year % 100 === 0) {
    return false;
  } else if (year % 4 === 0) {
    return true;
  } else {
    return false;
  }
};
```

Now, the last part of the BDD cycle is to refactor our code. I see two places that are both returning `false`; I'm going to clean that up a bit:

scripts.js

``` prettyprint
var leapYear = function(year) {
  if ((year % 4 === 0) && (year % 100 !== 0)) {
    return true;
  } else {
    return false;
  }
};
```

We can double-check to make sure we didn't break anything by running our specs and seeing that they're all still green.

Now, here's how I can use my `leapYear()` function in a web page:

leap-year.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <link href="css/styles.css" rel="stylesheet" type="text/css">
    <script src="js/jquery-1.10.2.js"></script>
    <script src="js/scripts.js"></script>
    <title>Leap year detector</title>
  </head>
  <body>
    <div class="container">
      <h1>Leap year detector</h1>

      <form id="leap-year">
        <div class="form-group">
          <label for="year">Enter a year and find out if it's a leap year:</label>
          <input id="year" type="text">
        </div>

        <button type="submit" class="btn">Find out!</button>
      </form>

      <div id="result">
        <p><span class="year"></span> is <span class="not"></span> a leap year.</p>
      </div>
    </div>
  </body>
</html>
```

styles.css

``` prettyprint
#result {
  display: none;
}
```

scripts.js

``` prettyprint
var leapYear = function(year) {
  if ((year % 4 === 0) && (year % 100 !== 0)) {
    return true;
  } else {
    return false;
  }
};

$(document).ready(function() {
  $("form#leap-year").submit(function(event) {
    var year = parseInt($("input#year").val());
    var result = leapYear(year);

    $(".year").text(year);
    if (!result) {
      $(".not").text("not");
    }

    $("#result").show();
    event.preventDefault();
  });
});
```

## Cheat sheet

[Mocha spec framework](http://visionmedia.github.io/mocha/): [download ZIP](https://github.com/visionmedia/mocha), copy `mocha.js` and `mocha.css` into `spec` folder.

[Chai assertion library](http://chaijs.com/): *Download*, *Browser*, *Download chai.js* into `spec` folder.

Spec runner page:

spec-runner.html

``` prettyprint
<html>
<head>
  <title>Mocha spec runner</title>
  <link rel="stylesheet" href="mocha.css">
</head>
<body>
  <div id="mocha"></div>
  <script src="../js/jquery-1.11.0.js"></script>
  <script src="../js/scripts.js"></script>
  <script src="mocha.js"></script>
  <script src="chai.js"></script>
  <script>mocha.setup('bdd');</script>
  <script src="specs.js"></script>
  <script>
    should = chai.should();
    mocha.checkLeaks();
    mocha.globals(['jQuery']);
    mocha.run();
  </script>
</body>
</html>
```

Example specs:

specs.js

``` prettyprint
describe('leapYear', function() {
  it("is false for a year that is not divisible by 4", function() {
    leapYear(1999).should.equal(false);
  });

  it("is true for most years divisible by 4", function() {
    leapYear(2012).should.equal(true);
  });
});
```
