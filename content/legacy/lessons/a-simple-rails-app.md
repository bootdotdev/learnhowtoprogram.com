If you're like me, you're itching to stop building command-line interfaces and actually create real web apps. To do this, we're going to learn Ruby on Rails, a framework for building web applications.

Rails follows what's called a model-view-controller pattern. Here's a diagram, courtesy of student Dustin Brown:

The idea is that a web browser makes a request to your web server. The router parses the request and passes it to the controller, which in turn passes it to the model to do some work. Then, the controller takes the result of that work and passes it to the view. And finally, the controller returns the view back to the browser.

The good news is that your Active Record models, the part of the MVC pattern that does the work, will work exactly the same in Rails as they have with your command-line apps, so you already know how to build the logic of a web application! And the views are just HTML with a little bit of Ruby mixed in, so you already mostly know how to write views. Now, it's largely just a matter of learning the router and controller glue that puts them together.

Let's make a new rails app - a user-contributed white pages phonebook. Run `$ gem install rails`, and then type `$ rails new wikipages -d postgresql -T` to make a new Rails app called `wikipages`. `-d postgresql` tells Rails to use Postgres for the database, and `-T` tells it not to install its testing tools - by default, it uses a library called `test-unit`, whereas we use RSpec. To make this the default configuration, so you can just run `$ rails new app_name`, create a file called `.railsrc` in your home directory and type `-d postgresql -T`. This is how the Epicodus computers are set up.

Now, Rails will create a folder called `wikipages`. Let's take a look at it - some of it should look very familiar. There's a `README`, a `Rakefile`, a `Gemfile` and `Gemfile.lock`, and a `.gitignore`. `config.ru` is used by the Rails web server to start your application. As for the folders, let's go through those one at a time:

