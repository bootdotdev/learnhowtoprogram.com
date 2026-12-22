The way we've been writing Rails apps isn't the way real Rails developers write Rails apps. Just like Active Record provides a huge amount of pre-built functionality so that you don't have to write the same methods every time, Rails provides a bunch of shortcuts and "magic methods" to make it faster and easier to build your apps.

## Routes

Let's start with the router. Every time you create a model that you want to provide RESTful actions for, your routes look pretty much the same:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  match('contacts', {:via => :get, :to => 'contacts#index'})
  match('contacts/new', {:via => :get, :to => 'contacts#new'})
  match('contacts', {:via => :post, :to => 'contacts#create'})
  match('contacts/:id', {:via => :get, :to => 'contacts#show'})
  match('contacts/:id/edit', {:via => :get, :to => 'contacts#edit'})
  match('contacts/:id', {:via => [:patch, :put], :to => 'contacts#update'})
  match('contacts/:id', {:via => :delete, :to => 'contacts#destroy'})
end
```

As long as your controller actions have the names `index`, `new`, `create`, `show`, `edit`, `update`, and `destroy`, Rails lets us DRY this up with the `resources` method:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts
end
```

Any time you want to get those seven RESTful routes, you can use the `resources` method instead. If there are any of them you don't need - for example, maybe your `index` template includes a form for creating a new contact, or maybe you don't have a `show` page - you can take them out like this:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts, :except => [:new, :show]
end
```

What about nested routes that look like this:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts

  match('contacts/:contact_id/phones/new', {:via => :get, :to => 'phones#new'})
  match('contacts/:contact_id/phones/', {:via => :post, :to => 'phones#create'})
  ...
end
```

Rails provides a shortcut for these, too:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts do
    resources :phones
  end
end
```

The `resources` method is convenient and encourages you to stick to RESTful routes, but it also obscures what routes your app has. Fortunately, Rails has a nice tool to list all of your application's routes: `$ rake routes`. The output looks like this:

``` prettyprint
            Prefix Verb   URI Pattern                                     Controller#Action
                   GET    /                                               contacts#index
    contact_phones GET    /contacts/:contact_id/phones(.:format)          phones#index
                   POST   /contacts/:contact_id/phones(.:format)          phones#create
 new_contact_phone GET    /contacts/:contact_id/phones/new(.:format)      phones#new
edit_contact_phone GET    /contacts/:contact_id/phones/:id/edit(.:format) phones#edit
     contact_phone GET    /contacts/:contact_id/phones/:id(.:format)      phones#show
                   PATCH  /contacts/:contact_id/phones/:id(.:format)      phones#update
                   PUT    /contacts/:contact_id/phones/:id(.:format)      phones#update
                   DELETE /contacts/:contact_id/phones/:id(.:format)      phones#destroy
          contacts GET    /contacts(.:format)                             contacts#index
                   POST   /contacts(.:format)                             contacts#create
      edit_contact GET    /contacts/:id/edit(.:format)                    contacts#edit
           contact GET    /contacts/:id(.:format)                         contacts#show
                   PATCH  /contacts/:id(.:format)                         contacts#update
                   PUT    /contacts/:id(.:format)                         contacts#update
                   DELETE /contacts/:id(.:format)                         contacts#destroy
```

Don't worry about the `Prefix` column yet. The rest of it, you can see, gives you a really nice table listing out the HTTP method, the path, and the corresponding controller action.

By the way, with nested routes, it's often convenient to have a resource that's both nested and not nested:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts do
    resources :phones, :only => [:new, :create]
  end

  resources :phones, :except => [:new, :create]
end
```

This is perfectly legitimate, and often very useful.

The last tool for the router is for your root route. You can change this:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  match('/', {:via => :get, :to => 'contacts#index'})
end
```

to this:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  root :to => 'contacts#index'
end
```

## Controllers

Have you noticed how we often name the template that a controller action renders with the same name as the action? For example:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all
    render('contacts/index.html.erb')
  end

  def new
    @contact = Contact.new
    render('contacts/new.html.erb')
  end
end
```

The `index` action renders `index.html.erb`, and the `new` action renders `new.html.erb`. Guess what? We can be lazy and take the `render` method out of these:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all
  end

  def new
    @contact = Contact.new
  end
end
```

