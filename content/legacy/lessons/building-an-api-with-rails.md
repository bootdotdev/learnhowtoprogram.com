When you're trying out your API with RestClient, you might also take the opportunity to [learn how to use cURL](http://blogs.plexibus.com/2009/01/15/rest-esting-with-curl/), a very common command-line utility for making web requests.

So now you know how to use other sites' APIs; what about building your own? Turns out it's pretty trivial. Let's build an API for Wikipages. Here's how our controller looked, pre-API:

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
    @contact = Contact.new(contact_params)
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
    if @contact.update(contact_params)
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

private

  def contact_params
    params.require(:contact).permit(:name, :email, :phone)
  end
end
```

Let's start out our API by allowing our users to get a JSON representation of a single contact. Here's all we need to do to update our `show` action:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def show
    @contact = Contact.find(params[:id])

    respond_to do |format|
      format.html
      format.json { render :json => @contact }
    end
  end
end
```

When we make a request from the browser, it will by default behave the same as before, implicitly rendering `show.html.erb`. When we make a request that specifies the JSON format, either through a header or by adding the `.json` extension to the URL, it will render back a JSON representation of the object. (Internally, this calls the `.to_json` method on the object - check it out in the Rails console to see for yourself! Thanks, Active Record.)

We can check this out in the browser by visiting *http://localhost:3000/contacts/1.json*:

``` prettyprint
{"id":1,"name":"Jill","phone":"5035551212","email":"[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
"}
```

There's the JSON version. So easy!

The `index` action is similarly trivial:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all

    respond_to do |format|
      format.html
      format.json { render :json => @contacts }
    end
  end
end
```

There's no need to make JSON version of our `new` and `edit` actions, because an API needs to be pre-programmed as to what it should be submitting to the server.

Let's move on to another HTTP method: DELETE. Here's the updated `destroy` action:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def destroy
    @contact = Contact.find(params[:id])
    @contact.destroy

    respond_to do |format|
      format.html do
        flash[:notice] = "Contact deleted."
        redirect_to contacts_path
      end
      format.json { head :no_content }
    end
  end
end
```

`head :no_content` means to return the `200 OK` status with nothing in the response body.

We can't test this in the browser, but we can make a request using Rest Client to check it out:

``` prettyprint
> RestClient.delete('http://localhost:3000/contacts/3.json')
RestClient::UnprocessableEntity: 422 Unprocessable Entity
```

Uh-oh, what went wrong here? In our server logs, we can see that it says *Can't verify CSRF token authenticity*. CSRF is only useful for web browsers that have cookies, but when we have an API, we use API keys, not cookies. Rails's suggested way to handle this is to switch from raising an exception if there's no CSRF, to instead clearing any set cookies if there's no CSRF. Since APIs don't have cookies to begin with, this has no effect on them, but still protects users from CSRF, since any malicious requests that don't include the CSRF token will simply result in logging the user out of the site.

Here's how we make that change:

app/controllers/application_controller.rb

``` prettyprint
class ApplicationController < ActionController::Base
  # Prevent CSRF attacks by raising an exception.
  # For APIs, you may want to use :null_session instead.
  protect_from_forgery with: :null_session
end
```

Let's try our DELETE request again:

``` prettyprint
> RestClient.delete('http://localhost:3000/contacts/3.json')
=> ""
```

Got it!

Okay, let's work on `create`:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
    if @contact.save
      respond_to do |format|
        format.html do
          flash[:notice] = "Contact created."
          redirect_to contacts_path
        end
        format.json { render :json => @contact, :status => 201 }
      end
    else
      respond_to do |format|
        format.html { render 'new' }
        format.json { render :json => @contact.errors, :status => 422 }
      end
    end
  end
end
```

Here, if the record is saved successfully, we render back a JSON representation of it, and return the `201 Created` status back:

``` prettyprint
> response = RestClient.post('http://localhost:3000/contacts.json', :contact => {:name => 'sasha fierce'})
=> "{\"id\":16,\"name\":\"sasha fierce\",\"phone\":null,\"email\":null}"
```

If it's not saved successfully, we render a JSON representation of the errors, and return the `422 Unprocessable Entity` code. Rest Client will throw an exception when returned a 4xx response, so we'll catch it and return the error message:

``` prettyprint
> begin
    response = RestClient.post('http://localhost:3000/contacts.json', :contact => {:name => ''})
  rescue RestClient::UnprocessableEntity => error
    error.response
  end
=> "{\"name\":[\"can't be blank\"]}"
```

Finally, the `update` action looks pretty similar:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def update
    @contact = Contact.find(params[:id])
    if @contact.update(contact_params)
      respond_to do |format|
        format.html do
          flash[:notice] = "Contact updated."
          redirect_to contact_path(@contact)
        end
        format.json { head :no_content }
      end
    else
      respond_to do |format|
        format.html { render 'edit' }
        format.json { render :json => @contact.errors, :status => 422 }
      end
    end
  end
end
```

And that's 90% of what you need to know to make a RESTful JSON API!

One other important thing is choosing which attributes from your model get added to your JSON responses, in case there are certain things you don't want exposed to the outside world. Watch the [Railscast on ActiveModel Serializers](http://railscasts.com/episodes/409-active-model-serializers) to see how to do that.

And of course, you'll want to secure your API; there are a lot of different approaches to this, and the [Railscast on securing an API](http://railscasts.com/episodes/352-securing-an-api) will introduce you to a fairly straightforward, basic approach.

## Cheat sheet

Controller with JSON API:

app/controllers/contacts_controller.rb

``` prettyprint
class ContactsController < ApplicationController
  def index
    @contacts = Contact.all

    respond_to do |format|
      format.html
      format.json { render :json => @contacts }
    end
  end

  def new
    @contact = Contact.new
  end

  def create
    @contact = Contact.new(contact_params)

    if @contact.save
      respond_to do |format|
        format.html do
          flash[:notice] = "Contact created."
          redirect_to contacts_path
        end
        format.json { render :json => @contact, :status => 201 }
      end
    else
      respond_to do |format|
        format.html { render 'new' }
        format.json { render :json => @contact.errors, :status => 422 }
      end
    end
  end

  def show
    @contact = Contact.find(params[:id])

    respond_to do |format|
      format.html
      format.json { render :json => @contact }
    end
  end

  def edit
    @contact = Contact.find(params[:id])
  end

  def update
    @contact = Contact.find(params[:id])
    if @contact.update(contact_params)
      respond_to do |format|
        format.html do
          flash[:notice] = "Contact updated."
          redirect_to contact_path(@contact)
        end
        format.json { head :no_content }
      end
    else
      respond_to do |format|
        format.html { render 'edit' }
        format.json { render :json => @contact.errors, :status => 422 }
      end
    end
  end

  def destroy
    @contact = Contact.find(params[:id])
    @contact.destroy

    respond_to do |format|
      format.html do
        flash[:notice] = "Contact deleted."
        redirect_to contacts_path
      end
      format.json { head :no_content }
    end
  end

private

  def contact_params
    params.require(:contact).permit(:name, :email, :phone)
  end
end
```
