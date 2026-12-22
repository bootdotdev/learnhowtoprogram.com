The first thing we need to learn is how to make simple web pages using **HTML**, which stands for HyperText Markup Language. **HyperText** is a nerdy word for a link, a **markup language** is a language that lets you insert instructions within the text that you write, and HTML is the language web browsers translate into the web pages you see on your screen. Now, we're going to start writing our first HTML!

With `my-first-webpage.html` open in a text editor, let's start by typing the following code. Don't type the `my-first-webpage.html` bit at the top - that's just telling you what file the following code goes in.

my-first-webpage.html

``` prettyprint
<p>This is my first web page!</p>
<p>Isn't it nice?</p>
```

The `<p>` is called a **p tag**, and it means that everything that follows is a paragraph, until `</p>` is reached. The `</p>` is called a **closing tag** or **end tag**.

Now, if we open the file in a web browser (by double-clicking it), we have two paragraphs of text. We just wrote our first HTML code!

Now, let's add some more stuff to the page:

my-first-webpage.html

``` prettyprint
<h1>My first web page</h1>
<h2>Written with the guidance of Epicodus</h2>

<p>This is my first web page!</p>
<p>Isn't it nice?</p>
```

Here, we've added a main header (`<h1>`) and a subheader (`<h2>`). You can actually add up to six different levels of headers using `<h1>` through `<h6>`.

HTML ignores spaces and blank lines, which together are called **whitespace**. That's why the extra line between our headers and paragraphs doesn't do anything. We could take it out, or make it three spaces, and it would look exactly the same in the browser.

Let's add some elements to our page:

my-first-webpage.html

``` prettyprint
<h1>My first web page</h1>
<h2>Written with the guidance of Epicodus</h2>

<p>This is my first web page!</p>
<p>Isn't it nice?</p>

<p>Here are some things I'm going to learn about coding:</p>
<ul>
  <li>HTML</li>
  <li>CSS</li>
  <li>JavaScript</li>
  <li>And a lot more!</li>
</ul>
```

Here we've added an an **unordered list** (`<ul>`)with four **list items** (`<li>`). If we wanted to make an **ordered list** that uses numbers and letters instead of bullets, we would use an `<ol>` tag instead of a `<ul>`.

Notice how I've indented the `<li>`s within the `<ul>`s. This makes it much easier to read which tags are nested, and makes it easy to see where the closing tag goes when it's not on the same line. It's a good practice to indent using two spaces (tabs are often rendered as different widths, whereas spaces are standard). It's also a good idea to write your closing tag just after you write your opening tag, and then go back and fill in whatever comes in the middle. This way, you won't forget to close a tag after you've opened it.

We just have a couple last things to add to make this a valid HTML web page:

my-first-webpage.html

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <title>Hello world!</title>
  </head>
  <body>
    <h1>My first web page</h1>
    <h2>Written with the guidance of Epicodus</h2>

    <p>This is my first web page!</p>
    <p>Isn't it nice?</p>

    <p>Here are some things I'm going to learn about coding:</p>
    <ul>
      <li>HTML</li>
      <li>CSS</li>
      <li>JavaScript</li>
      <li>And a lot more!</li>
    </ul>
  </body>
</html>
```

The `<!DOCTYPE html>` tag tells the browser that this document contains HTML, and specifically that it contains the newest version of HTML, HTML5. (An example of a doctype for an older version of HTML is `<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">`.)

The `<head>` tag contains information about the page, which for now is just the `<title>` tag. And the `<title>` tag sets the title for the web page - if you look in your browser, you can see that the title of the window is now *Hello world!*.

Finally, the actual content of the page is now wrapped in a `<body>` tag.

Here's another example of a web page that I've saved as `favorite-things.html`. I've added a couple new things to the page; see if you can figure them out.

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
    <p>Here are some of my favorite people!</p>
    <ul>
      <li>My brother Christopher</li>
      <li>My mom and dad:
        <ul>
          <li>Steve</li>
          <li>Carol</li>
        </ul>
      </li>
      <li>My friend Jessica</li>
      <li>My friend Candy</li>
    </ul>

    <h3>Flavors of ice cream</h3>
    <p>These are my three favorites, in order:</p>
    <ol>
      <li>Pistachio</li>
      <li>Malted milk chocolate</li>
      <li>Black licorice (really!)</li>
    </ol>

    <p>Thanks for reading about me!</p>
  </body>
</html>
```

## Cheat sheet

# \<h1\>I am a main heading.\</h1\>

## \<h2\>I am a subheading.\</h2\>

###### \<h6\>I am the smallest heading.\</h6\>

\<p\>I am a paragraph.\</p\>

\<ul\>

- \<li\>This\</li\>
- \<li\>is an\</li\>
- \<li\>unordered list.\</li\>

\</ul\>

\<ol\>

1.  \<li\>This\</li\>
2.  \<li\>is an\</li\>
3.  \<li\>ordered list.\</li\>

\</ol\>

Valid HTML document:

``` prettyprint
<!DOCTYPE html>
<html>
  <head>
    <title>Example title</title>
  </head>
  <body>
    <h1>Example header</h1>

    <p>Page content</p>
  </body>
</html>
```

If the content inside a tag spans more than one line, indent everything within the tag two spaces in. Put the closing tag on the same indentation level as the opening tag.
