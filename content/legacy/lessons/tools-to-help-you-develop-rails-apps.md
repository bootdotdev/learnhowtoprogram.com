Here are some Railscasts you should familiarize yourself with:

- [Capybara and FactoryGirl](http://railscasts.com/episodes/275-how-i-test): Capybara uses a "headless browser" to let you write tests that visit pages on your site, click links, fill out forms, and test to make sure the content is correct and you don't get any errors. FactoryGirl lets you easily create objects in your tests. This Railscast also covers Guard, which I'd recommend you not try set up until you have some more experience (it can be extremely finicky and break a lot).
- [AJAX](http://railscasts.com/episodes/136-jquery-ajax-revised): add jQuery back into the mix and make your web pages more interactive.
- [Authentication with Devise](http://railscasts.com/episodes/209-devise-revised): do this when you're comfortable rolling your own authentication, so that you don't have to do it yourself for every app you build.
- [Authorization with CanCan](http://railscasts.com/episodes/192-authorization-with-cancan): make sure only certain users can do certain things. In the Railscast, ignore the bit on `load_and_authorize_resource` until you're a bit more advanced (and check it out in conjunction with Inherited Resource, below).

Here are some other important tools you might find useful:

- [Paperclip](https://github.com/thoughtbot/paperclip): a gem to help you upload files (like images).
- [Pagination](http://railscasts.com/episodes/51-will-paginate-revised): breaking down long lists of things into smaller chunks.
- [Poltergeist](http://railscasts.com/episodes/391-testing-javascript-with-phantomjs): let your integration tests work with JavaScript.
- [Faraday](https://github.com/lostisland/faraday): a gem for making HTTP requests (useful for APIs).
- [WebMock](https://github.com/bblimke/webmock): a gem to testing HTTP requests (so you can TDD your models that use APIs).
- [VCR](http://railscasts.com/episodes/291-testing-with-vcr): a gem to automatically stub API requests (useful for integration testing with APIs).
- [Textacular](https://github.com/textacular/textacular): a gem for full-text database search.

Here are some configuration approaches I'd suggest you adopt:

- [Better Errors](https://github.com/charliesome/better_errors): a gem that makes debugging in Rails easier.
- [Quiet assets](https://github.com/evrone/quiet_assets): suppress asset logs in development to make it easier to read your logs.
- [Lograge](https://github.com/roidrage/lograge): make production logs easier to read.
- [Unicorn](https://devcenter.heroku.com/articles/rails-unicorn): use a production-grade web server on Heroku.
- [config variables](https://devcenter.heroku.com/articles/config-vars): a system for storing API keys and other information without insecurely tracking them in your source code.

Here are some advanced techniques that you might find interesting and useful:

- [Nested model form](http://railscasts.com/episodes/196-nested-model-form-revised): have one form create multiple models.
- [Inherited Resources](http://railscasts.com/episodes/230-inherited-resources): DRY up your controller actions.
- [Queuing](http://www.sitepoint.com/comparing-ruby-background-processing-libraries-delayed-job/): move long-running tasks (e.g. sending emails, making API calls, uploading files) off of your web servers and into background tasks, so that they don't get in the way of web requests.
- [State machine](http://railscasts.com/episodes/392-a-tour-of-state-machines): an approach to managing the state of a model without a bunch of `if`s.

Here are some APIs you might find fun and useful:

- [Twilio](https://www.twilio.com/): an API for making and receiving phone calls and texts.
- [Stripe](https://stripe.com/): an API for payments.
