I forgot to mention in the video that you can set environmental variables on Heroku like this:

``` prettyprint
$ heroku config:set TWILIO_ACCOUNT_SID=YOUR_ACCOUNT_SID
```

One of the great things about how the web has evolved is that there are now thousands of services that you can program using HTTP requests. You'll often hear these services referred to as **web service APIs**, or simply **APIs**. API stands for **application programming interface**. API is a bit of an over-abbreviation for a web service API, because any time that you make a method on an object, you've made an API for it: methods are interfaces to objects that let you program them. But the common parlance is that, when talking about the web, API means a service that lets you program it by making HTTP requests.

Most modern APIs use a RESTful design. Just like a method is an API to an object, RESTful APIs make HTTP methods APIs to a URL. You're already familiar with this pattern: `GET /contacts` means to retrieve a list of all the contacts, `PUT /contacts/1` means to update contact \#1, etc. But now, we're going to start using other people's RESTful APIs. We'll start with [Twilio](https://www.twilio.com/), a service for making and receiving text messages and phone calls.

To start off learning about Twilio, read their [documentation on sending text messages](https://www.twilio.com/docs/api/rest/sending-messages). Towards the bottom, you'll see an example of how to use the Twilio Ruby library, but let's stick with making the requests manually, so that you know what it's doing under the hood. We'll use the [REST client](https://github.com/rest-client/rest-client) gem to make HTTP requests. Read the [examples in the README](https://github.com/rest-client/rest-client#usage-raw-url) to see the basic idea of how it works. Here's an example of how to send a text message using REST client:

``` prettyprint
> require 'rest_client'
> RestClient.post(
  'https://YOUR_ACCOUNT_SID:[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
  :Body => 'Hello world!',
  :To => '5038629187',
  :From => '5039463641'
)
```

`:Body`, `:To`, and `:From` are simply the Twilio parameters for the text message's sender, recipient, and actual message.

As for the URL, the part after the `@` is just the URL from the documentation. The `.json` extension tells Twilio to send the response back in JSON (as opposed to XML - JSON is much easier to work with). The part before the URL is the Twilio Account Sid and Auth Token. If you noticed in the RESTclient documentation, there was an example like this:

``` prettyprint
> RestClient.get 'https://user:[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
/private/resource'
```

The Account Sid maps to the user, and the Auth Token maps to the password. This authentication scheme of passing two tokens that represent a username and password is very common for APIs and is called **HTTP Basic Auth**.

When you create your own Twilio account, it will give you your own Account Sid and Auth Token. For testing purposes, don't overlook the [test credentials](https://www.twilio.com/user/account/developer-tools/test-credentials) and [magic numbers](https://www.twilio.com/docs/api/rest/test-credentials#test-sms-messages) that will let you test out sending messages for free. (Twilio gives you a \$20 credit when you sign up, but you can use that up pretty quickly!) In your apps, make sure that you store the credentials in environmental variables and not in your source code.

REST Client has another syntax that I think makes it a bit more clear what is going on:

``` prettyprint
> RestClient::Request.new(
    :method => :post,
    :url => 'https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
    :user => 'YOUR_ACCOUNT_SID',
    :password => 'YOUR_AUTH_TOKEN',
    :payload => { :Body => 'Hello world!',
                  :To => '5038629187',
                  :From => '5039463641' }
  ).execute
```

`:payload` refers to the request body.

Okay, so now we've made a request. What about the response? It looks something like this:

``` prettyprint
=> "{\"sid\": \"SMaae33aa216bd472bb11252938d6ac05a\", \"date_created\": null, \"date_updated\": null, \"date_sent\": null, \"account_sid\": \"YOUR_ACCOUNT_SID\", \"to\": \"+15038629187\", \"from\": \"+15039463641\", \"body\": \"Hello world!\", \"status\": \"queued\", \"num_segments\": null, \"num_media\": \"0\", \"direction\": \"outbound-api\", \"api_version\": \"2010-04-01\", \"price\": null, \"price_unit\": \"USD\", \"uri\": \"/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages/SMaae33aa216bd472bb11252938d6ac05a.json\", \"subresource_uris\": {\"media\": \"/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages/SMaae33aa216bd472bb11252938d6ac05a/Media.json\"}}"
```

This is pretty hard to see what's going on, but that's because it's all one line. The response is in the **JSON** format, which stands for **JavaScript Object Notation**. The JSON format looks an awful lot like objects in JavaScript and hashes in Ruby. In fact, it's trivial to convert a JSON response into a Ruby hash. Let's make a request again and save the response:

``` prettyprint
> response = RestClient::Request.new(
    :method => :post,
    :url => 'https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
    :user => 'YOUR_ACCOUNT_SID',
    :password => 'YOUR_AUTH_TOKEN',
    :payload => { :Body => 'Hello world!',
                  :To => '5038629187',
                  :From => '5039463641' }
  ).execute
```

Now, we can parse the response using the Ruby JSON library:

``` prettyprint
> parsed_response = JSON.parse(response)
=> {"sid"=>"SM0025dc49bcc2476b8b25043df36bfdf4", "date_created"=>nil, "date_updated"=>nil, "date_sent"=>nil, "account_sid"=>"YOUR_ACCOUNT_SID", "to"=>"+15038629187", "from"=>"+15039463641", "body"=>"Hello world!", "status"=>"queued", "num_segments"=>nil, "num_media"=>"0", "direction"=>"outbound-api", "api_version"=>"2010-04-01", "price"=>nil, "price_unit"=>"USD", "uri"=>"/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages/SM0025dc49bcc2476b8b25043df36bfdf4.json", "subresource_uris"=>{"media"=>"/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages/SM0025dc49bcc2476b8b25043df36bfdf4/Media.json"}}
> parsed_response['status']
=> "queued"
```

The hash that's returned is really easy to work with in Ruby. You can see that when we access the `'status'` key, that the message was queued, which for Twilio, means that it was successful. (Twilio doesn't send out messages immediately, but queues them and usually sends them out within a matter of seconds.) In this case, we don't really need to do anything with what we got back, but in other situations, you may use the response to initialize an object. For example, we might have a `Message` class:

``` prettyprint
class Message
  def initialize(attributes)
    @to = attributes['to']
    @from = attributes['from']
    @body = attributes['body']
    @status = attributes['status']
  end
end
```

And then, maybe we want to get all of the text messages we've ever sent:

``` prettyprint
> response = RestClient::Request.new(
    :method => :get,
    :url => 'https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
    :user => 'YOUR_ACCOUNT_SID',
    :password => 'YOUR_AUTH_TOKEN'
  ).execute
> parsed_response = JSON.parse(response)
> messages_data = parsed_response['messages']
> messages = messages_data.map { |data| Message.new(data) }
```

Now we've got all of the message information stored in objects, where they're nice and easy to work with.

Let's make a Rails app where users can send texts to their friends. We'll create a new Rails app, add the `'rest_client'` gem to the `Gemfile` and then create a `Message` model:

app/models/message.rb

``` prettyprint
class Message < ActiveRecord::Base
  before_create :send_message

private

  def send_message
    response = RestClient::Request.new(
      :method => :post,
      :url => 'https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
      :user => 'YOUR_ACCOUNT_SID',
      :password => 'YOUR_AUTH_TOKEN',
      :payload => { :Body => body,
                    :To => to,
                    :From => from }
    ).execute
  end
end
```

Now, we can make `new`, `create`, `show`, and `index` views and controller actions for messages. When a message is created, a text gets sent. Pretty sweet!

There are two huge flaws with our implementation, though. First, we have no tests! Second, we're storing our Account Sid and Auth Token in our code, which is not secure - for an open source project, you're leaving your credentials in plain sight to the world, and even in a closed-source project, it's very easy for contractors or disgruntled employees to walk off with access to services they shouldn't.

Let's tackle the second problem first. Generally, the best practice is to store sensitive information in **environmental variables**. Here's how to use environmental variables in our example app:

app/models/message.rb

``` prettyprint
class Message < ActiveRecord::Base
  before_create :send_message

private

  def send_message
    response = RestClient::Request.new(
      :method => :post,
      :url => "https://api.twilio.com/2010-04-01/Accounts/#{ENV['TWILIO_ACCOUNT_SID']}/Messages.json",
      :user => ENV['TWILIO_ACCOUNT_SID'],
      :password => ENV['TWILIO_AUTH_TOKEN'],
      :payload => { :Body => body,
                    :To => to,
                    :From => from }
    ).execute
  end
end
```

Now, we need to set the variables somewhere outside of our application. One way to do this is to store them in a `.env` file in your project directory:

.env

``` prettyprint
TWILIO_ACCOUNT_SID=YOUR_ACCOUNT_SID
TWILIO_AUTH_TOKEN=YOUR_AUTH_TOKEN
```

We need to make sure that Git doesn't track our `.env` file, by simply adding `.env` to the end of the `.gitignore` file.

Now, we need a way to load the variables from our `.env` file. There's a nice gem for that called [dotenv](https://github.com/bkeepers/dotenv):

Gemfile

``` prettyprint
group :development, :test do
  gem 'dotenv-rails'
  gem 'rspec-rails'
end
```

Now our app is secure. But how do we test it?

Let's start out on a new feature and test-drive it. Here's the spec:

spec/models/message_spec.rb

``` prettyprint
require 'rails_helper'

describe Message do
  it "doesn't save the message if twilio gives an error" do
    message = Message.new(:body => 'hi', :to => '1111111', :from => '5039463641')
    message.save.should be false
  end
end
```

Now, here's my code to make it pass:

app/models/message.rb

``` prettyprint
class Message < ActiveRecord::Base
  before_create :send_message

private

  def send_message
    begin
      response = RestClient::Request.new(
        :method => :post,
        :url => "https://api.twilio.com/2010-04-01/Accounts/#{ENV['TWILIO_ACCOUNT_SID']}/Messages.json",
        :user => ENV['TWILIO_ACCOUNT_SID'],
        :password => ENV['TWILIO_AUTH_TOKEN'],
        :payload => { :Body => body,
                      :To => to,
                      :From => from }
      ).execute
    rescue
      false
    end
  end
end
```

Returning `false` from a callback causes Active Record to stop saving it.

This is fine, but our tests run awfully slow now. That's because every test makes a call to Twilio, which takes far more time than running code locally on our machine. What we want to do is to **stub** out all of our external web requests, so that instead of actually making the request we can return sample data for use in our testing. It used to be really annoying to write out stubs for all of the HTTP calls our tests made, but now there's a gem called [VCR](https://github.com/vcr/vcr) that simply records every request that's made and what the response was, and then replays it back for subsequent tests.

To use VCR, add `vcr` and `webmock` to your `Gemfile`'s `test` group, and then add these lines your `rails_helper`:

spec/rails_helper.rb

``` prettyprint
VCR.configure do |c|
  c.cassette_library_dir = 'spec/cassettes'
  c.hook_into :webmock
  c.configure_rspec_metadata!
end
```

Now, whenever you have a spec that will make HTTP calls, simply tell it to use VCR like this:

spec/models/message_spec.rb

``` prettyprint
describe Message, :vcr => true do
...
```

The first time we run a spec with VCR, it will be slow, because VCR still has to make the request to record what happens. But subsequent test runs will be much faster!

Let's work on another feature:

spec/models/message_spec.rb

``` prettyprint
describe Message, :vcr => true do
  it 'adds an error if the to number is invalid' do
    message = Message.new(:body => 'hi', :to => '1111111', :from => '5039463641')
    message.save
    message.errors.messages[:base].should eq ["The 'To' number 1111111 is not a valid phone number."]
  end
end
```

Here's how we can make it pass:

app/models/message.rb

``` prettyprint
class Message < ActiveRecord::Base
  before_create :send_message

private

  def send_message
    begin
      response = RestClient::Request.new(
        :method => :post,
        :url => "https://api.twilio.com/2010-04-01/Accounts/#{ENV['TWILIO_ACCOUNT_SID']}/Messages.json",
        :user => ENV['TWILIO_ACCOUNT_SID'],
        :password => ENV['TWILIO_AUTH_TOKEN'],
        :payload => { :Body => body,
                      :To => to,
                      :From => from }
      ).execute
    rescue RestClient::BadRequest => error
      message = JSON.parse(error.response)['message']
      errors.add(:base, message)
      false
    end
  end
end
```

It's not always straightforward what format the response will come in, what classes different objects will be, and how to deal with all the different parts in here. I'd suggest watching the video to see how I approach it, but basically it boils down to a liberal dose of `binding.pry`.

There's one last problem we need to address. VCR records our requests and the responses in `spec/cassettes`, which we'll be checking into Git. But our Account Sid and Auth Token are in the requests and responses, and so will be recorded by VCR by default. Here's how we tell VCR to replace them with the text `<twilio account sid>` and `<twilio auth token>`:

spec/rails_helper.rb

``` prettyprint
VCR.configure do |c|
  c.cassette_library_dir = 'spec/cassettes'
  c.hook_into :webmock
  c.configure_rspec_metadata!
  c.filter_sensitive_data('<twilio account sid>') { ENV['TWILIO_ACCOUNT_SID'] }
  c.filter_sensitive_data('<twilio auth token>') { ENV['TWILIO_AUTH_TOKEN'] }
end
```

The block is the text to match and replace, the argument is the text to replace it with.

Now, if we delete the `spec/cassettes` folder and run our specs again, VCR will scrub out our sensitive information.

## Cheat sheet

Use [REST client](https://github.com/rest-client/rest-client) to make HTTP requests.

Example request:

``` prettyprint
response = RestClient.post(
  'https://YOUR_ACCOUNT_SID:[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
  :Body => 'Hello world!',
  :To => '5038629187',
  :From => '5039463641'
)
```

Alternate, easier-to-understand syntax:

``` prettyprint
response = RestClient::Request.new(
  :method => :post,
  :url => 'https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT_SID/Messages.json',
  :user => 'YOUR_ACCOUNT_SID',
  :password => 'YOUR_AUTH_TOKEN',
  :payload => { :Body => 'Hello world!',
                :To => '5038629187',
                :From => '5039463641' }
).execute
```

Turn the response into hashes and arrays:

``` prettyprint
parsed_response = JSON.parse(response)
```

Take sensitive info out of your app and replace it with environmental variables:

``` prettyprint
ENV['TWILIO_ACCOUNT_SID']
```

Set the environmental variables in a `.env` file:

``` prettyprint
TWILIO_ACCOUNT_SID=YOUR_ACCOUNT_SID
```

and on Heroku:

``` prettyprint
$ heroku config:set TWILIO_ACCOUNT_SID=YOUR_ACCOUNT_SID
```

Add the `dotenv-rails'` to your test and development groups in your `Gemfile`.

For testing, add `vcr` and `webmock` to your test group in your `Gemfile`, and these lines to your `rails_helper`:

spec/rails_helper.rb

``` prettyprint
VCR.configure do |c|
  c.cassette_library_dir = 'spec/cassettes'
  c.hook_into :webmock
  c.configure_rspec_metadata!
  c.filter_sensitive_data('<twilio account sid>') { ENV['TWILIO_ACCOUNT_SID'] } # example for filtering data
end
```

Enable VCR for a group of specs:

``` prettyprint
describe Message, :vcr => true do
...
```

or a particular spec:

``` prettyprint
it 'adds an error if the to number is invalid', :vcr => true do
...
```
