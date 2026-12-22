## CSRF

If you look at the HTML that `form_for` generates, you'll see that there are a few extra bits of code, among them:

``` prettyprint
<input name="authenticity_token" type="hidden" value="c6j4CiHdGCJ5NcjWXvEQXGIsjCbrKQ4zpJYcyhCWn9E=" />
```

This authenticity token protects against **cross-site request forgery**, or CSRF attacks. Here's how CSRF works:

1.  You log into your bank account at www.bank.com and a cookie is placed on your computer to identify you.
2.  You don't log out, and then you visit a chat board. The cookie remains on your computer.
3.  On the chat board, a malicious user named Evil Alice posts an image with this tag:

``` prettyprint
<img src="http://www.cutekittens.com/really_cute_cat.png" width="400" height="400" onload="$.post('http://www.bank.com/transfer?to=evil_alice&amount=1000000')"
```

When you view the page, loading the image silently triggers a POST request to your bank account, and your browser sends the cookie along with it, letting Evil Alice steal \$1,000,000 from your bank account.

To protect against this, Rails creates an unguessable string called an **authenticity token**. `form_for` automatically adds the token to your forms. And remember that `<%= csrf_meta_tags %>` in `application.html.erb`? That includes the token as well, so that when you make a JavaScript request (such as our `delete` links), it can pass along the token, too. Evil Alice doesn't know what this string is, so her requests will be rejected and you will be safe.

For CSRF protection to work, we have to turn it on. In our `ApplicationController`, we simply stop commenting out the line:

``` prettyprint
protect_from_forgery with: :exception
```

And now, we've protected our apps against CSRF attacks with no further work needed.

## Mass assignment

Now that you know the basics of Rails, there are many more great resources online that you can use. Wherever possible, I'm going to start directing you towards other material, so that you can get comfortable with other resources for continuing your learning. One amazing resource is [Railscasts](http://railscasts.com/). Start out by watching the [Railscast on mass assignment](http://railscasts.com/episodes/26-hackers-love-mass-assignment-revised); however, note that the solution it shows is for Rails 3, not Rails 4. There are a lot of Rails 3 apps still out there, so it's good to know how they work. Then, read this [blog post on strong parameters](http://blog.teamtreehouse.com/rails-4-strong-paremeters); **strong parameters** is Rails 4's way of dealing with mass assignment. Now that you're ready to use strong parameters, you can stop including `config.action_controller.permit_all_parameters = true` in `application.rb`.

By the way, the move from `attr_accessible` to strong parameters was the main change between Rails 3 and Rails 4.

## SQL injection

Read the [Rails guide on SQL injection](http://guides.rubyonrails.org/security.html#sql-injection).

# Cross-site scripting

First, watch an older [Railscast on cross-site scripting](http://railscasts.com/episodes/27-cross-site-scripting). You can stop watching this video at 3:32, because everything after that is out of date. Then, watch this newer [Railscast on XSS in Rails 3](http://railscasts.com/episodes/204-xss-protection-in-rails-3) (which also applies to Rails 4).
