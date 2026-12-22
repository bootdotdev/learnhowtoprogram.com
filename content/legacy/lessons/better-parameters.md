For the sake of clarity, I was a bit overly-verbose in how I wrote part of our controller actions. Check out this code:

``` prettyprint
@contact = Contact.new(:name => params[:name],
                       :phone => params[:phone],
                       :email => params[:email])
```

The key in the hash passed to `Contact.new` is the same as the key in the `params` hash. For example, `:name => params[:name]`. We can rewrite that as simply:

``` prettyprint
@contact = Contact.new(params)
```

The only problem with this is that sometimes other stuff gets included in the params that has nothing to do with the contact (such as `:method => :patch` when we're faking a PATCH request), and we don't want to pass that into `Contact.new`. The common Rails solution is to nest our params. We want them to come in looking like this:

``` prettyprint
{:contact => {:name => 'Eleanor',
              :phone => '1-800-WHITE-HOUSE',
              :email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
'
             }
}
```

And then to access the hash in the controller like this:

``` prettyprint
@contact = Contact.new(params[:contact])
```

To make the params come in that way, we need to change our forms from this:

``` prettyprint
<form action="/contacts/<%= @contact.id %>" method="post">
  <input name="_method" type="hidden" value="patch">
  <label for="contact_name">Name</label>
  <input id="contact_name" name="name" type="text" value="<%= @contact.name %>">
  <label for="contact_phone">Phone</label>
  <input id="contact_phone" name="phone" type="text" value="<%= @contact.phone %>">
  <label for="contact_email">Email</label>
  <input id="contact_email" name="email" type="text" value="<%= @contact.email %>">
  <button>Update contact</button>
</form>
```

to this (note the `name` attribute):

``` prettyprint
<form action="/contacts/<%= @contact.id %>" method="post">
  <input name="_method" type="hidden" value="patch">
  <label for="contact_name">Name</label>
  <input id="contact_name" name="contact[name]" type="text" value="<%= @contact.name %>">
  <label for="contact_phone">Phone</label>
  <input id="contact_phone" name="contact[phone]" type="text" value="<%= @contact.phone %>">
  <label for="contact_email">Email</label>
  <input id="contact_email" name="contact[email]" type="text" value="<%= @contact.email %>">
  <button>Update contact</button>
</form>
```

Rails will parse forms submitted with these names into a hash just like what we want.

Going forward, you should write all of your forms and controllers this way.
