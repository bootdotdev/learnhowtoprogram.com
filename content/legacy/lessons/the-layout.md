Have you noticed how your views actually contain a valid HTML document, but you never write the `<body>` and `<title>` and other tags like that yourself? That's because they're in the `app/views/layouts/application.html.erb` file, which looks something like this:

app/views/layouts/application.html.erb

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

<%= yield %>

</body>
</html>
```

We'll learn about the `stylesheet_link_tag` and `javascript_include_tag` tomorrow night, and `csrf_meta_tags` soon after.

The `<%= yield %>` bit of code is where your views are inserted. If you ever want to change something on all of your pages - such as adding a logo or nav bar - this layout file is the place to do it.

If we want to make every page have a different `<title>` we need a way to set it in each view, and then retrieve it in the layout. Here's how to set it in a view:

app/views/contacts/show.html.erb

``` prettyprint
<% content_for(:title, "New contact | Wikipages") %>

<h1>New contact</h1>
...
```

Then, here's how to retrieve it in the layout.

app/views/layouts/application.html.erb

``` prettyprint
<title><%= yield(:title) %></title>
```

When your layouts get more complex, such as with nav bars that change depending on what page you're on, you can write longer `content_for`s like this:

``` prettyprint
<% content_for(:navbar) do %>
<li><a href="/">Home</a></li>
<li><a href="something/else">Something else</a></li>
<li><a href="etc">Etc.</a></li>
<% end %>
```
