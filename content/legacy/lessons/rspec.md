RSpec recently had a big update, and the `.should` syntax was deprecated. Until I have time to update this lesson, we'll use the previous version of RSpec. You can install it by running `gem install rspec -v 2.99`.

Testing in Ruby is pretty similar to testing in JavaScript. Instead of Mocha and Chai, we'll use a tool called **RSpec** that has a very similar syntax.

Install RSpec by running `$ gem install rspec` from your terminal. A **RubyGem**, or just **gem**, is a package that includes Ruby libraries and/or programs. Usually, they provide some kind of functionality that isn't included in the Ruby core or standard library, but that is useful in many projects and so makes sense to share.

The `gem` program is used to manage your gems. Useful arguments include `install`, `uninstall`, `update`, and `list`.

Most gems are open source, which means that everybody has access to their source code. Github is the most common place to find their source code, and their Github README file is often the best place to start understand how to use a gem. You might take a quick look at [RSpec's Github page](https://github.com/rspec/rspec-core), although it will likely be mostly gibberish now; we'll take a closer look later.

RSpec has some nice color formatting that makes its results easier to read. You can tell it to use the color formatting every time you run the program, but it's easier to save it in a configuration file so that it's added every time for you. To do this, create a file called `.rspec` in your home directory, type `--color` in it, and save it.

Before we write our first test, we need to set a few things up. First, we'll make a new folder called `pig_latin` (notice that we use underscores instead of dashes with Ruby), and in that folder, another folder called `lib` and one called `spec`. In `lib`, we'll create a file called `pig_latin.rb`, and in `spec` create a file called `pig_latin_spec.rb`.

Now, in `pig_latin_spec.rb`, we'll type this code:

pig_latin_spec.rb

``` prettyprint
require('rspec')
require('pig_latin')

describe('pig_latin') do
  # eventually put specs here
end
```

The `require` method runs all of the code from a gem or another file. You might be wondering why you don't have to write `require('../lib/pig_latin')`, since `pig_latin.rb` isn't in the `spec` folder. Your computer has a list of folders it checks when you run a command; this list is called the PATH. RSpec automatically adds the `lib` folder to your path, so we can just `require` the filename without the relative path from the `spec` folder.

`describe` is just a method, and `'pig_latin'` is its argument. Then we're passing it a block that will eventually include our specs.

Now, we'll type this in `pig_latin.rb`:

pig_latin.rb

``` prettyprint
def pig_latin
  # eventually put code here
end
```

We're all set up: we have our folders, files, a `pig_latin` method, and the beginning of a spec file.

Now, in our terminal, let's run `$ rspec`. This will run all of the specs in the `spec` folder. It should tell you `No examples found.` and say `0 examples, 0 failures` in green.

Finally, we're ready to write our first test:

pig_latin_spec.rb

``` prettyprint
describe('pig_latin') do
  it("adds 'ay' to the end of words") do
    pig_latin('epicodus').should(eq('epicodusay'))
  end
end
```

The syntax is very similar to Chai. Here, `should` is a method, and its argument is `eq`. `eq` is also a method, and its argument is `'epicodusay'`.

Now, let's run `$ rspec spec/pig_latin_spec.rb` (or, as a shortcut, run `$ rspec` and every file in the `spec` folder will be run). We have a failing test: `wrong number of arguments(1 for 0)`. That's the error we want: we haven't told `pig_latin` that it should accept an argument yet. Let's make this test pass:

pig_latin.rb

``` prettyprint
def pig_latin(word)
  word + 'ay'
end
```

Let's go through one more TDD cycle together. First, the test:

``` prettyprint
describe('pig_latin') do
  it("moves a consonant at the beginning of a word to the end") do
    pig_latin('candy').should(eq('andycay'))
  end
end
```

The failure is `expected: "andycay", got: "candyay"`. Now, let's make it pass:

``` prettyprint
def pig_latin(word)
  if ['a', 'e', 'i', 'o', 'u'].include?(word[0])
    word + 'ay'
  else
    word[1..-1] + word[0] + 'ay'
  end
end
```

And we're green! Now, you know the basics of TDD with Ruby.

## Cheat sheet

Install RSpec: `$ gem install rspec`

Write a spec:

pig_latin_spec.rb

``` prettyprint
require('rspec')
require('pig_latin')

describe('pig_latin') do
  it("adds 'ay' to the end of words") do
    pig_latin('epicodus').should(eq('epicodusay'))
  end
end
```

Implement it:

pig_latin.rb

``` prettyprint
def pig_latin(word)
  word + 'ay'
end
```
