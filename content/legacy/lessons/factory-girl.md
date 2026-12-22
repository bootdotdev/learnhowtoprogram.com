Having done a decent amount of TDD by now, you might have noticed that your tests can become *brittle* - easy to break by making small changes. For example, if you change a model to validate new attributes, everywhere that you create an instance of that class in a test needs to be changed to reflect the new validations. (As you might be thinking, this brittleness boils down to your tests not being DRY.)

Let's learn about a tool called *Factory Girl* to help us here. Let's say we have a couple tests that look like this:

``` prettyprint
describe Task do
  it 'is private by default' do
    task = Task.create(:name => 'whatever')
    task.public?.should eq false
  end

  it 'converts the name to lowercase' do
    task = Task.create(:name => "FINAGLE THE BUFFALO")
    task.name.should eq "finagle the buffalo"
  end
end
```

Now, if we ever did something like add a priority and validate its presence, all of our tests would break. Let's use Factory Girl to prevent this from happening.

First, add the `factory`*`girl`*`rails` gem and create a file called `factories.rb` in your `spec` folder. Next, open `factories.rb` type:

factories.rb

``` prettyprint
FactoryGirl.define do
  factory(:task) do
    name('example task')
  end
end
```

Let's re-write our first spec to use Factory Girl:

``` prettyprint
describe Task do
  it 'is private by default' do
    task = FactoryGirl.create(:task)
    task.public?.should eq false
  end
...
```

Factory Girl creates a task based on the characteristics we defined in `factories.rb` that we can then use in our tests. Now, let's say we added that priority column. We can simply update our factory:

factories.rb

``` prettyprint
FactoryGirl.define do
  factory(:task) do
    name('example task')
    priority(1)
  end
...
```

And we don't need to change our tests.

Let's work on our second test:

``` prettyprint
...
  it 'converts the name to lowercase' do
    task = FactoryGirl.create(:task, :name => "FINAGLE THE BUFFALO")
    task.name.should eq "finagle the buffalo"
  end
end
```

Here, we've overwritten a default attribute of the factory by specifying it explicitly as a second argument. But we still get the power of being able to change other attributes in the factory without changing them everywhere else.

In lieu of a cheat sheet, you should start referring to README files. [Factory Girl's README](https://github.com/thoughtbot/factory_girl) links to their [Getting Started](https://github.com/thoughtbot/factory_girl/blob/master/GETTING_STARTED.md) page; the real good stuff begins at [Defining factories](https://github.com/thoughtbot/factory_girl/blob/master/GETTING_STARTED.md#defining-factories). There's a lot there; make sure you don't miss the sections on associations and sequences.