- `app`: Your models live in the `models` folder in `app`. There are also folders for controllers and views, as well as a few other things we'l touch on later.
- `bin`: We used to put the user interfaces in our `bin` folder. Now it holds a link to the Rails server and a few other common commands.
- `config`: What used to be `db/config.yml` is now `config/database.yml`. In addition, there are a few other configuration files here.
- `db`: This folder will hold your migrations and schema, just like you're used to. It also holds a `seeds.rb` file that you can use to put default values in your database.
- `lib`: Sorry to switch this one up on you and move your models to the `app/models` folder. The `lib` folder now contains a folder called `tasks` that you can put your own Rake tasks in. The `assets` folder we'll talk about later.
- `log`: Your web server will store its logs here.
- `public`: Static files for error messages go here.
- `tmp`: This is where your web server's temporary files go.
- `vendor`: Gems can be installed here in some cases (but not any cases we'll deal with).

Realistically, you only need to worry about the `app`, `config`, and `db` folders. And 99% of your time you'll spend in the `app` folder. So don't feel overwhelmed!

There's one small, temporary configuration change we need to make before starting. In `config/application.rb`, we need to add `config.action_controller.permit_all_parameters = true` just before the last two `end` keywords. We'll discuss this more later.

To finish getting things set up, let's edit our `database.yml` to look like our previous `config.yml`s:

``` prettyprint
development:
  adapter: postgresql
  database: wikipages_development

test:
  adapter: postgresql
  database: wikipages_test
```

Now, we can create our databases just like before with `rake db:create`.

``` prettyprint

  rails generate migration create_contacts
```

Or `rails g migration create_contacts` for short.

We used to run `$ rake db:new_migration name=create_contacts`, but that Rake task was specific to Standalone Migrations, since we obviously couldn't use the Rails generator without Rails. Now, let's write our migration:

``` prettyprint
class CreateContacts < ActiveRecord::Migration
  def change
    create_table :contacts do |t|
      t.column :name, :string
      t.column :phone, :string
      t.column :email, :string

      t.timestamps
    end
  end
end
```

Now we can migrate and prepare our test database just like we did before. And just like before, there's now a `schema.rb` file in `db`.

Let's install RSpec and Shoulda now. Here's how my Gemfile looks (I've removed the comments, which you can read another time, the version numbers, and the `sdoc` gem, which is only useful for creating documentation):

``` prettyprint
source 'https://rubygems.org'

gem 'rails'
gem 'pg'
gem 'sass-rails'
gem 'uglifier'
gem 'coffee-rails'
gem 'jquery-rails'
gem 'turbolinks'
gem 'jbuilder'

group :test, :development do
  gem 'rspec-rails'
end

group :test do
  gem 'shoulda-matchers'
end
```

When you put a gem in a group, it's automatically `require`d in that environment. Generally, the three environments you'll use are `test`, when you run your specs; `development`, when you're developing your app on your own computer; and `production`, for when you run your app on a server that all of your users can access. (These environments have their settings in `config/environments`.) `rspec-rails` is in `test` and `development` so that it can be used with your tests and so that you can run it from the command line (which is part of the `development` group), but so that it doesn't get installed when you deploy your app to production. `shoulda-matchers` is in `test` so that it only loaded when running your tests, but not when you're just running your app on your own computer, or when you deploy it onto a server.

Now, let's run `rails generate rspec:install`. This creates our familiar `spec` folder and `spec_helper.rb`. One really cool feature of `rspec-rails` is the line in `spec_helper.rb` that says `config.use_transactional_fixtures = true`. This wraps each spec in an Active Record transaction, which is rolled back after it runs. That way, you don't have to delete all of the entries in your test database after each spec. Nifty, huh?

Let's write our first test. Create a `models` folder in `spec` and add a file called `contact_spec.rb`:

``` prettyprint
require 'spec_helper'

describe Contact do
  it { should validate_presence_of :name }
end
```

Nothing new here. We can run `$ rspec` to watch it fail, just like before. Let's make it pass, by creating a `contact.rb` file in `app/models` and putting in it:

``` prettyprint
class Contact < ActiveRecord::Base
  validates :name, :presence => true
end
```

Now, here's a cool new feature of Rails. If we run `$ rails console`, we'll get an IRB shell with our entire Rails development environment loaded. Try some familiar Ruby and Active Record commands like `> Contact.first`. The Rails console can be really helpful for playing around and testing things as you're figuring out how to build them.

So far, there hasn't been a whole lot new here. Let's get into the new stuff and fire up the Rails server by running `$ rails server`. Now, if we go to `http://localhost:3000` in our web browser, we can see a default page that Rails gives us. If this web address looks weird to you, here's a quick explanation. Domain names (like epicodus.com) are translated into IP addresses (like 324.100.95.232 - that's not the real IP, I'm just making it up). An IP address that points at your own computer is `0.0.0.0`. You access web servers via ports; the port that most web traffic runs over is 80. So when you go to epicodus.com, you actually would go to something like 324.100.95.232:80. The Rails server by default runs on port 3000. I have no idea why.

To make things even more confusing, `0.0.0.0`, `127.0.0.1`, and `localhost` all point to the computer you're currently working on. Typically, people use `localhost` more than the other two.

So now we've got a server running. To actually use the model we created, we need to routes, a controller, and some views. We'll start with an "index" route to show all of the contacts. Let's put a few contacts in the database so that we actually have some to list out. We'll open the Rails console and run:

``` prettyprint

  Contact.create(:name => 'Jill', :phone => '5035551212', :email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
')
  Contact.create(:name => 'Jack', :phone => '4155551212', :email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
')
  Contact.create(:name => 'Obama', :phone => '8005551212', :email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
')
```

Now, for our route. Let's open up `config/routes.rb`, remove all the comments (you can read them some other time), and add this line:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
end
```

This says that when somebody accesses `http://localhost:3000/contacts`, it will go to the `contacts` controller, and run the `index` action. Let's make our controller now. We'll create `app/controllers/contacts_controller.rb`, and in it write:

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all
    render :index
  end
end
```

Note that controllers use the plural form of `contacts`.

The last step is to create a folder in `app/views` called `contacts`, and in it a file called `index.html.erb`. In it, we'll put:

``` prettyprint
<h1>Contacts</h1>

<ul>
  <% @contacts.each do |contact| %>
    <li><%= contact.name %></li>
  <% end %>
</ul>
```

The *erb* extension stands for *Embedded Ruby*. Any instance variables we set in the controller action that renders this view are automatically available in the view. In these views, we can run Ruby code by putting it inside of `<% %>` tags; if we want the results of the Ruby code displayed in the HTML, we add an equals sign like this: `<%= %>`.

Here, inside of our `<ul>` tags, we've looped through `@contacts`, and then inserted the contact's name inside of `<li>` tags. Pretty cool, huh?

To review: First, our browser made a GET request to `/contacts`. The router passed the request to the contacts controller's `index` action. The controller asked the model for all of the contacts with `Contact.all`, which it set to an instance variable `@contacts`. The controller then rendered the `index` view, which used looped through `@contacts` and displayed each contact name on the page. Finally, the controller returned the rendered view to the browser.

Let's make another route, controller, and view to show more detailed information about each contact. If I visit `localhost:3000/contacts/1`, I want to see the contact with the ID 1. Since our database makes sure that each contact has a unique ID, the ID is a standard way to identify which contact we want to view. Here's the route:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
  get 'contacts/:id', :to => 'contacts#show'
end
```

The `:id` bit at the end tells the router that the ID is variable. Now, here's the controller:

``` prettyprint
class ContactsController < ApplicationController
  def show
    @contact = Contact.find(params[:id])
    render :show
  end
end
```

This is similar to last time, where we pull information from the model, set it to an instance variable, and then render a view. But this time, we're using a new feature of Rails: the `params` hash. Let's take a closer look at our route again: `get 'contacts/:id', :to => 'contacts#show'`. The router makes the `params` hash available to the controller for every request. In this request, the `:id` bit in the route tells the router to create a hash key in `params` called `:id`, and assign a value to the hash of whatever is in that part of the URL (which, in this case, would be `1`). In our controller action, we're accessing the `:id` key of `params` to retrieve the ID of the contact we want to show.

Phew! Now, let's make a view called `show.html.erb` for this controller action:

``` prettyprint
<h1><%= @contact.name %></h1>

<p>Phone: <%= @contact.phone %></p>
<p>Email: <%= @contact.email %></p>
```

And sure enough, if we go to *http://localhost:3000/contacts/1* in our web browser, we can see our contact in all its glory.

To review: First, our browser made a GET request to `/contacts/1`. The router took the `1` from the request and in the `params` hash, set the `:id` key equal to `1`. The router passed `params` to the contacts controller's `show` action. The controller took the `params` hash and accessed the `:id` key to get the `1`, and then asked the model for the `Contact` with that ID. It set an instance variable `@contact` to the result of the query on that model. The controller then rendered the `show` view, which pulled out the name, phone, and email from `@contact`. Finally, the controller returned the rendered view to the browser.

Now, let's make our index page link to our contact show pages, and the show page link back to the index. Here's my updated index view:

``` prettyprint
<h1>Contacts</h1>

<ul>
  <% @contacts.each do |contact| %>
    <li><a href="/contacts/<%= contact.id %>"><%= contact.name %></a></li>
  <% end %>
</ul>
```

And the updated show view:

``` prettyprint
<h1><%= @contact.name %></h1>

<%= flash[:notice] %>

<p>Phone: <%= @contact.phone %></p>
<p>Email: <%= @contact.email %></p>

<p><a href="/contacts">Return to contact listing</a></p>
```

Let's keep going and make a page where we can create a new contact. Here's the route:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
  get 'contacts/new', :to => 'contacts#new'
  get 'contacts/:id', :to => 'contacts#show'
end
```

We have to put the `contacts/new` route above `contacts/:id`, or the router will think that `new` is the ID of a contact.

And the controller action:

``` prettyprint
class ContactsController < ApplicationController
  def new
    render :new
  end
end
```

And a first pass at the view:

``` prettyprint
<h1>New contact</h1>

<form>
  <label for="contact_name">Name</label>
  <input id="contact_name" type="text" />
  <label for="contact_phone">Phone</label>
  <input id="contact_phone" type="text" />
  <label for="contact_email">Email</label>
  <input id="contact_email" type="text" />
  <input type="submit" value="Create Contact" />
</form>
```

In our web browser, if we go to `http://localhost:3000/contacts/new`, we can now see our page.

To review: First, our browser made a GET request to `/contacts/new`. The router passed the request to the contacts controller's `new` action, which then rendered the `contacts/new.html.erb` view and returned it to the browser.

Now, we need to change things just a little bit. Rails provides **form helpers** that automatically generate forms for us based on the objects we're working with. For example, this form is going to be used to create a new object, so we can use a Rails form helper, pass it a new `Contact` object, and it will automatically create a form for us. So, first, we need to update our controller:

``` prettyprint
class ContactsController < ApplicationController
  def new
    @contact = Contact.new
    render :new
  end
end
```

And then, our form:

``` prettyprint
<%= form_for @contact, :url => '/contacts', :method => 'post' do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

If we refresh the page in the browser, it looks exactly the same as before. Let's take a look at the HTML - also very similar, but a couple things have been added. The form now includes a `<input name="authenticity_token">` tag; this is used to prevent cross-site request forgery (CSRF) attacks. It's not important that you understand CSRF, but if you're interested in learning more, you can check out the [Rails Guide on CSRF](http://guides.rubyonrails.org/security.html#cross-site-request-forgery-csrf). And if you're not interested, you can just feel safe knowing that Rails protects you from these attacks.

Also, each `<input>` tag now has a `name` attribute that looks something like `name="contact[name]"`. We're going to come back to this in a moment.

The `<form>` tag now has a few attributes; most importantly, `action="/contacts"` and `method="post"`. These tell it that when the form is submitted, the browser should send the form contents as a POST request to `/contacts` (which, as a full URL, will POST to http://localhost:3000/contacts). Let's make a route for receiving this POST request, and map it to a controller action that will create a new contact. Here's our routes:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
  get 'contacts/new', :to => 'contacts#new'
  get 'contacts/:id', :to => 'contacts#show'
  post 'contacts', :to => 'contacts#create'
end
```

For our controller, let's create the new contact, and redirect the user to the contacts index page:

``` prettyprint
class ContactsController < ApplicationController
  def create
    Contact.create(params[:contact])
    redirect_to '/contacts'
  end
end
```

Here's that `params` hash again. Let's submit the form to see what it's doing now. In our server window, we can see a log of all of the requests that we've made. If we look at the second-to-last request, we can see a line that looks like:

    Parameters: {"utf8"=>"✓", "authenticity_token"=>"/Jlxn1uAJTjFajOL3eHNo6T2D79lmKLrstSNWIAFpTg=", "contact"=>{"name"=>"Michael", "phone"=>"503-555-1212", "email"=>"[email protected]
    /* <![CDATA[ */
    (function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
    /* ]]> */
    "}, "commit"=>"Create Contact"}

Let's ignore the `utf8` and `authenticity_token` stuff, and focus on the `contact`. Remember those `name="contact[name]"` parameters? The `contact` bit got translated into a hash key called `"contact"`, whose value is another hash. That hash has keys for each of our inputs, such as `name`, whose values are the values we put in the form. The router does this for you automatically! The hash is then put in that same `params` hash that we used earlier to get the ID from the URL.

In the controller, when we receive the `params` hash, we access the `:contact` key, which returns the hash `{"name"=>"Michael", "phone"=>"503-555-1212", "email"=>"`[`[email protected]`](http://www.cloudflare.com/email-protection)

"}. Then, we take that hash and pass it into `Contact.create`. Finally, it doesn't really make sense to show a special page telling the user that the contact has been created, so we redirect them to the contacts index.

To recap: First, the web browser made a POST request to `/contacts` with values from the web form. The router received the request, parsed the form values into a hash, and passes the hash to the controller's `create` action. The controller received the hash as `params`, passed it into `Contact.create`, and then redirected the user to the contacts index.

What happens if we try to create a contact that doesn't pass validation? Right now, we get redirected to the contacts index regardless. Let's change this so that the user is shown the form again and the errors are listed out. Here's the updated controller:

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      redirect_to '/contacts'
    else
      render :new
    end
  end
end
```

This renders the `new` view again if the contact doesn't save. Let's try it, by putting in a phone and email but no name and submitting. We get back the new contact page, and the cool thing is that our previous values for the form are already in there. This is because of the form helper. In the `new` action of the controller, we set `@contact` to an empty new `Contact` object, and the form helper built an empty form. Here, we set `@contact` to a `Contact` object with the user's values put in. The form helper extracts the values for each attribute out of the object and puts them in the form, so that it is pre-populated.

Now, let's get the errors showing. Here's the updated view:

``` prettyprint
<h1>New contact</h1>

<% if @contact.errors.any? %>
  <h3>Please correct these problems:</h3>
  <ul>
    <% @contact.errors.full_messages.each do |message| %>
      <li><%= message %></li>
    <% end %>
  </ul>
<% end %>

<%= form_for @contact, :url => '/contacts', :method => 'post' do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

There's our old friend `errors` again, this time displayed in HTML. Sure enough, if we submit the form with a blank name, it tells us "Name can't be blank".

The last piece of creating a contact is to tell the user when a contact is created. We currently redirect to the index, but it would be nice if we displayed a little message telling the user the contact was created successfully. To do this, we'll use a **flash message**. Here's how it works. First, in our controller:

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Your contact was successfully created."
      redirect_to '/contacts'
    else
      render :new
    end
  end
end
```

And then, in our view:

``` prettyprint
<h1>Contacts</h1>

<%= flash[:notice] %>

<ul>
  <% @contacts.each do |contact| %>
    <li><a href="/contacts/<%= contact.id %>"><%= contact.name %></a></li>
  <% end %>
</ul>
```

If we create a new contact, our flash message shows up on the index page. And then if we refresh the page, the message disappears. The flash is used for messages that will disappear after the user's next request.

Let's finish this bit up by adding a link to the new contact page on the bottom of the index view:

``` prettyprint
<p><a href="/contacts/new">New contact</a></p>
```

At this point, we're able to create, read, and list contacts. In our CRUD paradigm, we still are missing the ability to update and destroy them. Let's work on updating first.

Let's start with a route that lets us edit a contact by going to a URL like `/contacts/1/edit`:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
  get 'contacts/new', :to => 'contacts#new'
  get 'contacts/:id', :to => 'contacts#show'
  get 'contacts/:id/edit', :to => 'contacts#edit'
  post 'contacts', :to => 'contacts#create'
end
```

Now, the controller action:

``` prettyprint
class ContactsController < ApplicationController
  def edit
    @contact = Contact.find(params[:id])
    render :edit
  end
end
```

And, the view:

``` prettyprint
<h1>Edit <%= @contact.name %></h1>

<%= form_for @contact, :url => "/contacts/#{@contact.id}", :method => 'patch' do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

Now, if we go to *http://localhost:3000/contacts/1/edit*, we can see our pre-populated form, ready for us to update the contact. Whereas the form to create an object made a POST request to `/contacts`, this form will make a PATCH request to `/contacts/1`. If you remember, though, browsers only support GET and POST requests. If you look at the page source, you can see that Rails "fakes" the PATCH request with the tag `<input name="_method" type="hidden" value="patch" />`. We'll talk about this more later, but for now, just know that our next step is to create a route to handle the request from this form. Here we go:

``` prettyprint
Wikipages::Application.routes.draw do
  get 'contacts', :to => 'contacts#index'
  get 'contacts/new', :to => 'contacts#new'
  get 'contacts/:id', :to => 'contacts#show'
  get 'contacts/:id/edit', :to => 'contacts#edit'
  post 'contacts', :to => 'contacts#create'
  patch 'contacts/:id', :to => 'contacts#update'
end
```

Now, here's our basic controller action:

``` prettyprint
class ContactsController < ApplicationController
  def update
    @contact = Contact.find(params[:id])
    @contact.update(params[:contact])
    redirect_to "/contacts/#{@contact.id}"
  end
end
```

And if we update a contact in the browser, sure enough, we're redirected to the contact show page, and the contact has been updated. Now, let's take care of error handling and flash messages, just like we did with creating a contact:

``` prettyprint
class ContactsController < ApplicationController
  def update
    @contact = Contact.find(params[:id])
    if @contact.update(params[:contact])
      flash[:notice] = "Your contact was successfully updated."
      redirect_to "/contacts/#{@contact.id}"
    else
      render :edit
    end
  end
end
```

And in our edit view:

``` prettyprint
<h1>Edit <%= @contact.name %></h1>

<% if @contact.errors.any? %>
  <h3>Please correct these problems:</h3>
  <ul>
    <% @contact.errors.full_messages.each do |message| %>
      <li><%= message %></li>
    <% end %>
  </ul>
<% end %>

<%= form_for @contact, :url => "/contacts/#{@contact.id}", :method => 'patch' do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

And we'll put the flash is our show view:

``` prettyprint
<h1><%= @contact.name %></h1>

<%= flash[:notice] %>

<p>Phone: <%= @contact.phone %></p>
<p>Email: <%= @contact.email %></p>
```

Let's also add a link to our show view to edit the contact:

``` prettyprint
<p><a href="/contacts/<%= @contact.id %>/edit">Edit this contact</a></p>
```

Now, before we move on, I want to review what we've done, and introduce a couple concepts that will let us refactor and DRY up our code. We can list out all of our contacts (GET /contacts); we have a page to input the values for a new contact (GET /contacts/new) that submits to a route and controller action to create a new contact (POST /contacts); we have a page to show a contact (GET /contacts/:id); and we have a page to input the values to edit a contact (GET /contacts/:id/edit) that submits to a route and controller action to update a contact (PATCH /contacts). The last thing we need is a route to delete a contact (which will be DELETE /contacts/:id).

The four HTTP methods we're using - POST, GET, PATCH, and DELETE - map to the CRUD paradigm: Create is POST, Read is GET, Update is PATCH, and Destroy is DELETE. The fifth part of CRUD, List, maps to the GET index action. And then we have the GET new and GET edit actions, which are basically tools to let the user make a POST or PATCH request. These 7 actions are what we call **RESTful actions**. **REST** stands for Representational State Transfer, and it's an approach to designing web services based around HTTP methods.

Remember how I told you that you should more or less stick to the CRUD pattern for your database-backed objects - that if you need to do something to an object that isn't a CRUD operation, you probably should be using another object to model it? Well, the web works in the same way. If you want to do something that isn't one of the 7 RESTful actions, you probably should be use another object to model it. And most objects will have most or all of the 7 actions available. You can think of REST as object-oriented design for the web.

Since these 7 RESTful actions are so common, Rails provides a shortcut for creating the 7 routes for a resource:

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts
end
```

All of the routes we created before are still available, plus the one for DELETE that we hadn't created yet. You can see all of the routes your application has by running `$ rake routes`.

You'll almost always use the `resources` method in your routes, rather than writing each one out by hand. I just wrote them each out before to show you what was happening one step at a time. But when you write routes going forward, you should pretty much always use `resources`.

While we're in our routes file, let's add a new route:

``` prettyprint
Wikipages::Application.routes.draw do
  resources :contacts

  root :to => 'contacts#index'
end
```

This route sets the homepage for the site: if we go to `http://localhost:3000/`, it will trigger our `contacts#index` action.

Now, let's go back and clean up a couple things in our controller. The first thing is that a controller action by default renders a template with the name of the action. So our `index`, `new`, `show`, and `edit` actions can all have the `render` method removed from them - they'll automatically render the template with their name.

Next, the `resources` method creates some nice *URL helpers* that we can use instead of writing out the paths by hand. In our controller, we can re-write `redirect_to '/contacts'` to `redirect_to contacts_path`, and change `redirect_to "/contacts/#{@contact.id}"` to simply `redirect_to @contact`.

Let's also update the links in our views. On our index page, we can change this:

``` prettyprint
<p><a href="/contacts/new">New contact</a></p>
```

To this:

``` prettyprint
<p><%= link_to 'New contact', new_contact_path %></p>
```

And this:

``` prettyprint
<li><a href="/contacts/<%= contact.id %>"><%= contact.name %></a></li>
```

To this:

``` prettyprint
<li><%= link_to contact.name, contact %></li>
```

On our show page, we can change the links from:

``` prettyprint
<p><a href="/contacts/<%= @contact.id %>/edit">Edit this contact</a></p>
<p><a href="/contacts">Return to contact listing</a></p>
```

To:

``` prettyprint
<p><%= link_to 'Edit this contact', edit_contact_path(@contact) %></p>
<p><%= link_to 'Return to contact listing', contacts_path %></p>
```

Our forms can also get simplified - we can remove the URL and method, so that they both look like this:

``` prettyprint
<%= form_for @contact do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

Now, both pages look almost exactly the same - just the headers are different. Let's DRY up the forms into a **partial** that can be embedded in the pages. We'll create a file called `_form.html.erb` (the `_` tells Rails that it's a partial), and copy the form into it:

``` prettyprint
<% if @contact.errors.any? %>
  <h3>Please correct these problems:</h3>
  <ul>
    <% @contact.errors.full_messages.each do |message| %>
      <li><%= message %></li>
    <% end %>
  </ul>
<% end %>

<%= form_for @contact do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.label :phone %>
  <%= f.text_field :phone %>
  <%= f.label :email %>
  <%= f.text_field :email %>
  <%= f.submit %>
<% end %>
```

And then, where the form used to be, we can type:

``` prettyprint
<%= render 'form' %>
```

Now, if we need to update the form in one place, it will be updated for both pages.

Finally, we've included the flash message on a couple pages, but it's something we'll probably want to have everywhere in our application, so that any page the user gets redirected to after creating or updating something can display the flash automatically. Did you notice when you looked at our page's source code that there was a bunch of stuff we didn't write, like `<html>` and `<body>` tags? All of that stuff is in `/app/views/layouts/application.html.erb`. If you open that file, the line that says `<%= yield %>` is where each view gets inserted into.

Let's remove the flash from our show and index pages, and put in the layout instead, just above the `<%= yield %>`. There's another flash used for errors called `alert` that we haven't used yet, but let's put it in here while we're at it:

``` prettyprint
<!DOCTYPE html>
<html>
<head>
  <title>Wikipages</title>
  <%= stylesheet_link_tag    "application", media: "all", "data-turbolinks-track" => true %>
  <%= javascript_include_tag "application", "data-turbolinks-track" => true %>
  <%= csrf_meta_tags %>
</head>
<body>

<%= flash[:notice] %>
<%= flash[:alert] %>

<%= yield %>

</body>
</html>
```

While we're in our layout page, let's make things look a little nicer. We'll style things with Bootstrap, and there is a nice little gem that lets us drop Bootstrap into our application very easily. Just add `gem 'bootstrap-sass'` to your `Gemfile`, run `bundle`, restart your web server (press *ctrl c* and then run `rails s` again), and then edit `/app/assets/stylesheets/application.css` and add `*= require 'bootstrap'` just below `*= require_tree .`. Now, if we refresh our page, we have Bootstrap styles!

I'm going to make a couple edits to our layout so that we get the nice Bootstrap formatting:

``` prettyprint
<!DOCTYPE html>
<html>
<head>
  <title>Wikipages</title>
  <%= stylesheet_link_tag    "application", media: "all", "data-turbolinks-track" => true %>
  <%= javascript_include_tag "application", "data-turbolinks-track" => true %>
  <%= csrf_meta_tags %>
</head>
<body>

  <div class="container">
    <% if flash[:notice] %>
      <div class="alert alert-info">
        <%= flash[:notice] %>
      </div>
    <% end %>
    <% if flash[:alert] %>
      <div class="alert alert-danger">
        <%= flash[:alert] %>
      </div>
    <% end %>

    <%= yield %>
  </div>

</body>
</html>
```

For the sake of brevity, I'm not going to update every form to use Bootstrap classes, but that would be a good idea for you to do as practice.

Now, let's get back to our last feature - deleting a contact. We'll update our contact show page:

``` prettyprint
<h1><%= @contact.name %></h1>

<p>Phone: <%= @contact.phone %></p>
<p>Email: <%= @contact.email %></p>

<p><%= link_to 'Edit this contact', edit_contact_path(@contact) %></p>
<p><%= link_to 'Delete this contact', @contact, :method => :delete, :data => { :confirm => 'Are you sure?' } %></p>
<p><%= link_to 'Return to contact listing', contacts_path %></p>
```

Here, the `link_to` helper specifies that the link should use the DELETE method, and should pop up a JavaScript confirm box to make sure the user doesn't accidentally click it and delete the contact. Now, we'll just make our controller method:

``` prettyprint
class ContactsController < ApplicationController
  def destroy
    @contact = Contact.find(params[:id])
    @contact.destroy
    flash[:notice] = "Your contact was successfully destroyed."
    redirect_to contacts_path
  end
end
```

And that rounds out our RESTful actions.

There's one final thing we need to do to make sure our site is secure. This application is pretty simple, but pretend for a moment that it's more complex, with a `User` model that defines what you are and aren't allowed to do on the site. Regular users are allowed to create and edit contacts, but only admins can delete them. There's a boolean attribute on `User` called `admin` that is used for this permission.

Let's say our `UsersController` was set up like our `ContactsController` is now, with a `create action` that looks like this:

``` prettyprint
class UsersController < ApplicationController
  def create
    @user = User.new(params[:user])
    if @user.save
      flash[:notice] = "Your user was successfully created."
      redirect_to users_path
    else
      render :new
    end
  end
end
```

A hacker could make a POST request for a new account, and just pass in the `admin` attribute set to `true`. Since we just take the parameters and put them directly into our model with `Contacts.create(params[:user])`, they would become an admin and could delete all of the contacts from our application. This vulnerability exists for any model that has attributes that could be set by anybody who can make a request to our app.

Rails solution to this is to require you to specify in your controller which parameters will be accepted, and to not process the request if any other parameter is included. We disabled this feature when we added the configuration `config.action_controller.permit_all_parameters = true`, so let's take out that line now and restart our web server. Now, whenever we submit a form, we get an `ActiveModel::ForbiddenAttributesError`. We need to specify which parameters are allowed like this:

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact].permit(:name, :phone, :email))
    if @contact.save
      flash[:notice] = "Your contact was successfully created."
      redirect_to contacts_path
    else
      render :new
    end
  end

  def update
    @contact = Contact.find(params[:id])
    if @contact.update(params[:contact].permit(:name, :phone, :email))
      flash[:notice] = "Your contact was successfully updated."
      redirect_to @contact
    else
      render :edit
    end
  end
```

Usually, you'll see this `permit` method DRYed up into a private method like this:

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(contact_params)
    if @contact.save
      flash[:notice] = "Your contact was successfully created."
      redirect_to contacts_path
    else
      render :new
    end
  end

  def update
    @contact = Contact.find(params[:id])
    if @contact.update(contact_params)
      flash[:notice] = "Your contact was successfully updated."
      redirect_to @contact
    else
      render :edit
    end
  end

private

  def contact_params
    params.require(:contact).permit(:name, :phone, :email)
  end
end
```

And with that, we're done with a very basic Rails app. I know this a TON of material, but it's more a matter of just getting used to using all of these pieces together. The routes become very simple when you use `resources`; all of your controllers will end up looking very similar to the one I just wrote (we'll learn about a tool for DRYing them up later); and your view are just HTML with some Ruby objects stuck inside, and few helper methods from Rails.

If a lot of this feels like magic, I want you to keep in mind Rails' philosophy of convention over configuration. If you follow Rails' conventions for its names and directory structures, create RESTful resources for your objects, and use its helper methods, it will automatically do a huge amount of work for you, so that you don't have to explicitly say which files to run, which libraries to require, or how to parse parameters from web requests. The Rails Guide sums this up very nicely:

> Rails is opinionated software. It makes the assumption that there is the "best" way to do things, and it's designed to encourage that way - and in some cases to discourage alternatives. If you learn "The Rails Way" you'll probably discover a tremendous increase in productivity. If you persist in bringing old habits from other languages to your Rails development, and trying to use patterns you learned elsewhere, you may have a less happy experience.

I've put this sample app on [Github](https://github.com/michaelrkn/wikipages) for you to reference.

## Cheat sheet

Coming soon!
