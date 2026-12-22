jQuery is constantly being updated, faster than I update this lesson. Feel free to use the latest version that starts with "1" (e.g., 1.10.2), but make sure your `<script>` tag links to the correct version (e.g. `src="js/jquery-1.10.2.js"` instead of `src="js/jquery-1.9.1.js"`).

In the videos, I used the shortcut of abbreviating `$(document).ready()` to `$()`. I've switched the text to the first, more explicit version in this and the following lessons after observing a lot of confusion from Epicodus students.

Now that we know a bit of JavaScript, let's learn jQuery, a JavaScript library that makes it easy to make web pages interactive. Let's start by learning how to pop up dialogue boxes when you click certain parts of the page.

First, we need to [download jQuery](http://jquery.com/download/). Choose the uncompressed, development version from the jQuery 1.x section (jQuery 2.x is faster and smaller, but it doesn't work on Internet Explorer 6, 7, or 8); if the file just opens in your browser, save it into your `js` folder. Let's also make a file called `scripts.js` to store our own JavaScript code, and then begin developing our page with this HTML:

html-help.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <title>HTML help</title>
  </head>
  <body>
    <div class="container">
      <h1>HTML help</h1>

      <p>This is a very special page. If you click somewhere, it will tell you what type of HTML element you clicked on.</p>

      <p>Look at this cute walrus!</p>
      <img src="img/walrus.jpg">
    </div>

    <script src="js/jquery-1.9.1.js"></script>
    <script src="js/scripts.js"></script>
  </body>
</html>
```

It's important that our own `scripts.js` file goes after jQuery, as it will rely on jQuery functionality that must be loaded first.

Okay, we're finally ready to use jQuery! Here's the code to type in `scripts.js`:

scripts.js

``` prettyprint
jQuery("h1").click(function() {
  alert("This is a header.");
});

jQuery("p").click(function() {
  alert("This is a paragraph.");
});

jQuery("img").click(function() {
  alert("This is an image.");
});
```

Before we actually talk about the JavaScript, I just want to point out the the `function()`s we're using here are just like the ones we practiced before. We haven't assigned them to variables, though, and we've split them onto multiple lines to be easier to read. Also, please notice the indentation! The `alert()`s are two spaces in, because they're inside the `function()`s.

If we load up the page and click on different parts, we'll get dialog boxes popping up and telling us what they are. Hooray! Now, let's look more closely at how this works.

Here we have a new function: the `jQuery()` function! One thing that the jQuery function does is to select HTML elements on the page, based on the argument you pass in to it. So the code `jQuery("p")` selects all of the paragraphs on the page.

After we select the elements, we use the `.click()` method to attach an **event handler** to them. The event handler "listens" to the elements and responds when they're clicked.

Next, we need to tell jQuery what to do when the user clicks that element. We pass in a function as an argument, and that function contains the `alert()` function. The reason why jQuery requires that we pass in a function that contains `alert()`, rather than just passing in `alert()` itself, is so that if we want, we can pass in more than one function. We could actually pop up two alerts, like this:

``` prettyprint
jQuery("h1").click(function() {
  alert("This is a header.");
  alert("I told you, THIS IS A HEADER!");
});
```

When you pass in a function as an argument to another function, the function being passed in is called a **callback**.

Phew! That's a lot of work just to make a few silly pop-ups. Fortunately, even though this might feel a bit overwhelming at first, most of the jQuery we'll write will look an awful lot like this, so you'll get the hang of it pretty quickly.

Let's do a couple things to clean up our code. First, it feels a bit wrong to put our `<script>` tags in the document body, where the content of the page lives. Let's move them up into the `<head>`, which is where we put information about the page that isn't displayed:

html-help.html

``` prettyprint
<head>
  <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
  <script src="js/jquery-1.9.1.js"></script>
  <script src="js/scripts.js"></script>
  <title>HTML help</title>
</head>
```

Oh dear. Now, if we reload the page in our browser, nothing happens when we click anything. Let's review our JavaScript to see why this broke it. Remember that I said that `jQuery('p')` will look for all of the `<p>` tags on the page? The web browser loads your page from the top of your HTML document to the bottom. So when we put our JavaScript in the `<head>`, rather than at the end of the document, there are no `<p>` tags yet, and so there's nothing for `.click()` to attach to. What we need to do is tell our JavaScript not to run until the document has finished loading. Fortunately, jQuery provides an easy way to do this:

scripts.js

``` prettyprint
jQuery(document).ready(function() {
  jQuery("h1").click(function() {
    alert("This is a header.");
  });

  jQuery("p").click(function() {
    alert("This is a paragraph.");
  });

  jQuery("img").click(function() {
    alert("This is an image.");
  });
});
```

Here, we tell jQuery to look at the HTML document, and then we call the `.ready()` method on it. When the document has finished loading, jQuery will run the callback function that is passed into `.ready()`. And that function will run our code. Generally, it's a good idea to wrap your JavaScript in a function passed to `.ready()`, so that it's executed after the page loads and you don't run into the problem we just had.

Check out our page - it works again.

There's a handy shortcut that most JavaScript developers use: instead of writing `jQuery()` all of the time, we can simply use `$()`:

scripts.js

``` prettyprint
$(document).ready(function() {
  $("h1").click(function() {
    alert("This is a header.");
  });

  $("p").click(function() {
    alert("This is a paragraph.");
  });

  $("img").click(function() {
    alert("This is an image.");
  });
});
```

This isn't really necessary, but it saves us a little bit of repetitive typing, and is how most people write the jQuery function.

Here's one final trick I want to show you. If something on your page isn't working right, you can check in Chrome to make sure that you've attached the event listener correctly. Right-click the element you want to check, go to *Inspect Element*, and then, in the upper right corner of the box on the bottom, click *Event Listeners*. If you've attached the listener correctly, you should see it listed there.

## Cheat sheet

[Download jQuery here.](http://jquery.com/download/)

Link it before your scripts that use it:

``` prettyprint
<head>
  <script src="js/jquery-1.9.1.js"></script>
  <script src="js/scripts.js"></script>
</head>
```

A **callback** is a function passed as an argument to another function.

Select a tag and bind an event handler to it:

``` prettyprint
$("h1").click(function() {
  alert("This is a header.");
});
```

Wrap all your jQuery code in callback passed to `$(document).ready()` so that it is run after the page loads:

``` prettyprint
$(document).ready(function() {
  $("h1").click(function() {
    alert("This is a header.");
  });
});
```

To check if an event handler is attached properly, right-click the element you want to check, *Inspect Element*, and click *Event Listeners*.