If you don't render or redirect, Rails will automatically render a view with the filename of the controller action.

If you do need to specify the name of the view, you can shorten it from:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
...
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Contact created."
      redirect_to('/contacts')
    else
      render('contacts/new.html.erb')
    end
  end
...
end
```

to:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
...
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Contact created."
      redirect_to('/contacts')
    else
      render 'new'
    end
  end
...
end
```

Finally, let's take another look at the output of `rake routes`. For `GET /contacts`, the prefix is `contacts`. Instead of writing a path like `/contacts`, Rails developers will write `contacts_path`. The `contacts` part of that helper is the prefix, and adding `_path` to the end calls a method that returns the associated path. These type of methods are called **route helpers**. Here's what a route helper looks like in the controller:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
...
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Contact created."
      redirect_to contacts_path
    else
      render 'new'
    end
  end
...
end
```

For a path with a dynamic segment, such as `GET /contacts/:id`, you pass the object whose ID you want as an argument, like this:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
...
  def update
    @contact = Contact.find(params[:id])
    if @contact.update(params[:contact])
      flash[:notice] = "Contact updated."
      redirect_to contact_path(@contact)
    else
      render 'edit'
    end
  end
...
end
```

Rails automatically extracts the ID and adds it to the path.

Now that we know how to write Rails controllers like Rails developers really do, let's turn to views.

## Views

Let's start with the simple stuff and switch our links to use the route helpers instead. We'll change this:

app/views/contacts/index.html.erb

``` prettyprint
...
<a href="/contacts/new" class="btn btn-default">New contact</a>
```

into this:

app/views/contacts/index.html.erb

``` prettyprint
...
<%= link_to "New contact", new_contact_path, :class=> "btn btn-default" %>
```

The code this new version produces is exactly the same as the old one. But the second way is the preferred Rails approach.

Let's refactor the `show` page. Before:

app/views/contacts/show.html.erb

``` prettyprint
<p><a href="/contacts/<%= @contact.id %>/edit" class="btn btn-default">Edit</a></p>
<p><a href="/contacts/<%= @contact.id %>"
      data-confirm="You sure?"
      data-method="delete"
      rel="nofollow"
      class="btn btn-danger">Delete</a></p>
<p><a href="/contacts">Return to contact listing</a></p>
```

After:

app/views/contacts/show.html.erb

``` prettyprint
<p><%= link_to "Edit", edit_contact_path(@contact), :class => "btn btn-default" %></p>
<p><%= link_to "Delete", contact_path(@contact),
                         :data => {:confirm => "You sure?",
                                   :method => "delete"},
                         :class => "btn btn-danger" %></p>
```

If you check the source code, you can see that the same HTML is produced.

Notice that for destroying, I used `contact_path`. Look at `$ rake routes` again:

``` prettyprint
contact GET    /contacts/:id(.:format)                         contacts#show
        PATCH  /contacts/:id(.:format)                         contacts#update
        PUT    /contacts/:id(.:format)                         contacts#update
        DELETE /contacts/:id(.:format)                         contacts#destroy
```

There's no prefix listed for `DELETE /contacts/:id`. That's because if multiple paths share the same prefix, they are listed together, with the prefix for the first working for all of them.

Finally, let's re-write our forms using Rails' form helpers. I'm going to get rid of our `_form` partial for the moment, for the sake of clarity. Here's what the form on the `new` page looks like currently:

app/views/contacts/new.html.erb

``` prettyprint
...
<form action="/contacts" method="post">
  <div class="form-group">
    <label for="contact_name">Name</label>
    <input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
  </div>
  <div class="form-group">
    <label for="contact_phone">Phone</label>
    <input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
  </div>
  <div class="form-group">
    <label for="contact_email">Email</label>
    <input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
  </div>
  <button class="btn btn-primary">Create contact</button>
</form>
```

Here's Rails' `form_for` helper:

app/views/contacts/new.html.erb

``` prettyprint
...
<%= form_for(@contact) do |f| %>
  <div class="form-group">
    <%= f.label :name %>
    <%= f.text_field :name %>
  </div>
  <div class="form-group">
    <%= f.label :phone %>
    <%= f.text_field :phone %>
  </div>
  <div class="form-group">
    <%= f.label :email %>
    <%= f.text_field :email %>
  </div>
  <%= f.submit(:class => "btn btn-primary") %>
<% end %>
```

