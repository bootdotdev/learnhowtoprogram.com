AJAX is pretty great for making your pages more responsive and interactive. But dealing with callbacks can be really unpleasant - you insert an element into the DOM, but then you have to make sure that you bind callbacks to it to give it its interactivity. And the more complicated your pages get, the messier your callbacks get. Plus, wouldn't it be nice if all of your pages could use AJAX without any extra work?

**Client-side MVC frameworks** aim to clean up your JavaScript code and let you add AJAX interactivity to your web pages with little extra work. The era of the client-side MVC is young, and there are an awful lot of frameworks out there. We're going to focus on Ember.js, which many developers appreciate for its convention-over-configuration approach.

Let's take a step back and review what happens when you request a page for a standard Rails to-do app:

1.  Your browser makes a request to the server for `/tasks`.
2.  The Rails router receives the request and calls the `TasksController#index` controller action.
3.  The controller fetches the tasks from the model with `Task.all`, and then renders the `tasks/index.html.erb` into HTML back to the browser.
4.  If you submit a form on that page to create a new task, the Rails router starts all over again from step 2.

In Ember, things work differently:

1.  When you visit a page on an Ember site, your browser receives an HTML document that is almost empty except for links to JavaScript files, including Ember and your Ember app.
2.  The Ember router sees that you visited `/tasks` and loads a corresponding model, controller, and template. This model, controller, and template have nothing to do with a Rails model, view, or template.
3.  Just like Rails creates HTML documents out of ERB files, Ember builds the DOM based on templates written in a language called **Handlebars**. Handlebars is a lot like ERB, in that it closely resembles HTML with a little bit of display logic build in. Handlebars templates are part of the **view** layer in the client-side MVC paradigm. For our to-do app, the template lists out all of the tasks, of which there are none yet.
4.  The Ember model makes a GET request to the server to fetch all of the tasks. If the server exposes its resources through a RESTful JSON API, Ember works automatically, with no configuration.
5.  When Ember receives a response from the server and the model updates to include all of the tasks, the template automatically updates to list all of the tasks out. That's one of the amazing things about Ember - when the model update, the templates update automatically.
6.  If you submit a form on the page to create a new task, the controller handles the the action. The page doesn't reload - the Ember model creates a new task, the list of tasks is automatically updated, and the model automatically makes a POST request to the server to create the task.

So, to sum up and compare:

| Vanilla Rails | Rails + Ember |
|----|----|
| The router determines which controller action to run. | The Rails router stays the same. The Ember router determines which Ember model, controller, and template to run. |
| Models are responsible for the business logic. | Ember models are responsible for making asynchonous requests to the Rails server for data. Rails models says the same. |
| Controllers asks a model to do work, and renders HTML or JavaScript back to the browser (or redirects to another page). | Ember controllers are responsible for the behavior of the page. Rails controllers ask the model to do work, and render JSON back to to the Ember app. |
| Rails templates are written in ERB and rendered server-side. | Ember templates are written in Handlebars and rendered into the DOM by the browser. The Rails view is the JSON that is returned to Ember. |
| When the user clicks a link or submits a form, the browser must wait for a response from the server. A new page is loaded, unless the app specifically provides AJAX functionality. | When the user clicks a link or submits a form, the page is immediately updated automatically. The model asynchronously makes a request to the server to update the data if necessary. |
