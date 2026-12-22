Make sure your Rails app has:

app/controllers/application_controller.rb

``` prettyprint
class ApplicationController < ActionController::Base
  protect_from_forgery with: :null_session
end
```

See the *Building an API with Rails* lesson for more details.

From our last lesson, we know that Ember apps are used in conjunction with a RESTful API backend. It just so happens that our Wikipages app has a RESTful API! To convert it to an Ember app, we can simply remove all of the HTML responses, as well as the `new` and `edit` actions from our controller and routes, and delete the `app/views/contacts` folder. We also need to change `params.require` to `params.fetch` (if you submit an empty form, Ember omits the parameters rather than passing empty strings; `params.require` will raise an exception if no nested parameters are found, whereas `params.fetch` won't):

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all
    render :json => @contacts
  end

  def create
    @contact = Contact.new(contact_params)

    if @contact.save
      render :json => @contact, :status => 201
    else
      render :json => @contact.errors, :status => 422
    end
  end

  def show
    @contact = Contact.find(params[:id])
    render :json => @contact
  end

  def update
    @contact = Contact.find(params[:id])
    if @contact.update(contact_params)
      head :no_content
    else
      render :json => @contact.errors, :status => 422
    end
  end

  def destroy
    @contact = Contact.find(params[:id])
    @contact.destroy
    head :no_content
  end

private

  def contact_params
    params.fetch(:contact).permit(:name, :email, :phone)
  end
end
```

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts, :except => [:new, :edit]
end
```

Also, we need to make sure we're using ActiveModel::Serializers. Here's a serializer for our contacts:

app/serializers/contact_serializer.rb

``` prettyprint
class ContactSerializer < ActiveModel::Serializer
  attributes :id, :name, :phone, :email
end
```

Now, we have a pure JSON API served up from our Rails app. But remember, on our first page load, we need to server up an HTML document with an empty body that loads the Ember app. Basically, we want to serve up our layout file with nothing in it. We could make another controller with a empty view, so that just the layout gets rendered, but here's a trick I like to use. Create a root route like this:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  root :to => 'application#index'
  resources :contacts, :except => [:new, :edit]
end
```

Then, move your `app/views/layouts/application.html.erb` to `app/views/application/index.html.erb`, and delete your `layouts` folder. While we're working with this file, let's remove `"data-turbolinks-track" => true` from the `stylesheet_link_tag` and `javascript_include_tag`. Let's also take out Turbolinks from our `Gemfile` and `application.js`. And we might as well remove `jquery_ujs` from `application.js` as well (it's responsible for Rails' JavaScript-y things like turning links into delete requests or confirming before a link is followed).

When we visit *localhost:3000*, our app now serves up a page with an empty `<body>` - just what we need for Ember to build the DOM into.

Now, let's install Ember:

Gemfile

``` prettyprint
gem 'ember-rails'
gem 'ember-data-source', '~> 1.0.0.beta.7'
```

Let's bundle and then run `rails g ember:bootstrap -g --javascript-engine js`. (`--javascript-engine js` tells it to use JavaScript, not CoffeeScript.) Now, we'll have a bunch of files and folders in our `app/assets/javascripts` folder in which to build our Ember app. Let's start by looking at `application.js`. There's a line that looks like:

``` prettyprint
Wikipages = Ember.Application.create();
```

This creates our Ember application when the JavaScript is run, which will occur after our homepage is loaded. If we refresh the browser and open the JavaScript console, we see some log messages from Ember. Our app has already booted!

The first thing we need to do is configure our `contact` model, so that our Ember app can communicate with the server about contacts. In the `models` folder, we'll create a file called `contact.js` and type:

models/contact.js

``` prettyprint
Wikipages.Contact = DS.Model.extend({
  name: DS.attr(),
  phone: DS.attr(),
  email: DS.attr()
});
```

The `Wikipages` at the beginning is just our app. We're adding a property to that object called `Contact` whose value is equal to the rest of the stuff in the file. `DS` is short for *data store*, and is the way of creating models with Ember Data, which is Ember's tool for querying and persisting data. We pass an object to `DS.Model.extend()` that contains properties for each of the attributes of the model; the values of those properties are special `DS.attr()` objects provided by Ember Data. Let's refresh the web browser and make sure there aren't any errors in the JavaScript console before continuing.

There are a couple things we need to change that are out of date in the `ember-rails` gem. In `store.js`, we need to change `adapter: '_ams'` to `adapter: '-active-model'`. We can simply delete the `wikipages.js` file, as `application.js` has all of the same functionality. Then in `application.js`, we need to delete `//= require wikipages`, and move `//= require_tree .` up just below `//= require_self`. Now, we're ready to go!

We'll begin our first Ember feature by listing out all the contacts in Wikipages. In Ember, the URL drives the state of the application. Remember, the router is responsible for taking a URL and loading the appropriate route, which loads a model, controller, and template. We define URLs in our `router.js` file. Here's one to start:

router.js

``` prettyprint
Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' });
});
```

The URL this defines behavior for is `/` - our root URL. We've named the resources `contacts`, so automatically, the `contacts` route, controller, and templates are loaded.

We'll start with the template, and make a file in the `templates` folder called `contacts.handlebars`:

templates/contacts.handlebars

``` prettyprint
<h1>Wikipages</h1>
```

If we refresh our browser, we can now see our spiffy new Ember app! So far so good. It would be nice to actually list the contacts out on this page, though. To do that, we need to get some data from a model. But how do we know what model to load? The way to do that is with a *route*. To be clear, the job of the *router* is to define URLs; the most common job of the *route* is to provide a model. We'll create a file in `routes` called `contacts_route.js`:

routes/contacts_route.js

``` prettyprint
Wikipages.ContactsRoute = Ember.Route.extend({
  model: function() {
    return this.store.find('contact');
  }
});
```

Here, running `this.store.find('contact')` will query for all of the contacts.

Next, let's incorporate the data into our template:

templates/contacts.handlebars

``` prettyprint
<h1>Wikipages</h1>

<ul>
{{#each contact in controller}}
  <li>{{contact.name}}</li>
{{/each}}
</ul>
```

Our templates are written in Handlebars, which gets its name from the curly braces it uses to denote logic - supposedly, they look like a sideways handlebar mustache. Handlebars is similar to ERB, but instead of using Ruby to write our logic, it uses it's own special syntax.

Let's check out our server logs when we hit the homepage of our app:

``` prettyprint
Started GET "/" for 127.0.0.1 at 2014-04-18 02:29:17 -0700
Processing by ApplicationController#index as HTML
  Rendered application/index.html.erb (3.6ms)
Completed 200 OK in 6ms (Views: 5.2ms | ActiveRecord: 0.0ms)

Started GET "/contacts" for 127.0.0.1 at 2014-04-18 02:29:17 -0700
Processing by ContactsController#index as JSON
  Contact Load (0.4ms)  SELECT "contacts".* FROM "contacts"
Completed 200 OK in 74ms (Views: 64.9ms | ActiveRecord: 2.3ms)
```

Notice that two requests were made. First, `GET "/"`, which loaded the HTML page with the empty body and our JavaScript. That page ran our JavaScript, which loaded our Ember app. Then, the Ember app requested `GET "/contacts"` as JSON, which interacted with our JSON API.

Okay, that was probably all a bit complicated. Let's make some more pages in our app, and you'll start to get the hang of it. Again, we'll start out with a route:

router.js

``` prettyprint
Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' });
  this.resource('contact', { path: '/contacts/:id' });
});
```

This time, we've added a *dynamic segment* with the `:id` bit on the end. You can probably guess what this does based on your experience with Rails.

Now, we'll load a model:

routes/contact_route.js

``` prettyprint
Wikipages.ContactRoute = Ember.Route.extend({
  model: function(params) {
    return this.store.find('contact', params.id);
  }
});
```

Notice the name of our model: `ContactRoute`, singular *contact* to match the resource we defined in our router.

This time, we look up a particular contact based on the ID in the path.

Now, let's create a template:

templates/contact.handlebars

``` prettyprint
<h1>{{name}}</h1>

<p>Email: {{email}}</p>
<p>Phone: {{phone}}</p>
```

Not to harp too much on this, but again, the template name `contact` matches the route, so it's automatically loaded. From the template, we can call properties on the loaded model by simply putting the property name in double curly braces in our template.

Finally, let's link to our newly-built page from our `contacts` template:

templates/contacts.handlebars

``` prettyprint
<ul>
{{#each contact in controller}}
  <li>{{#link-to 'contact' contact}}{{contact.name}}{{/link-to}}</li>
{{/each}}
</ul>
```

The `link-to` helper takes two arguments: the name of the route to link to (`'contact'`), and since there is a dynamic segment, the object whose ID it should pull out for the dynamic part. In the middle, we still have our contact name, which is what will show up on the page, and then the `link-to` helper is closed.

When we refresh our homepage, now all of our contacts have links! If we click one, it brings us to the page for that particular contact. We can add a link back to the homepage to the bottom of this template:

templates/contact.handlebars

``` prettyprint
<p>{{#link-to 'contacts'}}Return to homepage{{/link-to}}</p>
```

Here, there's no dynamic segment, so we just pass the route name as an argument to `link-to`.

Have you noticed that the URLs look a little funny in the address bar? For example, *http://localhost:3000/#/contacts/1* - there's a weird `#/` stuck in there. That's because the server ignores everything after a `#` in a URL. So we we load *http://localhost:3000/#/contacts/1*, the server simply loads *http://localhost:3000/*, Ember takes everything after the `#/` and uses it to figure out its path. If we took the `#/` out and visited *http://localhost:3000/contacts/1*, the server will load up `/contacts/1`, which now only returns JSON, and that's definitely not what we want our users to see.

Let's move on and add the ability to create a new contact. We'll start with the router:

router.js

``` prettyprint
Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' });
  this.resource('new_contact', { path: '/contacts/new' });
  this.resource('contact', { path: '/contacts/:id' });
});
```

We'll create a route:

routes/new_contact_route.js

``` prettyprint
Wikipages.NewContactRoute = Ember.Route.extend({
  model: function() {
    return this.store.createRecord('contact');
  }
});
```

Here, we're creating a new `contact` to work with.

Let's add a link to our homepage so that we can get to this page easily:

``` prettyprint
{{#link-to 'new_contact'}}New contact{{/link-to}}
```

Now, our template:

templates/new_contact.handlebars

``` prettyprint
<h1>New contact</h1>

<form>
  <div class="form-group">
    <label for="name">Name</label>
    {{input type="text" id="name" class="form-control" value=name}}
  </div>
  <div class="form-group">
    <label for="email">Email</label>
    {{input type="text" id="email" class="form-control" value=email}}
  </div>
  <div class="form-group">
    <label for="phone">Phone</label>
    {{input type="text" id="phone" class="form-control" value=phone}}
  </div>

  <button {{action createContact}} class="btn btn-default">Create contact</button>
</form>
```

This looks almost like HTML, except for the curly braces around the `input`s and the `value=` attributes in them. What's happening here is that Handlebars is binding the data in the input field to the attributes on the model we have loaded. When we type something into an input field, it automatically adds it to the model. To see that in action, we can add to the bottom of our template:

``` prettyprint
<p>{{name}}</p>
<p>{{email}}</p>
<p>{{phone}}</p>
```

Now, when we type in the input fields, we can watch as the data is automatically updated in the model, and the other parts of the template automatically update as the model changes. This is called **two-way binding**, and it's pretty awesome that Ember gives it to us for free, with no work on our part.

We're finally ready to make a controller. We need something to handle the `createContact` action we attached to our submit button, and that's the job of a controller. We'll give the controller the same name as our template and route so that it's loaded automatically:

controllers/new_contact_controller.js

``` prettyprint
Wikipages.NewContactController = Ember.ObjectController.extend({
  actions: {
    createContact: function() {
      var model = this.get('model');
      model.save();
    }
  }
});
```

Whenever a controller represents a single object for the model, we use `ObjectController`. When you have a page where an array of objects is represented, you should use `ArrayController`.

Now, if we click the *Create contact* button, in our server logs we can see:

``` prettyprint
Started POST "/contacts" for 127.0.0.1 at 2014-04-18 03:07:15 -0700
Processing by ContactsController#create as JSON
  Parameters: {"contact"=>{"name"=>"billy joel", "phone"=>"1-800-piano-man", "email"=>"[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
"}}
   (0.2ms)  BEGIN
  SQL (0.6ms)  INSERT INTO "contacts" ("email", "name", "phone") VALUES ($1, $2, $3) RETURNING "id"  [["email", "[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
"], ["name", "billy joel"], ["phone", "1-800-piano-man"]]
   (1.1ms)  COMMIT
Completed 201 Created in 7ms (Views: 0.9ms | ActiveRecord: 1.9ms)
```

Nice! We should probably take the user to a new page after saving, though. Let's take them to the page showing the contact after it's created:

controllers/new_contact_controller.js

``` prettyprint
Wikipages.NewContactController = Ember.ObjectController.extend({
  actions: {
    createContact: function() {
      var model = this.get('model');
      model.save();
      this.transitionToRoute('contact', model);
    }
  }
});
```

`transitionToRoute` is pretty straightforward: it takes the name of the route as the first argument, and if there's a dynamic segment, the associated model as the second argument. But when we submit a form, check out the URL we're taken to: *http://localhost:3000/#/contacts/null*. That `null` business is no good. What's happened is that Ember makes the request to save the model to the server asynchronously. `model.save()` starts to run, but requests to the server take much longer than just running JavaScript. That request hasn't been fulfilled by the time `this.transitionToRoute('contact', model);` gets run, and since the new contact hasn't been saved, it doesn't have an ID, and so `null` shows up in the URL. What we want to do is wait until it finishes saving, and then transition to the next page. Here's how:

controllers/new_contact_controller.js

``` prettyprint
Wikipages.NewContactController = Ember.ObjectController.extend({
  actions: {
    createContact: function() {
      var model = this.get('model');
      var controller = this;

      model.save()
      .then(function() {
        controller.transitionToRoute('contact', model);
      });
    }
  }
});
```

`save()` returns what's called a **promise**. A promise represents the eventual result of an asynchronous operation. Any promise can have the `.then` method called on it, which will execute a callback function once the promise has been fulfilled. In this case, being fulfilled means that the server returns a response from the request.

Since we end up in a callback function, `this` changes reference, which is why we have to set it to the `controller` variable outside the promise, so that `transitionToRoute` can be called on it.

And now, our URL isn't broken.

The last thing we need to do on this page is take care of errors. If the contact doesn't have a name, the server will return the errors, which we want to then display for the user. Here's the easiest way to go about that. First, we need to catch the error in the controller:

controllers/new_contact_controller.js

``` prettyprint
Wikipages.NewContactController = Ember.ObjectController.extend({
  actions: {
    createContact: function() {
      var model = this.get('model');
      var controller = this;

      model.save()
      .then(function() {
        controller.transitionToRoute('contact', model);
      })
      .catch(function() {
        alert("Please fix the problems noted in red.")
      });
    }
  }
});
```

Then, we need to show them on the page:

templates/new_contact.handlebars

``` prettyprint
<h1>New contact</h1>

<form>
  <div class="form-group">
    <label for="name">Name</label>
    {{#each error in errors.name}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="name" class="form-control" value=name}}
  </div>
  <div class="form-group">
    <label for="email">Email</label>
    {{#each error in errors.email}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="email" class="form-control" value=email}}
  </div>
  <div class="form-group">
    <label for="phone">Phone</label>
    {{#each error in errors.phone}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="phone" class="form-control" value=phone}}
  </div>

  <button {{action createContact}} class="btn btn-default">Create contact</button>
</form>
```

There's one change we need to make in our Rails controller - Ember wants the errors nested within an `errors` key like this:

app/controllers/contacts_controller.rb

``` prettyprint
...
      render :json => {:errors => @contact.errors}, :status => 422
...
```

While we're at it, we should change our `update` action as well.

Now, the errors display on the page.

Okay, we're getting close to finishing the CRUD/L functionality. Let's work on editing. The router:

router.js

``` prettyprint
Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' });
  this.resource('new_contact', { path: '/contacts/new' });
  this.resource('contact', { path: '/contacts/:id' });
  this.resource('edit_contact', { path: '/contacts/:id/edit' });
});
```

The route:

routes/edit_contact_route.js

``` prettyprint
Wikipages.EditContactRoute = Ember.Route.extend({
  model: function(params) {
    return this.store.find('contact', params.id)
  }
});
```

A link to the soon-to-exist page:

contact.handlebars

``` prettyprint
...
<p>{{#link-to 'edit_contact' this}}Edit{{/link-to}}</p>
...
```

Notice that the object we pass in for the dynamic segment is `this`, which just refers to the model associated with the current route.

Now, a template:

templates/edit_contact.handlebars

``` prettyprint
<h1>Edit {{name}}</h1>

<form>
  <div class="form-group">
    <label for="name">Name</label>
    {{#each error in errors.name}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="name" class="form-control" value=name}}
  </div>
  <div class="form-group">
    <label for="email">Email</label>
    {{#each error in errors.email}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="email" class="form-control" value=email}}
  </div>
  <div class="form-group">
    <label for="phone">Phone</label>
    {{#each error in errors.phone}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="phone" class="form-control" value=phone}}
  </div>

  <button {{action updateContact}} class="btn btn-default">Update contact</button>
</form>
```

And the controller:

controllers/edit_contact_controller.js

``` prettyprint
Wikipages.EditContactController = Ember.ObjectController.extend({
  actions: {
    updateContact: function() {
      var model = this.get('model');
      var controller = this;

      model.save()
      .then(function() {
        controller.transitionToRoute('contact', model);
      })
      .catch(function() {
        alert("Please fix the problems noted on the form.")
      });
    }
  }
});
```

When we load up the page, if we edit the name, we can watch as it changes live on the page. Pretty neat! And sure enough, saving it works.

Lastly, we need a way to delete contacts. Let's add a button for it on our contacts list:

templates/contacts.handlebars

``` prettyprint
<h1>Wikipages</h1>

<ul>
{{#each contact in controller itemController='contact'}}
  <li>{{#link-to 'contact' contact}}{{name}}{{/link-to}}
      <button {{action deleteContact}} class="btn btn-danger btn-xs">Delete</button></li>
{{/each}}
</ul>

{{#link-to 'new_contact'}}New contact{{/link-to}}
```

We've also added `itemController='contact'`, which tells Ember which controller to use to handle actions on an element of the array model that backs this template.

Now, we'll create that `contact_controller` and add the action for it:

controllers/contact_controller.js

``` prettyprint
Wikipages.ContactController = Ember.ObjectController.extend({
  actions: {
    deleteContact: function() {
      if (confirm('Are you sure?')) {
        this.get('model').destroyRecord();
      }
    }
  }
});
```

Thanks to Ember's two-way binding, when we delete a record from the page, the page immediately remove the contact from the list, with no work needed on our part to make the page update.

There are a million more things we could do on this app, but I'll end with a simple but important feature. Before Ember, inserting a "new" form onto an "index" page with AJAX required a request to the server, some JavaScript to manipulate the DOM, rendering errors with AJAX, and removing the form from the DOM and adding the new record onto the page after successful creation. With Ember, this type of interaction is trivial to add. We start by nesting our `new_contact` route within `contacts`:

router.js

``` prettyprint
Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' }, function() {
    this.resource('new_contact', { path: '/contacts/new' });
  });
  this.resource('contact', { path: '/contacts/:id' });
  this.resource('edit_contact', { path: '/contacts/:id/edit' });
});
```

Then, we need to tell Ember where in the `contacts.handlebars` template to render the `new_contact.handlebars` template. We do this with `{{outlet}}`:

templates/contacts.handlebars

``` prettyprint
<h1>Wikipages</h1>

<div class="col-md-8">
  <ul>
  {{#each contact in controller itemController='contact'}}
    <li>{{#link-to 'contact' contact}}{{name}}{{/link-to}}
        <button {{action deleteContact}} class="btn btn-danger btn-xs">Delete</button></li>
  {{/each}}
  </ul>

  {{#link-to 'new_contact'}}New contact{{/link-to}}
</div>

<div class="col-md-4">
  {{outlet}}
</div>
```

And that's it. So simple!

It's good to understand that all of our templates are nested within the `application.handlebars` template implicitly. If we want some application-wide styling, we can create our own `application.handlebars` and in it put:

templates/application.handlebars

``` prettyprint
<div class="container">
  {{outlet}}
</div>
```

Now, everything in our app is wrapped in a `<div>` with class `container`.

## Cheat sheet

Ember model:

models/contact.js

``` prettyprint
Wikipages.Contact = DS.Model.extend({
  name: DS.attr(),
  phone: DS.attr(),
  email: DS.attr()
});
```

Ember router:

router.js

``` prettyprint
// For more information see: http://emberjs.com/guides/routing/

Wikipages.Router.map(function() {
  this.resource('contacts', { path: '/' }, function() {
    this.resource('new_contact', { path: '/contacts/new' });
  });

  this.resource('contact', { path: '/contacts/:id' });
  this.resource('edit_contact', { path: '/contacts/:id/edit' });
});
```

Ember route that returns all contacts:

routes/contacts_route.js

``` prettyprint
Wikipages.ContactsRoute = Ember.Route.extend({
  model: function() {
    return this.store.find('contact');
  }
});
```

Ember route that returns one contact:

routes/contact_route.js

``` prettyprint
Wikipages.ContactRoute = Ember.Route.extend({
  model: function(params) {
    return this.store.find('contact', params.id);
  }
});
```

Handlebars template:

templates/contacts.handlebars

``` prettyprint
<h1>Wikipages</h1>

<div class="col-md-8">
  <ul>
    {{#each contact in controller itemController='contact'}}
      <li>{{#link-to 'contact' contact}}{{contact.name}}{{/link-to}}
          <button {{action deleteContact}} class="btn btn-danger btn-xs">Delete</button>
      </li>
    {{/each}}
  </ul>
  <p>{{#link-to 'new_contact'}}New contact{{/link-to}}</p>
</div>

<div class="col-md-4">
  {{outlet}}
</div>
```

With form:

templates/new_contact.handlebars

``` prettyprint
<h1>New contact</h1>

<form>
  <div class="form-group">
    <label for="name">Name</label>
    {{#each error in errors.name}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="name" class="form-control" value=name}}
  </div>
  <div class="form-group">
    <label for="phone">Phone</label>
    {{#each error in errors.phone}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="phone" class="form-control" value=phone}}
  </div>
  <div class="form-group">
    <label for="email">Email</label>
    {{#each error in errors.email}}
      {{error.message}}
    {{/each}}
    {{input type="text" id="email" class="form-control" value=email}}
  </div>

  <button {{action createContact}} class="btn btn-default">Create contact</button>
</form>
```

Ember controller:

controllers/new_contact_controller.js

``` prettyprint
Wikipages.NewContactController = Ember.ObjectController.extend({
  actions: {
    createContact: function() {
      var model = this.get('model');
      var controller = this;

      model.save()
      .then(function() {
        controller.transitionToRoute('contacts');
      })
      .catch(function() {
        alert("Please fix the problems noted.");
      });
    }
  }
});
```
