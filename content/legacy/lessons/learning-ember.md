Learning Ember is about as difficult as learning Rails, so be prepared to sink some good time into it.

To start out with, watch and follow along with the [Ember Guide screencast](http://emberjs.com/guides/) of how to build a standalone Ember app, without Rails.

Next, go through the Railscast series: start with building a [standalone Ember app](http://railscasts.com/episodes/408-ember-part-1), then learn how to [create a JSON API in Rails](http://railscasts.com/episodes/409-active-model-serializers), and finally how to [use Ember with Rails](http://railscasts.com/episodes/410-ember-part-2).

Finally, follow along with the [Ember To Do demo](http://emberjs.com/guides/getting-started/planning-the-application/) app, but do it in a Rails application with the `ember-rails` gem. After you finish, build out the Rails backend with the same model and attribute names as the Ember app. Remove the fixture data and the line with the `ApplicationAdapter`, and your app will use Ember Data as its adapter by default. If you set everything up correctly, your Ember app will automatically sync with your Rails app!

When you're ready to add authentication, use the [Ember.SimpleAuth](https://github.com/simplabs/ember-simple-auth) library, and check out the [demo for integrating with Rails](https://github.com/ugisozols/ember-simple-auth-rails-demo) to see how to build out the server side.
