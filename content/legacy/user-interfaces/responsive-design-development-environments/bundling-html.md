In the last lesson we set up our basic Webpack configurations. With this setup complete we can now discuss how we'll program Webpack to manage HTML, so we can finally render something in the browser!

## HTML Homepage

First off, we need a homepage! We'll create an *index.html* file directly within *src*, and add the following:

src/index.html

``` prettyprint
<html>
  <head>
  </head>
  <body>
    <div>Hello world!</div>
  </body>
</html>
```

But here's the deal, when we're ready to preview our homepage we shouldn't just plop this *index.html* file over to the browser like we did in Intro. Not when using Webpack. This just isn't how professionally-constructed projects work, so it's not what we'll do either.

Remember, that *dist* folder stands for "distribution" and refers to files that will be *distributed* to the browser. That means any HTML we want rendered must be included in *dist*.

Yet we also discussed that *src* is where our code resides, and that we're actually never supposed to touch *dist*. As discussed in the *Module Bundling with Webpack* lesson:

> *src* stands for "source", which refers to source code. **Source code** is the custom code *we* write...not code imported from dependencies, or code in the bundle file Webpack produces....
>
> ...**we never, ever edit code in *dist* directly.** This code is only ever altered by Webpack, *not* us. We only edit our project's source code in the *src* directory, then rely upon Webpack to turn our code from *src* into the bundle distributed in the browser in *dist*.
>
> **Never edit *dist*. Only edit *src*.**

We've got a conundrum: *index.html* must be available in *dist*, because that's the directory the browser will use to render our project. Yet editing code in *dist* is forbidden. We're only supposed to edit code in *src*.

So what do we do? Well, we create an *index.html* file in *src* we **are** allowed to edit, then configure Webpack to include it in our *dist* bundle! This ensures we only edit code we're allowed to, yet the code is also available for the browser in *dist*. Problem solved!

## Installing and Configuring a Webpack Plugin

To configure Webpack to bundle HTML we'll use our first **plugin**, a dependency called HtmlWebpackPlugin. Remember, loaders offer functionality to files before Webpack bundles them, whereas plugins modify the entire bundle itself. Adding a copy of our HTML to the *dist* bundle requires we alter the bundle, which is why this tool is a plugin, not a loader.

### Install as a Dependency via npm

First let's install our new loader dependency via npm:

    $ npm install [email protected] --save-dev

Next we need to configure Webpack to use its functionality to help add our HTML to the bundle.

### Configure Webpack Plugin

We add another `require` statement to the top of our configuration file, to import functionality from the the plugin:

webpack.config.js

``` prettyprint
const path = require('path');
const HtmlWebpackPlugin = require('html-webpack-plugin');

module.exports = {
  ...
};
```

Next we add the new plugin to the `plugins` area created earlier:

webpack.config.js

``` prettyprint
const path = require('path');
const HtmlWebpackPlugin = require('html-webpack-plugin');

module.exports = {

  entry: './src/index.js',
  output: {
    filename: 'main.js',
    path: path.resolve(__dirname, 'dist')
  },

  module: {
    rules: [
      // configurations for loaders will go here!
    ]
  },

  plugins: [

    new HtmlWebpackPlugin({
      inject: 'body',
      template: './src/index.html',
      filename: 'index.html'
    })

  ]

};
```

The entry in our `plugins` array is new. Let's explore it carefully:

- We first create a `new` instance of the `HtmlWebpackPlugin` object for Webpack to use for bundling HTML.

- The `HtmlWebpackPlugin` constructor takes an object literal argument. Its syntax looks funky, but it's just a different way to instantiate an object. Remember creating JavaScript objects in this format in Intro?: `new ExampleObject(argument, argument, argument);`? We're doing something similar here, except this constructor takes an object literal of key-value pairs as the argument. In modern JavaScript it's common to add line breaks after each key-value pair of an object literal, as seen here. But a more 'traditional' way of writing this code would be: `new HtmlWebpackPlugin({inject: false, hash: true, template: './src/index.html', filename: 'index.html'})`. (That looks more like code we've written in the past, huh?)

- Our new `HtmlWebpackPlugin` is instantiated with three key-value pair arguments:

  - `inject: body` tells Webpack to insert `<script>` tags linking to our *main.js* code bundle into our HTML automatically. The `'body'` value specifies they should be inserted after `<body>` tags.
  - `template: './src/index.html'` points Webpack to the HTML source code we're requesting it bundle into our *dist* directory.
  - `filename: 'index.html'` tells Webpack what to call the new version of our HTML in the *dist* directory. We simply keep calling it *index.html*.

(This loader accepts *tons* of other options too! You can check out the [*Usage* section of the HTMLWebpackPlugin documentation](https://github.com/jantimon/html-webpack-plugin#options) if you're curious; but we'll also explore more advanced implementations in JavaScript and React courses.)

### Creating Webpack Bundles

Now let's try it out! We'll delete the existing *dist* folder from our project (right-click and select *Delete* in Atom). Then run `$ npm run build` again. We should see something like this appear in our terminal:

    Hash: c0838a63a74e2fa53641
    Version: webpack 4.0.1
    Time: 341ms
    Built at: DATE TIME
         Asset       Size  Chunks             Chunk Names
       main.js   2.84 KiB    main  [emitted]  main
    index.html  135 bytes          [emitted]  
    Entrypoint main = main.js
    [./src/index.js] 29 bytes {main} [built]
    Child html-webpack-plugin for "index.html":
         1 asset
        Entrypoint undefined = index.html
        [./node_modules/html-webpack-plugin/lib/loader.js!./src/index.html] 282 bytes {0} [built]
        [./node_modules/webpack/buildin/global.js] (webpack)/buildin/global.js 509 bytes {0} [built]
        [./node_modules/webpack/buildin/module.js] (webpack)/buildin/module.js 519 bytes {0} [built]
            + 1 hidden module

We'll also see Webpack has re-created our *dist* directory. It now contains both our *main.js* bundle and an *index.html* file! If we pop open that new *dist/index.html* file, we should notice Webpack has even injected that `<script>` tag that links this HTML to our *index.js* bundle!

dist/index.html

``` prettyprint
<html>
  <head>
  </head>
  <body>
    <div>Hello world!</div>
  <script type="text/javascript" src="main.js"></script></body>
</html>
```

### Launching the Project

Now let's open our *dist/index.html* file in the browser. (Earlier we said plopping HTML files over to the browser isn't the 'professional' way to launch projects. That's true. We'll explore the preferred method in just a moment, right now we're simply confirming our HTML has been bundled correctly!)

We should see both the *Hello world!* text from our *index.html* in the browser, and the message logged from *src/index.js* in the console! This means Webpack has successfully bundled both our logic from *src/index.js* and HTML from *src/index.html* into the *dist* directory, even automatically linking them together for us.

And this is just the beginning of what Webpack can do! In the next lesson we'll configure our development environment to bundle CSS styles too!
