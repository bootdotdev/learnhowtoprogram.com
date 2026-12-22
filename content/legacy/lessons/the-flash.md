Now that you've gotten to play around with redirects a bit, you might be wishing you could add a message to the user after something is created, updated, or destroyed, letting them know that the change was successfully made. Rails provides a tool for doing this called **flash messages**. (This has nothing to do with the Flash plugin, by the way.)

Here's how it works: Before you redirect to another page, you set a flash message in the controller. The flash message is stored as a temporary cookie on the user's browser. (A **cookie** is a place a site can store information in a user's web browser; every time the user makes a request to that site, the browser sends the cookie's data with the request.) When the next page loads, the server sees the flash message, adds it to the page (it's usually included in the layout), and clears the cookie. If the user reloads the page or browses to a new page, the message disappears.

Let's add a flash to Wikipages:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      flash[:notice] = "Your contact was added to Wikipages."
      redirect_to("/contacts/#{@contact.id}")
    else
      render('contacts/new.html.erb')
    end
  end
end
```

The flash acts very much like a hash, and the two keys you're allowed to set are `flash[:notice]` and `flash[:alert]` (the latter usually being for errors).

Now, let's add the flash message to the layout, right above the page content:

app/views/layouts/application.html.erb

``` prettyprint
<body>

<%= flash[:alert] %>
<%= flash[:notice] %>

<%= yield %>

</body>
```

If we create a contact, we can see our flash message. And if we refresh the page, it disappears.

I'll leave it as an exercise for you to add flash messages to your update and destroy methods in your apps.
