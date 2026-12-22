Let's continue with our Wikipages app and add support for multiple phone numbers and addresses. We'll create a migration and model for phones:

db/migrate/20140330221933_create_phones.rb

``` prettyprint
class CreatePhones < ActiveRecord::Migration
  def change
    create_table :phones do |t|
      t.column :number, :string
      t.column :contact_id, :integer
    end
  end
end
```

We'll create a model, some specs, and a couple features:

spec/models/phone_spec.rb

``` prettyprint
require 'rails_helper'

describe Phone do
  it { should validate_presence_of :number }
  it { should validate_presence_of :contact_id }

  it { should belong_to :contact }
end
```

app/models/phone.rb

``` prettyprint
class Phone < ActiveRecord::Base
  belongs_to :contact

  validates :number, :presence => true
  validates :contact_id, :presence => true
end
```

And also create the `has_many` association from contacts to phones:

spec/models/contact_spec.rb

``` prettyprint
require 'rails_helper'

describe Contact do
  it { should have_many :phones }
end
```

spec/models/contact.rb

``` prettyprint
class Contact < ActiveRecord::Base
  has_many :phones
end
```

Now that we have the models set up, let's create views, controllers, and routes. Let's start by updating our `contacts/show.html.erb` view:

app/views/contacts/show.html.erb

``` prettyprint
<h1><%= @contact.name %></h1>

<a href="/contacts/<%= @contact.id %>/phones/new">Add phone</a>
```

The embedded Ruby will turn into a link that looks something like `/contacts/1/phones/new`. This is called a **nested route**, because the route for the phone is nested within the route for the contact. Let's write a route for it now:

``` prettyprint
match('contacts/:contact_id/phones/new', {:via => :get, :to => 'phones#new'})
```

Here's our controller action:

app/controllers/phones_controller.rb

``` prettyprint
class PhonesController < ApplicationController
  def new
    contact = Contact.find(params[:contact_id])
    @phone = contact.phones.new
    render('phones/new.html.erb')
  end
end
```

And a view:

app/views/phones/new.html.erb

``` prettyprint
<h1>New phone number for <%= @phone.contact.name %></h1>

<% if @phone.errors.any? %>
  <h3>Please fix these errors:</h3>
  <ul>
    <% @phone.errors.full_messages.each do |message| %>
      <li><%= message %></li>
    <% end %>
  </ul>
<% end %>

<form action="/contacts/<%= @phone.contact.id %>/phones" method="post">
  <label for="phone_number">Number</label>
  <input id="phone_number" name="number" type="text" value="<%= @phone.number %>">
  <button>Add phone</button>
</form>
```

When we submit the form, it will create a POST request to */contacts/1/phones*, assuming the contact's ID is 1. Let's make a route for that form submission:

``` prettyprint
match('contacts/:contact_id/phones', {:via => :post, :to => 'phones#create'})
```

And a controller action:

app/controllers/phones_controller.rb

``` prettyprint
class PhonesController < ApplicationController
  def create
    @phone = Phone.new(:number => params[:number],
                       :contact_id => params[:contact_id])
    if @phone.save
      render('phones/success.html.erb')
    else
      render('phones/new.html.erb')
    end
  end
end
```

I'll leave it to you to write the `success.html.erb` view.

Here's an update to `show.html.erb` to allow editing and deleting phones:

app/views/contacts/show.html.erb

``` prettyprint
<h1><%= @contact.name %></h1>

<p>Phones:</p>

<ul>
  <% @contact.phones.each do |phone| %>
    <li>
      <%= phone.number %> |
      <a href="/contacts/<%= @contact.id %>/phones/<%= phone.id %>/edit">Edit</a> |
      <a href="/contacts/<%= @contact.id %>/phones/<%= phone.id %>"
         data-confirm="You sure?"
         data-method="delete"
         rel="nofollow">Delete</a>
    </li>
  <% end %>
</ul>
```

Now, we've got the first two of the seven RESTful actions built out - `new` and `create`. I'll leave it to you to write routes, controllers, and views for editing, updating, and deleting phones. I don't think it's necessary to write `show` or `index` actions: I don't think anybody would ever want to see all of the phones listed outside of each individual contact, and phones are so simple that they don't need a dedicated `show` page outside of listing them on the contact's `show` page.
