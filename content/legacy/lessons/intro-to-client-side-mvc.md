As web applications have become more interactive, web developers have added increasingly complex JavaScript to their apps. To manage the complexity of keeping the DOM updated, event handlers properly bound, and adding cool functionality to their apps, many libraries and frameworks have sprung up in the family of **client-side MVCs**. Here are a couple web sites built with Ember.js, the client-side MVC we're going to learn at Epicodus:

- [NBC News](http://www.nbcnews.com/)
- [Discourse](http://discuss.emberjs.com/), which powers Ember.js's forums
- [Timbuk2's bag customizer](http://www.timbuk2.com/tb2/customizer)

To understand how client-side MVC works, let's go back to how traditional web site work:

The web browser (client) makes a request to the server. The server renders some HTML and returns it to the browser. The browser turns the HTML into DOM and displays it on the screen. When a new request is made, the process starts over.

Then, we started sprinkling AJAX into our apps:

Here, we sometimes have the old way of synchronously requesting a new HTML document and rendering it, but we sometimes have the new way of asynchronously making a request, receiving JavaScript, and updating the DOM on the already-loaded document.

Now, here's how a client-side MVC app works:

A program written in JavaScript runs on the user's web browser. It makes asynchronous requests to the web server through an API. When it receives a response (usually in JSON), it updates the DOM in place. There's no HTML files: the app builds the DOM out with JavaScript.

Well, almost no HTML. The first time the site is visited, the server returns an HTML document with an empty body and that loads the JavaScript app:

After the document loads with the empty body, the JavaScript app runs, builds out the page directly into the DOM, and then dynamically updates the DOM based on the user's clicks (and other events) and the server's responses.

When we talk about MVC on the client, the paradigm is a bit different that MVC on the server. Here's a comparison between the two, as Rails and Ember.js implement them:

|  | Rails | Ember |
|----|----|----|
| Models | Business logic; persistence to database | Some logic; persistence to server (or localStorage) |
| Templates | What's displayed | What's displayed |
| Controllers | Handle web requests; make info from model available to template | Handle actions from the template; make info from model available to template |
| Router | Map requests to controller actions | Load a model, controller, and template |

The models are pretty similar. On the server side, they contain all of the logic for your app by using objects to embody your app's state and behavior. On the client side, they are mainly used to maintain state, which helps create your application logic. They save their state to the server through API requests.

Templates are what we often call views in Rails. In both client- and server-side MVC, templates define what should be displayed to the user. (Beware, though: Ember has another concept called **views** that is totally different. We're not going to discuss Ember views yet, but don't let that trip you up if you're looking at other sources of information.)

In Rails, controllers handle web requests (such as authenticating, authorizing, and filtering parameters), tell a model to do some work, and then make the model available to the template. Ember is actually very similar: it handles events from the template (such as clicking on a button) and makes info from a model available to the template. Web requests (such as click links and submitting forms) in Rails are equivalent to events (such as clicking a button) in Ember.

The router is the biggest difference between MVC in Rails and Ember. In Rails, a route simply passes the web request to a controller action. In Ember, a route loads a model, controller, and template, all together.

There are a number of advantages to using a client-side MVC:

- Your user interface feels very snappy, because clicks (and keypresses and other events) are handled by the browser, often without needing to wait for a server response.
- Building complex interactive UIs becomes much easier, as the client-side MVC takes care of making sure that events are bound properly.
- After the initial page load, the amount of information sent between client and server is minimal: JSON responses from the server are much smaller than full web pages, which is especially useful on slower mobile connections.

There are also some important disadvantages:

- The initial page load is slower, because the entire user interface has to be downloaded all at once. This can be optimized to be fairly negligible, but will always be at least a little slower.
- Web crawlers have limited or no ability to run JavaScript, so your web pages may not show up in search engines. There are ways around this (generate HTML versions of each page), but they require some extra work.
- You'll have to duplicate some code between your client and server-side. Instead of just writing one model, you now need to write two: one in Ruby for your server-side app, one in JavaScript for your client-side app. This isn't a huge deal, but does add some development overhead.

Now that we've discussed the basic concepts of client-side MVC, let's move on to building an app with Ember!

## Cheat sheet

On the initial page load, an HTML document is loaded that contains an empty `<body>` and loads the JavaScript that contains the app.

The app builds out the DOM.

When the user interacts with the app, the app uses JavaScript to update the DOM without reloading the page.

The app makes asynchronous requests to the web server through an API.
