As we use more and more gems, and have more and more models in our apps, it will get increasingly tedious to require every gem and file individually. Fortunately there are some nice shortcuts for that.

Let's start with gems. We can actually use Bundler to require all of our gems automatically. Change this:

to_do.rb

``` prettyprint
require 'activerecord'
require 'pg'
```

in your app, and this:

spec_helper.rb

``` prettyprint
require 'activerecord'
require 'pg'
require 'rspec'
require 'shoulda-matchers'
```

in your `spec_helper.rb`, to simply this:

to_do.rb

``` prettyprint
require 'bundler/setup'
Bundler.require(:default)
```

Now, Bundler will `require` all of your gems for you.

But we have a lot of gems in our `Gemfile` that are just for testing. It will slow our app down if we load those every time we open the app. Let's use another feature of Bundler so that we only load the testing gems when we're testing. Change your `Gemfile` to look like this:

Gemfile

``` prettyprint
source 'https://rubygems.org'

gem 'activerecord'
gem 'active_record_migrations'
gem 'pg'

group :test do
  gem 'rspec'
  gem 'shoulda-matchers'
end
```

And change your `spec_helper.rb` to look like:

spec_helper.rb

``` prettyprint
require 'bundler/setup'
Bundler.require(:default, :test)
```

Now, gems in the `:test` group will only be loaded by `spec_helper`, not in your main program.

As for loading all your files automatically, add this code to your user interface:

to_do.rb

``` prettyprint
Dir[File.dirname(__FILE__) + '/lib/*.rb'].each { |file| require file }
```

`__FILE__` refers to the current file, and `File.dirname(__FILE__)` will give the current directory.

For our specs, we need to traverse up one level, so the code is just slightly different:

spec_helper.rb

``` prettyprint
Dir[File.dirname(__FILE__) + '/../lib/*.rb'].each { |file| require file }
```