Now, here's something really awesome about `form_for`. Check out how we refactor the form on our edit page. Before:

app/views/contacts/edit.html.erb

``` prettyprint
...
<form action="/contacts/<%= @contact.id %>" method="post">
  <input name="_method" type="hidden" value="patch">
  <div class="form-group">
    <label for="contact_name">Name</label>
    <input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
  </div>
  <div class="form-group">
    <label for="contact_phone">Phone</label>
    <input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
  </div>
  <div class="form-group">
    <label for="contact_email">Email</label>
    <input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
  </div>
  <button class="btn btn-primary">Update contact</button>
</form>
```

After:

app/views/contacts/edit.html.erb

``` prettyprint
...
<%= form_for(@contact) do |f| %>
  <div class="form-group">
    <%= f.label :name %>
    <%= f.text_field :name %>
  </div>
  <div class="form-group">
    <%= f.label :phone %>
    <%= f.text_field :phone %>
  </div>
  <div class="form-group">
    <%= f.label :email %>
    <%= f.text_field :email %>
  </div>
  <%= f.submit(:class => "btn btn-primary") %>
<% end %>
```

The forms are the same! `form_for` automatically detects if an object has been saved to the database. If the object hasn't been saved, it builds a form that makes a POST request. If the object has been saved, it adds the hidden field to fake the PATCH request.

It also changes the text on the submit button accordingly: either *Create Contact* or *Update Contact*.

Now, we can DRY up our `new` and `edit` pages with a partial again:

app/views/contacts/\_form.html.erb

``` prettyprint
<%= render("layouts/errors", :object => @contact) %>

<%= form_for(@contact) do |f| %>
  <div class="form-group">
    <%= f.label :name %>
    <%= f.text_field :name %>
  </div>
  <div class="form-group">
    <%= f.label :phone %>
    <%= f.text_field :phone %>
  </div>
  <div class="form-group">
    <%= f.label :email %>
    <%= f.text_field :email %>
  </div>
  <%= f.submit(:class => "btn btn-primary") %>
<% end %>
```

And then our `new` and `edit` views become simply:

app/views/contacts/new.html.erb

``` prettyprint
<%= content_for(:title, "New contact | Wikipages") %>

<h1>New contact</h1>

<%= render 'form' %>
```

app/views/contacts/edit.html.erb

``` prettyprint
<%= content_for(:title, "Edit contact | Wikipages") %>

<h1>Edit contact</h1>

<%= render 'form' %>
```

## Cheat sheet

Use `resources` for your routes:

config/routes.rb

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts do
    resources :phones, :only => [:new, :create]
  end

  resources :phones, :except => [:new, :create]
end
```

See your routes with `$ rake routes`.

Typical Rails controller:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all
  end

  def new
    @contact = Contact.new
  end

  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Contact created."
      redirect_to contacts_path
    else
      render 'new'
    end
  end

  def show
    @contact = Contact.find(params[:id])
  end

  def edit
    @contact = Contact.find(params[:id])
  end

  def update
    @contact = Contact.find(params[:id])
    if @contact.update(params[:contact])
      flash[:notice] = "Contact updated."
      redirect_to contact_path(@contact)
    else
      render 'edit'
    end
  end

  def destroy
    @contact = Contact.find(params[:id])
    @contact.destroy
    flash[:notice] = "Contact deleted."
    redirect_to contacts_path
  end
end
```

Write links with helpers:

``` prettyprint
<%= link_to "New contact", new_contact_path, :class=> "btn btn-default" %>
```

Delete link with helpers:

``` prettyprint
<p><%= link_to "Delete", contact_path(@contact),
                         :data => {:confirm => "You sure?",
                                   :method => "delete"},
                         :class => "btn btn-danger" %></p>
```

Write forms with helpers:

``` prettyprint
<%= form_for(@contact) do |f| %>
  <div class="form-group">
    <%= f.label :name %>
    <%= f.text_field :name %>
  </div>
  <div class="form-group">
    <%= f.label :phone %>
    <%= f.text_field :phone %>
  </div>
  <div class="form-group">
    <%= f.label :email %>
    <%= f.text_field :email %>
  </div>
  <%= f.submit(:class => "btn btn-primary") %>
<% end %>
```
