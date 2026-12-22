All of the tags we learned about in the previous lesson are (at least by default) **block** elements, which means that each element is displayed on a new line. I'm going to modify our first webpage to include an **inline** element:

my-first-webpage.html

``` prettyprint
<p>This is my <strong>first web page</strong>!</p>
```

The `<strong>` tag indicates that something is important. By default, it will make the text inside it bold (although we'll learn how to customize this soon). If we want to *emphasize* something, we'll use the `<em>` tag, which by default will italicize it:

my-first-webpage.html

``` prettyprint
<h2>Written with the guidance of <em>Epicodus</em></h2>
```

Now, let's learn about perhaps the most important HTML tag of them all:

my-first-webpage.html

``` prettyprint
<p>Check out <a href="http://www.epicodus.com/">Epicodus</a>. It's a great school for learning web programming!</p>
```

The `<a>` (for *anchor*) creates a link, and the `href` (for *hypertext reference*) attribute tells where the link should go to.

In the previous lesson, we made two files: *my-first-webpage.html* and *favorite-things.html*. They should be saved in the same folder. Here's how we can link from one to another:

my-first-webpage.html

``` prettyprint
<p>Here is a link to my <a href="favorite-things.html">favorite things</a>.</p>
```

Instead of supplying a full path the address, we've provided a **relative path**. If a link doesn't start with `http://` (or `https://`, or a few other specific protocols you may come across), your web browser will look in the same folder for the file you're linking to.

This brings up a pitfall you should be careful to avoid: if you write a link like `<a href="www.epicodus.com">link</a>`, it will look for a file in the current directory called `www.epicodus.com`. So if you're linking to another website, don't forget to put `http://` in front!

Finally, let's make our webpage a bit prettier and include an image. Save an image in the same folder as your HTML files and then include it like this:

my-first-webpage.html

``` prettyprint
<img src="kitten.png" alt="A photo of a cute kitten.">
```

The `<img>` tag is different from the other tags we've used in that it is **self-closing**: you don't need a closing tag. Also notice the `alt` attribute, which the browser displays if it can't render the image. This attribute is optional, but it's a really good idea to include it, so that blind people using software that reads web pages to them can know what the image is.

Typically, webpages will store their images in a separate folder from their HTML. Let's create a folder called `img` and put the image file in there. Now, we need to update our code to tell the browser where to find the image:

my-first-webpage.html

``` prettyprint
<img src="img/kitten.png" alt="A photo of a cute kitten.">
```

`img/kitten.png` tells the browser to look in the `img` folder in the current directory and then look for the `kitten.png` file.

Let's update the page of favorite things to include some of the concepts we just learned about:

favorite-things.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <title>Michael's favorite things</title>
  </head>
  <body>
    <h1>My favorite things</h1>
    <h2>These are a few of my favorite things.</h2>

    <h3>People</h3>
    <p>Here are some of my favorite <em>people</em>!</p>
    <ul>
      <li>
        <a href="http://www.example.com/christopher.html">
          My brother <strong>Christopher</strong>
          <img src="img/christopher.png" alt="A photo of Christopher.">
        </a>
      </li>
      <li>
        My mom and dad:
        <ul>
          <li>
            <a href="http://www.example.com/steve.html">
              <strong>Steve</strong>
              <img src="img/steve.png" alt="A photo of Steve.">
            </a>
          </li>
          <li>
            <a href="http://www.example.com/carol.html">
              <strong>Carol</strong>
              <img src="img/carol.png" alt="A photo of Carol.">
            </a>
          </li>
        </ul>
      </li>
      <li>
        <a href="http://www.example.com/jessica.html">
          My friend <strong>Jessica</strong>
          <img src="img/jessica.png" alt="A photo of Jessica.">
        </a>
      </li>
      <li>
        <a href="http://www.example.com/candy.html">
          My friend <strong>Candy</strong>
          <img src="img/candy.png" alt="A photo of Candy.">
        </a>
      </li>
    </ul>

    <p>Thanks for reading about me!</p>
  </body>
</html>
```

## Cheat sheet

\<strong\>**I am important and bold by default.**\</strong\>

\<em\>*I am emphasized and italic by default.*\</em\>

\<a href="http://www.epicodus.com"\>I link to www.epicodus.com.\</a\>

\<a href="another_file.html"\>I link to another file in the same folder as myself.\</a\>

\<a href="another*folder/another*file.html"\>I link to another file in a folder called another_folder.\</a\>

\<img src="img/ducky.png" alt="I'm an image tag for a file called ducky.png."\>
