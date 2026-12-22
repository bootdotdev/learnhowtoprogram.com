Most web apps need to send emails at some point. Rails has a built-in system for sending emails called Action Mailer. Watch the [Action Mailer Railscast](http://railscasts.com/episodes/61-sending-email-revised).

The Railscast shows how to use Gmail as an SMTP server, which is a hack that you shouldn't really use. Instead, in development, try the [letter_opener](https://github.com/ryanb/letter_opener) gem. For actually sending emails in production, [Mailgun](http://www.mailgun.com/) is a popular service with a generous free tier, and Heroku has [instructions on how to set up Mailgun](https://devcenter.heroku.com/articles/mailgun) easily.

The Railscast also tells you to initiate email sending from the controller. I strongly prefer to initiate email sending from the model. Read this blog post on [sending emails from the model](http://www.robbyonrails.com/articles/2009/11/16/sending-email-controllers-versus-models), as well as the link to DHH's response at the bottom.

Make sure you test that your model sends an email. Here's a simple approach:

spec/models/user_spec.rb

``` prettyprint
describe User do 
  it "sends an email when the user is created" do
    user = FactoryGirl.create(:user)
    ActionMailer::Base.deliveries.last.to.should eq [user.email]
  end
end
```
