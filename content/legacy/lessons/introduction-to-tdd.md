You've learned how to do some pretty cool things with HTML, CSS, and JavaScript, and we're about to start working on how to solve more difficult problems in programming. Programmers often face a couple of related challenges when we're building software:

- We often have to solve a problem but don't understand it fully, so we can't figure out the solution all at once in our heads.
- We don't know where to start when we're working on a new project or problem.
- The code we write is complicated and difficult to understand, both for other developers, and for ourselves, especially if we have to revisit the code after a while of not working on it.
- When we try to add or change something in the code we write, we accidentally break something - and often don't realize it until our users complain.

In the last decade or so, an approach called **test-driven development** or **TDD** has gained popularity as a way of helping overcome these problems. Here's how TDD works.

If I told you to write a function that translates English words into Pig Latin, your thoughts would probably be something like this: "Okay, I need to have a function, call it englishToPigLatin(), and it needs to accept an argument with the English word, and if it starts with a vowel, then I need to just add 'ay' onto the end, but if it starts with a consonant, I need to put the consonant at the end and then add 'ay', oh but if it starts with two consonants then I need to put them both on the end, and are there any words that start with three consonants?...." And then after you finished your code, you'd realize that you need to take care of words that start with "qu", and you'd have to be worried that you might accidentally break something else when you made that change, especially if you tried to clean up your code as you went.

TDD helps us focus our thought process and write clean code by requiring that we solve only one problem at a time. Here's how it works:

1.  Write an automated test for a new feature.
2.  Make sure the test fails, and that it fails for the right reason.
3.  Write just enough code to make the test pass.
4.  Run all of your tests, and fix any that have broken because of the new feature.
5.  Refactor your code.
6.  Repeat.

Let's write our Pig Latin function to illustrate how this works. First, let's set up the tools we need to practice TDD. We'll create a project directory called `pig-latin`, with the usual folders for `js` and `css`, plus a new one called `spec`. **Spec** is just another name for a test.

