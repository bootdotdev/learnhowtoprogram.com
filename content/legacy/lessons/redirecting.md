So far, our apps always render back an HTML document to the browser after a request is made. But often this isn't an ideal response. In Wikipages, for example, when we create a new contact, we are given a success page, from which we have to click a link to go somewhere else. The current setup looks something like this:

The browser makes a POST request to */contacts* with the form contents. The server returns a 200 response, and renders the `success.html.erb` view into HTML that the browser displays.

Wouldn't it be nice if instead we displayed the contact that was created? We could do something like this:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      render('contacts/show.html.erb')
    else
      render('contacts/new.html.erb')
    end
  end
end
```

In terms of HTTP requests, it would look like this:

But then the URL in the address bar will be *http://localhost:3000/contacts*, since that is the path that the form was submitted to. If the user presses the refresh button, it will submit the form again and create another contact. And if they bookmark or share the URL, when it's visited again, the browser will make a GET request to */contacts*, since the URL doesn't store what HTTP method was used and browsers will make a GET request by default. We want the URL to match what's on the page.

We can do that by redirecting. Here's how it looks in terms of HTTP requests. First, the browser makes a POST to create the contact, and the server returns a 302 redirect response and the URL of the contact that was created:

Then, the browser makes a new GET request for the newly-created contact:

Here's the whole redirect cycle all together:

Here's the controller code to make it happen:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      redirect_to("/contacts/#{@contact.id}")
    else
      render('contacts/new.html.erb')
    end
  end
end
```

Redirects are typically used after successfully creating, updating, and destroying. Unsuccessful creates/updates are usually followed by a render, so that the problematic information can be displayed on the screen to be fixed.

Remember, `redirect_to` takes a URL as its argument; `render` takes a view. `redirect_to` causes the browser to make an entirely new request; `render` simply returns HTML as a response to the current request.

## Cheat sheet

Example redirect:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def create
    @contact = Contact.new(params[:contact])
    if @contact.save
      redirect_to("/contacts/#{@contact.id}")
    else
      render('contacts/new.html.erb')
    end
  end
end
```

`redirect_to`:

- should be used after successful create, update, and destroy;
- takes a URL as its argument;
- causes the browser to make an entirely new request.

`render`:

- should be used after unsuccessful creates and updates, so that the problematic information can be displayed on the screen to be fixed;
- takes a view as an argument;
- simply returns HTML as a response to the current request.
