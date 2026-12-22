I recorded the video before Bootstrap 3 was released. I've updated the text but haven't had time to update the video. The changes are small, so don't worry too much about it.

Often, you'll work on a team where somebody else gives you some CSS and you have to apply the correct classes to your HTML to use it properly. It's also very common that you'll be given some CSS, but then need to make small tweaks to it, which is why I think it's so important for developers to understand at least the basics of CSS.

One common theme is [Bootstrap](http://getbootstrap.com/). Check out its homepage, which is of course, styled with Bootstrap itself. Here's a really powerful trick I want to show you for learning CSS and HTML. You can do this in almost any web browser, but I'll just give instruction for Chrome. Now, right-click anywhere on Bootstrap's homepage and click *Inspect Element*. A little window will pop open on the bottom of the screen that shows you the source code for the page, with the element you inspected selected. This window is called the *Chrome Developer Tools*, or **DevTools**. As a shortcut, you can open it with *Cmd + Alt + I*.

On the left side of the DevTools, you can select a different element, and expand or collapse all of the elements on the page to make it easier to see the layout. On the right side, the inspector shows you the CSS for the current element. One of the really cool things about this is that it shows you all of the different rules that have been applied to the current element, including those that have been overridden due to specificity or order. You can also uncheck a rule to disable it, or double-click a rule to edit it and see the change live. You can even add your own rules to see what they will do live.

Now, let's move on to using Bootstrap to style a page of our own. Download Bootstrap and then copy the `boostrap.css` file into the `css` folder of your project directory. We'll start with the following HTML:

bootstrap-playground.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <title>A bit of Boostrap</title>
  </head>
  <body>
    <h1>A bit of Bootstrap</h1>
    <h2>Let's see what Bootstrap can do for us</h2>

    <p>Bootstrap is pretty great, and we're going to explore why. Stay tuned for more excitement!</p>

    <p>Here's a paragraph. Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.</p>

    <p>Now, let's list some stuff out:</p>

    <ul>
      <li>Stuff</li>
      <li>More stuff</li>
      <li>Even more stuff</li>
    </ul>
  </body>
</html>
```

If we open this in our web browser, we can see that we already get some styling from Bootstrap. Try inspecting elements on this page to see what CSS rules are being applied.

Bootstrap's website looks much nicer than ours, so let's check out what classes they use and add them to our page. If we right click and inspect towards the top of any page, we can see that Bootstrap's pages are separated into three parts using `<header>`, `<main>`, and `<footer>` tags. Like `<div>`s, these tags don't do anything on their own, but represent logical grouping on the page. You can think of them just as `<div>`s with special names that can only be used once on a page. Within the `<header>` and `<main>`, there are `<div>`s with the class `container`; the `container` class is also applied to the `<footer>`. Let's keep our page simple and not bother with the `<header>`, `<main>`, and `<footer>` tags, but let's wrap the rest of the page in a `<div>` with the class `container`. Let's just add this container to our page and see how it looks:

bootstrap-playground.html

``` prettyprint
<body>
  <div class="container">
    <h1>A bit of Bootstrap</h1>
    <h2>Let's see what Bootstrap can do for us</h2>

    <p>Bootstrap is pretty great, and we're going to explore why. Stay tuned for more excitement!</p>

    <p>Here's a paragraph. Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.</p>

    <p>Now, let's list some stuff out:</p>

    <ul>
      <li>Stuff</li>
      <li>More stuff</li>
      <li>Even more stuff</li>
    </ul>
  </div>
</body>
```

Ah, that's much better.

Let's apply one more Bootstrap style. If you go to any page on the Bootstrap website other than the homepage and inspect the text right below the title of the main body text, you can see it's a paragraph with the class `lead`. Let's add that to our leading paragraph:

bootstrap-playground.html

``` prettyprint
<body>
  <div class="container">
    <h1>A bit of Bootstrap</h1>
    <h2>Let's see what Bootstrap can do for us</h2>

    <p class="lead">Bootstrap is pretty great, and we're going to explore why. Stay tuned for more excitement!</p>

    <p>Here's a paragraph. Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.</p>

    <p>Now, let's list some stuff out:</p>

    <ul>
      <li>Stuff</li>
      <li>More stuff</li>
      <li>Even more stuff</li>
    </ul>
  </div>
</body>
```

Doesn't that look nice?

The Bootstrap website actually documents how to use all of the styles it provides if you take the time to read through the docs, but I just wanted to show you how to figure out what class something is when it isn't well-documented, which you'll often run into. Also, there are many, many themes available online for free or to buy, and many people have built on Bootstrap to create themes of their own (search for *bootstrap themes* and you'll get a huge number of results). This site and the [Epicodus homepage](http://www.epicodus.com/) are both built with Bootstrap themes.

Often, you'll start with a theme like Bootstrap and then want to change some of its styles. You could go into Bootstrap's CSS and change them yourself, but this isn't a good idea. If a new version of Bootstrap is released that fixes some bugs, you would have to go and find all of the changes you made to your Bootstrap CSS file and port them over to the new file. Instead, it's a better idea to leave the original file untouched, and create your own stylesheet to override Bootstrap's default styles.

Here's an example of how I would override Bootstrap's styles to make the main headers bold:

bootstrap-playground.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <link href="css/bootstrap.css" rel="stylesheet" type="text/css">
    <link href="css/styles.css" rel="stylesheet" type="text/css">
    <title>A bit of Boostrap</title>
  </head>
  <body>
    <h1>A bit of Bootstrap</h1>
  </body>
</html>
```

styles.css

``` prettyprint
h1 {
  font-weight: bold;
}
```

Make sure that your stylesheet is linked after Bootstrap's so that it takes precedence.

## Cheat sheet

Right-click a page and click *Inspect Element* to see what styles are applied and to change or add styles live.

Use [Bootstrap](http://getbootstrap.com/) or another theme to get nice styling for your web pages with little work on your own.

If you want to change the style that a theme provides you, don't edit their CSS directly. Instead, add your own styles to a separate file and link it after the origin theme:

``` prettyprint
<link href="css/bootstrap.css" rel="stylesheet" type="text/css">
<link href="css/styles.css" rel="stylesheet" type="text/css">
```
