Watch this [Railscast on AJAX](http://railscasts.com/episodes/136-jquery-ajax-revised). Prepare for your applications to get awesomer.

Ryan uses a new Rails shortcut in his video that looks like this:

``` prettyprint
<%= render @incomplete_tasks %>
```

That little bit of code is a shortcut for this:

``` prettyprint
<% @incomplete_tasks.each do |task| %>
  <%= render 'task' %>
<% end %>
```

Whenever `render` is passed a collection of objects, it will render a partial with the same name as the class of the objects in the collection.

In order to write integration tests for features that use AJAX (or JavaScript of any sort), you'll need to use a Capybara driver that supports JavaScript - the default driver, Rack::Test, does not. Watch this [Railscast on PhantomJS](http://railscasts.com/episodes/391-testing-javascript-with-phantomjs) to see how to use the PhantomJS driver with Poltergeist for tests that use JavaScript. The video's examples are written in CoffeeScript; if you have a hard time following the code, reference the [CoffeeScript homepage](http://coffeescript.org/). When you use Poltergeist, you can't use `save_and_open_page`; instead, you can [take a screenshot](https://github.com/teampoltergeist/poltergeist#taking-screenshots-with-some-extensions).
