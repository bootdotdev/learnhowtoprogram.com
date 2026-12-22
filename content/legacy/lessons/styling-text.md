I'll be the first to admit it: the web pages we've made so far are pretty ugly. Let's learn our first **CSS**, which stands for **Cascading Style Sheets**. They're called *cascading* because often a single element on a webpage will have multiple sources that style it, and CSS resolves those differences to create the style you see on the screen. But we'll get into more of that later.

Side note: if trying to make something look pretty is your idea of an awful time, don't worry: this isn't a design course. We're going to learn enough about styling to get you to the point where you can apply styles that other people develop without having to do any design yourself. And if you love design and want to learn more, I'll point you in the right direction at the end of this section.

Let's get going and make a folder called `css` and create a new file in it called `styles.css`. The first thing we need to do is to tell our HTML document to use this file for its CSS:

favorite-things.html

``` prettyprint
<head>
  <link href="css/styles.css" rel="stylesheet" type="text/css">
  <title>Michael's favorite things</title>
</head>
```

I'm leaving out everything above and below the `<head>` tag for the sake of brevity.

In our `styles.css` file, let's add our first bit of CSS:

styles.css

``` prettyprint
h1 {
  color: blue;
}
```

Now, if we refresh the page, our header is blue!

What we just wrote is called a CSS **rule**. The `h1` part is called a **selector**, because it selects the HTML elements that the rule applies to. The `color` is called a **property**, and then `blue` is called a **value**.

Once again, notice the indentation: the property and value are indented two spaces, because they are inside the selector.

Let's add some more rules:

styles.css

``` prettyprint
h1 {
  color: blue;
  text-align: center;
}

h2 {
  font-style: italic;
  text-align: center;
}

p {
  font-family: sans-serif;
}

ul {
  font-size: 20px;
  line-height: 30px;
}
```

This should be mostly self-explanatory, but here are a couple notes.

`px` is short for **pixels**, which are a unit of measurement.

*Sans Serif* is a kind of font.

Named colors, like the `blue` we used for our `h1`, aren't used very commonly. Instead, it's more typical to use a three- or six-digit *hexadecimal code* like this:

``` prettyprint
h1 {
  color: #00f;
}
```

or like this:

``` prettyprint
h1 {
  color: #0000ff;
}
```

Both of these are equivalent to the named color `blue`. If you use a graphics program, it usually can tell you the hex code for the colors you're using. There are also a lot of online tools for picking colors and getting their hex codes.

Finally, you might be wondering why we made our `<h2>`s italic in CSS instead of just adding the `<em>`. The reason is two-fold. First, we can modify the `<em>` tag just like any other HTML tag. Remember, `<em>` stands for *emphasize*, and at some point, we might decide that things that need emphasis should be bolded in addition to being italicized, which we might not want for our `<h2>`s. Second, one of the great advantages of CSS is that it makes it easy to change styles in many places at once. Let's say we use an `<em>` tag inside our `<h2>`s to make them italic. If we later change our mind and want them to be bold, we have to remove all of the `<em>` tags and replace them with `<strong>` tags. By using CSS instead, we only have to change the one CSS rule, and every single `<h2>` on every single web page that uses this CSS file will be updated.

My apologies for the long lecture, but this last point is really important. Building web sites is fundamentally different from building physical things. When you finishing building a bridge, you're more or less done: there's not much you can change besides a coat of paint. But when you finish building a website, you've only just begun. There *will* be additions, deletions, changes, redesigns, and a whole lot more. CSS gives us some powerful tools to make it easier to change what we've built. If you remember nothing else, remember this: *good code is code that is easy to change.*

To see the beauty of using CSS, check out [CSS Zen Garden](http://csszengarden.com/). On the right side of the page, clicking one of the links will apply a different stylesheet to the same HTML. The page is totally transformed - no changes to the HTML needed. Your goal in writing CSS should be to allow to Zen Garden-style changes to your styles.

If you're following along and your CSS file isn't actually adding styles to your web page, here's your first lesson in debugging. To keep things concise, I'll only give instructions for [Google Chrome](https://www.google.com/chrome/browser/). If you aren't using Chrome, I'd suggest you download and install it now. In Chrome, click on the menu button (it looks like ☰ and is on the right side of the address bar), go to the *Tools* menu, and click *JavaScript Console*. (As a shortcut, you can also press *Cmd + Alt + J*.) We're not actually using JavaScript (yet!), but this is where all errors in your web page are logged. If you see something that looks like *Failed to load resource file:///Users/michael/epicodus/css/styles.css*, Chrome is telling you that it you told it to look for your CSS file at *Users/michael/epicodus/css/styles.css*, but that the file wasn't there. In other words, you either gave the wrong path to the file, or you put the file in the wrong place.

And since we're talking about putting files in the right place, one easy way to make sure you're working on the right files is to open your project folder in Sublime. Just drag the folder from Finder onto the Sublime icon, and it will open the whole thing in Sublime.

## Cheat sheet

Link a stylesheet to your HTML document:

``` prettyprint
<head>
  <link href="path/to/my/stylesheet.css" rel="stylesheet" type="text/css">
</head>
```

Example CSS rule:

``` prettyprint
h1 {
  text-align: center;
}
```

In this example, `h1` is the **selector**, `text-align` is the **property**, and `center` is the **value**.

Common CSS text rules:

``` prettyprint
h1 {
  color: #0000ff;
  text-align: center;
  font-style: italic;
  font-weight: bold;
  font-family: sans-serif;
  font-size: 20px;
  line-height: 30px;
}
```

Use the JavaScript console (*Cmd + Alt + J*) to debug when your CSS isn't linked correctly.
