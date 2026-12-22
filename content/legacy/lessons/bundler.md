We're using a fair number of Gems now: Active Record and the Postgres adaptor for our actual application, Rake and Active Record Migrations for developing our app, and Rspec and Shoulda for testing. We need a clear way to communicate to other developers we might be working with which gems we're using, which versions of those gems, and where they are needed. Fortunately, there's a gem to help us manage our gems. Let's install `bundler`, then create a file called `Gemfile` in our project directory and type:

``` prettyprint
source 'https://rubygems.org'

gem 'activerecord'
gem 'pg'
gem 'rake'
gem 'rspec', '~> 2.99'
gem 'active_record_migrations'
```

Now, if we run `$ bundle install`, Bundler will install all of these gems. In the future, instead of installing them directly with the `$ gem` command, you should install them this way with Bundler. The default argument to `bundle` is `install`, so most developers don't bother including it and just run `bundle`.

When you run Bundler for the first time for a project, it creates a `Gemfile.lock` file. If we open it up, we see all of the gems from our `Gemfile`, as well as the gems they depend on, and their versions. This way, if a new version of, say, Active Record is released, but you aren't ready to upgrade yet, you don't have to worry about a new developer coming onto the project and getting the latest version, when you want an older one.

In `Gemfile.lock`, you can see that the dependencies are written like `activesupport (= 4.0.0)`, with version numbers preceded by an operator in parentheses. All of the operators are pretty self-explanatory, except `~>`, which is called the **pessimistic operator**. In my `Gemfile.lock`, I have an entry that looks like `rspec-core (~> 2.14.0)`. This means I can use any version of Rspec core that's greater than 2.14.0, but less than 2.15.0. In other words, the last digit can increase, but none of the other ones. Gems typically use a versioning format in which the first number indicates a major release that makes incompatible changes (for Rspec core, this is version 2), the second number is a minor release that adds new functionality but doesn't break anything (the 14th release of Rspec 2), and the third number is for bug fixes. This numbering scheme is called **semantic versioning**, and you can [read more about it](http://semver.org/) if you wish.

When you want to update your gems, you can run `$ bundle update` to update everything. Generally, this is a bad idea, and you should only update one gem at a time with `$ bundle update gem_name`, and then run your specs before updating any other gems. This way, if a gem update breaks something, you'll know which gem caused the damage and be able to go back and fix the problem before moving on to the next gem.

Often, developers will specify versions in their `Gemfile` itself, like this:

``` prettyprint
source 'https://rubygems.org'

gem 'activerecord', '4.0.0'
gem 'pg', '~> 0.17.0'
gem 'rake', '>= 10.1.0'
gem 'rspec', '~> 2.14.1'
```

There's no universally-agreed on rule about how to choose whether and which operators to use in your `Gemfile`. I personally prefer not to specify version numbers in my `Gemfile`, unless I specifically need an older version (such as with RSpec), as `Gemfile.lock` takes care of versioning. However, this requires your team to be in agreement not to run `bundle update` without carefully testing each gem to update.

You might be wondering about what would happen if you have a two projects on the same computer that used different versions of, say, Rspec. When you run `$ rspec`, how does your system know which one to use? There's a nice little gem that takes care of this: just install `gem install rubygems-bundler` and Ruby will automatically run the version specified in the Gemfile of the project directory you're in. If you already have some gems installed, or if you ever get an error about using the wrong gem version, just run `$ gem regenerate_binstubs`.

## Cheat sheet

Put a filed called `Gemfile` in your project directory.

List your gems:

``` prettyprint
source 'https://rubygems.org'

gem 'activerecord'
gem 'pg'
gem 'rake'
gem 'rspec'
gem 'active_record_migrations'
```

Run `$ bundle install` to install them (or just `bundle` for short).

Bundler creates a `Gemfile.lock` file with the gems' dependencies and their versions.

To update a gem, run `bundle update gem_name`, or `bundle update` to update all of them.

Install `rubygems-bundler` to make sure the right version of a gem is run from the command line.

Run `$ gem regenerate_binstubs` if you get an error about using the wrong version of a gem.