We're going to use the [Mocha test framework](http://visionmedia.github.io/mocha/). The project's source code is hosted on [GitHub](https://github.com/visionmedia/mocha) (which is where you'll eventually host your own code). On the right side of the screen, at the bottom of the sidebar, is a button that says *Download ZIP*; click it and, in the folder that gets un-zipped from the download, copy `mocha.js` and `mocha.css` into the `spec` folder.

Alongside Mocha, we'll use the [Chai](http://chaijs.com/) assertion library. Go to its homepage, and under the *Download* section, click *Browser* and then *Download chai.js*. Save the file into your `spec` folder as well.

Finally, we need to set up a page to run our tests. The [Mocha homepage](http://visionmedia.github.io/mocha/#browser-support) has instructions on how to set up such a page, which I've slightly adapted for our purposes below. Create a file in the `spec` folder called `spec-runner.html` and copy the following code:

spec-runner.html

``` prettyprint
<html>
<head>
  <title>Mocha spec runner</title>
  <link rel="stylesheet" href="mocha.css">
</head>
<body>
  <div id="mocha"></div>
  <script src="../js/jquery-1.10.2.js"></script>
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
- The line `<script>mocha.setup('bdd');</script>` should look a little funny - we've actually included the script within the `<script>` tag, rather than linking to it. This is usually done only when there's a very small amount of code to be run, and putting it in its own file is overkill. Here, the `mocha.setup('bdd')` code tells Mocha to use the **BDD**, or **behavior-driven development**, interface for our tests. BDD is a variant of TDD that uses more plain-English syntax than traditional TDD. The word *spec* is more commonly associated with BDD; *test* is more commonly used in traditional TDD. Don't worry too much about the differences between BDD and TDD - it's mostly semantics.
- `specs.js` is where we're going to write our tests in just a minute.
- Finally, we have another inline script that finishes setting up Mocha, and then runs our tests.

Let's write our first test now, in `specs.js`:

specs.js

``` prettyprint
describe('englishToPigLatin', function() {
  it("adds 'ay' to the end of a word that starts with a vowel", function() {
    englishToPigLatin('apple').should.equal('appleay');
  });
});
```

Let's walk through this:

1.  The `describe()` function takes a string as its first argument, in which you provide a string describing what it is you're testing. Usually, this will be the name of the function to test - in this case, `'englishToPigLatin'`. The second argument is a function containing the `it()` function.
2.  The `it()` function also takes a string as its first argument, in which you provide a plain-english description of the feature you're testing. The second argument is a function containing an **assertion**.
3.  The assertion contains an example of what the code should do. Here, the example is that 'apple' should be changed into 'appleay'. The nice thing about these Mocha + Chai tests is that they read much like English.

Let's open our spec runner in the browser and see what happens. You should get an error that says *englishToPigLatin is not defined*. This is good! Remember, we actually want our tests to fail at first. We haven't written the code to this test pass, so if it does pass, we know we've tested the wrong thing. This keeps us honest, too - if we only write just enough code to make our tests pass, and we only write failing tests, then we will cover 100% of our code with tests. This makes it very easy to change our code down the road.

Now, let's write the code in `scripts.js` to make this test pass:

scripts.js

``` prettyprint
function englishToPigLatin(englishWord) {
  return englishWord + 'ay';
}
```

Does this bother you? I haven't even checked to make sure the word starts with a vowel - I'm just naively adding 'ay' to the end of whatever I'm given. But remember, we're only writing just enough code to make our test pass. If we checked that the first letter is a vowel, we'd be getting ahead of ourselves. This may feel like a bit of overkill for such a simple problem, but if you practice the discipline of TDD now on these easier problems, you'll be good at it when you get to more difficult situations.

If we check our spec runner, we'll see that our test passes now. Hooray!

Let's write one more test together:

specs.js

``` prettyprint
describe('englishToPigLatin', function() {
  it("adds 'ay' to the end of a word that starts with a vowel", function() {
    englishToPigLatin('apple').should.equal('appleay');
  });

  it("takes the first letter and puts it at the end if the word starts with a consonant, and then adds 'ay'", function() {
    englishToPigLatin('kitty').should.equal('ittykay');
  })
});
```

Our test runner says `expected 'kittyay' to equal 'ittykay'`. Now we have a reason to check if the first letter is a vowel. Here's my updated code:

scripts.js

``` prettyprint
function englishToPigLatin(englishWord) {
  if (englishWord.charAt(0) === 'a' || englishWord.charAt(0) === 'e' || englishWord.charAt(0) === 'i' || englishWord.charAt(0) === 'o' || englishWord.charAt(0) === 'u') {
    return englishWord + 'ay';
  } else {
    return englishWord.slice(1) + englishWord.charAt(0) + 'ay';
  }
}
```

And our tests pass.

The last part of the TDD cycle is refactoring our code. The code I wrote works, but it's a bit messy - the logic of figuring out if something is a vowel seems like it should go in its own function. I'm going to do that now - starting with a test:

specs.js

``` prettyprint
describe('isVowel', function() {
  it("is true for a, e, i, o, and u", function() {
    isVowel('a').should.equal(true);
  });
});
```

You might argue that this is testing too much - I have five things here I'm testing (one for each vowel), but only one test. In my eyes, all of the logic is the same, so I'm comfortable only writing one test. This is an art, not a science, and you get to use some discretion. But if you're ever not sure, err on the side of writing too many tests, not too few.

Now, here's the code to make it pass:

scripts.js

``` prettyprint
function isVowel(letter) {
  return letter === 'a' || letter === 'e' || letter === 'i' || letter === 'o' || letter === 'u';
}
```

With this in place, I can refactor my Pig Latin code:

scripts.js

``` prettyprint
function englishToPigLatin(englishWord) {
  if (isVowel(englishWord.charAt(0))) {
    return englishWord + 'ay';
  } else {
    return englishWord.slice(1) + englishWord.charAt(0) + 'ay';
  }
}
```

Now, this is cleaner and easier to read, and I have my different logical components separated out.

The TDD process is often called the **red-green-refactor** cycle, as failing tests are often displayed in red text and passing tests in green. The refactor step is really important in creating understandable, maintainable code. One of the many great things about TDD is that it lets you refactor with confidence - since you have tests for all of your code, you'll know immediately if you accidentally break something in the process of refactoring.

Now, here's my finished web page to translate words into Pig Latin:

pig-latin.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <link href="css/styles.css" rel="stylesheet" type="text/css">
    <script src="js/jquery-1.10.2.js"></script>
    <script src="js/scripts.js"></script>
    <title>Pig Latin translator</title>
  </head>
  <body>
    <div class="container">
      <h1>Pig Latin translator</h1>

      <form id="translator">
        <label for="word">Enter an English word to translate:</label>
        <input id="word" type="text">

        <button type="submit" class="btn">Translate</button>
      </form>

      <div id="translation">
        <p>In Pig Latin, <span id="english"></span> is <span id="pig-latin"></span>.</p>
      </div>
    </div>
  </body>
</html>
```

styles.css

``` prettyprint
#translation {
  display: none;
}
```

scripts.js

``` prettyprint
function englishToPigLatin(englishWord) {
  if (isVowel(englishWord.charAt(0))) {
    return englishWord + 'ay';
  } else {
    return englishWord.slice(1) + englishWord.charAt(0) + 'ay';
  }
}

function isVowel(letter) {
  return letter === 'a' || letter === 'e' || letter === 'i' || letter === 'o' || letter === 'u';
}

$(function() {
  $("form#translator").submit(function() {
    var englishWord = $("input#word").val();
    var translatedWord = englishToPigLatin(englishWord);

    $("#english").append(englishWord);
    $("#pig-latin").append(translatedWord);

    $("#translation").show();
    return false;
  });
});
```

Before we finish this lesson, I want to summarize some of the reasons TDD is increasingly considered a best practice:

- Writing a single test at a time helps you to break your programs down into very small, easy-to-understand pieces, making it easier for you to write now, and easier for you or somebody else to understand and change later.
- Writing the test before the code forces you to develop an intuitive interface to your code that drives the implementation, rather than letting the implementation drive an interface that will likely turn out to be less than intuitive.
- Making sure the test fails before writing the code ensures that you are testing the right thing. If the test passes before you've written the code, then you've accidentally tested the wrong thing.
- A comprehensive test suite that tests every feature of your code will tell you immediately if you make a change that breaks something else.
- Once a test is passing, you can refactor your code with confidence, knowing that if you accidentally break something, a failing test will tell you.
- Knowing you can easily refactor lets you focus on solving the problem first, and then solving it elegantly after you have a better understanding through a working implementation.
- Tests form a documentation of the system, allowing a new developer to read them and quickly gain an understanding of the codebase.

## Cheat sheet

Coming soon!
