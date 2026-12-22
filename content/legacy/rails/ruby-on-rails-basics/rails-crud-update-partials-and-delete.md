### Update a List

We've seen how to use a form to create a list; now, let's walk through how to use a form to update a list. Let's run `$ rake routes` again:

``` prettyprint
            Prefix Verb   URI Pattern                                     Controller#Action
...
      edit_list GET    /lists/:id/edit(.:format)                    lists#edit
           list GET    /lists/:id(.:format)                         lists#show
                   PATCH  /lists/:id(.:format)                         lists#update
...
```

There is an entry for is `edit_list GET /lists/:id/edit(.:format) lists#edit` and `PATCH /lists/:id(.:format) lists#update`. The edit route will have the form for editing; the update route will handle the form submission.

Here is the controller action to set up an edit page:

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def edit
    @list = List.find(params[:id])
    render :edit
  end
end
```

Since we are only searching the database for the specific list we want to update (not making the update or inserting information into the database), we do NOT need to use strong parameters. We can safely pull the `id` from the `params`.

Here's our rendered view:

app/views/lists/edit.html.erb

``` prettyprint
<h1>Edit list</h1>

<% if @list.errors.any? %>
  <h3>Please fix these errors:</h3>
  <ul>
    <% @list.errors.full_messages.each do |message| %>
      <li><%= message %></li>
    <% end %>
  </ul>
<% end %>

<%= form_for @list do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.submit %>
<% end %>
```

If we go to *http://localhost:3000/lists/1/edit*, we can see our pre-populated form, ready for us to update the list. (If you are following along and the list with `id` 1 has been destroyed, choose another list.)

Notice that the view code is exactly the same for a form that creates a list versus one that updates a list. Let's check out the HTML the updating form generates:

``` prettyprint
<form class="edit_list" id="edit_list_1" action="/lists/1" accept-charset="UTF-8" method="post">
  <input name="utf8" type="hidden" value="&#x2713;" />
  <input type="hidden" name="_method" value="patch" />
  <input type="hidden" name="authenticity_token" value="xvH5oMgncW/AZAVhIh5pXWtPoMYbQ/BjllTGLufOQVthBTwzBadiY4x1ExI8Um/HO5C/nu5wbGa0MrZq4xTiBg==" />
  <label for="list_name">Name</label>
  <input type="text" value="fdsa" name="list[name]" id="list_name" />
  <input type="submit" name="commit" value="Update List" />
</form>
```

It submits to the URL `/lists/1`, and it includes `<input type="hidden" name="_method" value="patch" />` so that it is treated like a PATCH request. Other than that, it looks very similar to the `new` form.

`form_for` automatically detects if an object has been saved to the database. If the object hasn't been saved yet, `form_for` builds a form that makes a POST request. If the object has been saved, it adds the hidden field to fake the PATCH request. It also changes the text on the submit button accordingly: either *Create List* or *Update List*.

Now, let's write a controller action to update a list:

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def update
    @list= List.find(params[:id])
    if @list.update(list_params)
      redirect_to lists_path
    else
      render :edit
    end
  end

 private
  def list_params
    params.require(:list).permit(:name)
  end

end
```

*Note: The `private` method should be at the bottom of your controller code and only needs to be written once to be used by the `create` and `update` actions. Any code after private will not be accessible externally.*

### Partials

Part of the Ruby philosophy of development is "Don't Repeat Yourself", also known as DRY. Looking at the update form, we can see it shares code with the form for creating a new list. As we find repetitive code in our views, rather than repeat it over and over, we can write it once in what's called a **partial** view. Then, the partial view can be inserted over and over again into any view.

Let's see how to create partials for our error messages and forms in Rails.

Because we want the errors' partial to be available throughout our app (and not just for the `lists` views), we are going to put it in the *views/layouts* folder. In Sinatra, partials were not named any differently than regular ERB templates; but in Rails, we begin every partial with an underscore. For example, we'll use *\_errors.html.erb*, rather than *errors.html.erb*.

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

Here is the partial for the form - notice the naming of the file and how we render the errors page:

app/views/layouts/\_form.html.erb

``` prettyprint
<%= render "layouts/errors", :object => @list %>

<%= form_for @list do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.submit %>
<% end %>
```

We can update our `new` and `edit` views to look like this:

app/views/lists/new.html.erb

``` prettyprint
<h1>New list</h1>

<%= render "layouts/form" %>
```

app/views/lists/edit.html.erb

``` prettyprint
<h1>Edit list</h1>

<%= render "layouts/form" %>
```

### Delete a List

Now, the last thing we need to take care of is destroying a list. This is the route: `DELETE /lists/:id(.:format) lists#destroy`. Let's add a link to delete a list to our show page, along with adding a link to edit the list:

app/views/lists/show.html.erb

``` prettyprint
<h1><%= @list.name %></h1>

<p><%= link_to "Edit", edit_list_path(@list) %></p>
<p><%= link_to "Delete", list_path(@list),
                         :data => {:confirm => "You sure?",
                                   :method => "delete"} %></p>
```

Rails has some JavaScript that loads on every page (provided by the `jquery-rails` gem) that looks for these `:data` attributes. If it sees `:confirm` within a `:data` hash on a link or button, it will run a JavaScript `confirm()` before letting the request go through. If it sees `:method` within a `:data` hash on a link, it will "fake" a different method than GET and it will add `rel="nofollow"`, which tells search engines and other bots that might be crawling your page not to click the link. We don't want them going around deleting all of our data!

Here is the `destroy` controller action:

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def destroy
    @list = List.find(params[:id])
    @list.destroy
    redirect_to lists_path
  end
end
```

## Cheat sheet

**Sample edit action on lists controller:**

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def edit
    @list = List.find(params[:id])
    render :edit
  end
end
```

**Sample update action with strong parameters:**

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def update
    @list= List.find(params[:id])
    if @list.update(list_params)
      redirect_to lists_path
    else
      render :edit
    end
  end

 private
  def list_params
    params.require(:list).permit(:name)
  end

end
```

**Sample partial form with errors partial rendered:**

app/views/lists/\_form.html.erb

``` prettyprint
<%= render "layouts/errors", :object => @list %>

<%= form_for @list do |f| %>
  <%= f.label :name %>
  <%= f.text_field :name %>
  <%= f.submit %>
<% end %>
```

**Sample destroy action on lists controller:**

app/controllers/lists_controller.rb

``` prettyprint
class ListsController < ApplicationController
  def destroy
    @list = List.find(params[:id])
    @list.destroy
    redirect_to lists_path
  end
end
```

**Sample destroy code on view:**

app/views/lists/show.html.erb

``` prettyprint
<h1><%= @list.name %></h1>

<p><%= link_to "Edit", edit_list_path(@list) %></p>
<p><%= link_to "Delete", list_path(@list),
                         :data => {:confirm => "You sure?",
                                   :method => "delete"} %></p>
```
