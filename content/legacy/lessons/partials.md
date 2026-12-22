It's been bothering me that our `new.html.erb` and `edit.html.erb` views tend to look almost exactly the same:

app/views/contacts/new.html.erb

``` prettyprint
<% content_for(:title, "New contact | Wikipages") %>

<h1>New contact</h1>

<% if @contact.errors.any? %>
  <h3>Please fix these errors:</h3>
  <ul>
  <% @contact.errors.full_messages.each do |message| %>
    <li><%= message %></li>
  <% end %>
  </ul>
<% end %>

<form action="/contacts" method="post">
  <label for="contact_name">Name</label>
  <input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
  <label for="contact_phone">Phone</label>
  <input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
  <label for="contact_email">Email</label>
  <input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
  <button>Create Contact</button>
</form>
```

app/views/contacts/edit.html.erb

``` prettyprint
<% content_for(:title, "Edit contact | Wikipages") %>

<h1>Edit contact</h1>

<% if @contact.errors.any? %>
  <h3>Please fix these errors:</h3>
  <ul>
  <% @contact.errors.full_messages.each do |message| %>
    <li><%= message %></li>
  <% end %>
  </ul>
<% end %>

<form action="/contacts/<%= @contact.id %>" method="post">
  <input name="_method" type="hidden" value="patch">
  <label for="contact_name">Name</label>
  <input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
  <label for="contact_phone">Phone</label>
  <input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
  <label for="contact_email">Email</label>
  <input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
  <button>Update Contact</button>
</form>
```

I'd like to DRY them up. To do that, we'll make a **partial** that can be included in multiple views. Partials must have a file name that begins with an underscore. I'm going to start out by creating a partial for the common parts of the form:

app/views/contacts/\_form.html.erb

``` prettyprint
<label for="contact_name">Name</label>
<input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
<label for="contact_phone">Phone</label>
<input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
<label for="contact_email">Email</label>
<input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
```

Then, I'll replace those common parts like this:

app/views/contacts/new.html.erb

``` prettyprint
<form action="/contacts" method="post">
  <%= render('form') %>
  <button>Create Contact</button>
</form>
```

app/views/contacts/edit.html.erb

``` prettyprint
<form action="/contacts/<%= @contact.id %>" method="post">
  <input name="_method" type="hidden" value="patch">
  <%= render('form') %>
  <button>Update Contact</button>
</form>
```

Let's do something similar with errors. The code for errors could actually be used in any form, so I want to make it general-purpose and be able to use it for contacts, phones, emails, and anything else where a form might have errors. Since this partial could be used anywhere in our application, let's put it in our `layouts` folder. Here's the code for it:

app/views/layouts/\_errors.html.erb

``` prettyprint
<% if object.errors.any? %>
  <h3>Please fix these errors:</h3>
  <ul>
  <% object.errors.full_messages.each do |message| %>
    <li><%= message %></li>
  <% end %>
  </ul>
<% end %>
```

Notice I've changed `@contact` to `object` so that it has a general name and is a local variable instead of an instance variable. Now, here's how I use the partial above my forms:

app/views/contacts/edit.html.erb

``` prettyprint
<h1>Edit contact</h1>

<%= render('layouts/errors', :object => @contact) %>

<form action="/contacts/<%= @contact.id %>" method="post">
...
```

Thanks Rails for helping us keep our code DRY!
