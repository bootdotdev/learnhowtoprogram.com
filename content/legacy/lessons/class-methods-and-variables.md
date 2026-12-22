I've added a paragraph at the end with extra explanation about the distinction between class and instance methods.

Note that class variables are scoped to all class and instance methods of the class in which they are defined.

As a reminder, each class should go in its own file, as should each set of specs for a class.

There's a bit of code I don't like from the To Do List example I gave you:

``` prettyprint
# ...
@list = []
# ...
@list << Task.new(user_description)
```

The job of my user interface should be to, well, interface with my user. But keeping track of all my tasks is really program logic, not user interface. And what if I want to get all of the tasks sorted by, say, due date? I'd have to put that logic in my user interface. This logic should really be in a model.

But where? It doesn't make sense to write an instance method like:

``` prettyprint
class Task
  def all
    # do something to return all tasks
  end
end
```

There's no way for all the instances to know about each other, and it doesn't make sense to ask one instance to return all of the other tasks.

Instead, we'll use a **class method**. Here's a spec showing what I'd like our method to look like:

``` prettyprint
describe Task do
  describe '.all' do
    it 'is empty at first' do
      Task.all.should eq []
    end
  end
end
```

Class methods get called on the class itself, rather than on an instance. They're useful when you want to do something that involves more than one instance, or to create some functionality that has to do with the class rather than any individual instance.

Here's how to write the class method:

``` prettyprint
class Task
  def Task.all
    []
  end
end
```

Now, how do we get new tasks into the array that `Task.all` returns? Let's make a `save` method that adds a task to the array:

``` prettyprint
require 'task'
require 'rspec'

describe Task do
  describe '#save' do
    it 'adds a task to the array of saved tasks' do
      test_task = Task.new('wash the lion')
      test_task.save
      Task.all.should eq [test_task]
    end
  end
end
```

When we write an instance method (in documentation, not in code), we write it like `ClassName#instance_method`; when we write a class method, we write it like `ClassName.class_method` (in both documentation and code). It's pretty common to extend that way of writing into our specs, which is why I write `describe '.all'` for the class method and `describe '#save'` for the instance method.

Okay, so we have our spec. Here's how to implement it:

``` prettyprint
class Task
  @@all_tasks = []

  def Task.all
    @@all_tasks
  end

  def save
    @@all_tasks << self
  end
end
```

A variable that starts with `@@` is a **class variable**; it's like a property that's saved on the class itself, rather than any particular instance. We start it off as an empty array, and then when we call `.save` on a task, we add it to the array.

We've also got that `self` keyword back in there, which refers to the instance that the method was called on.

Remember how, in JavaScript, when we started saving instances into an `all` property on the prototype, we had to clear the array between spec runs? We'll need to do this in Ruby, too. But because instance and class variables are scoped within the class where they were defined, we have to write a method to do this. Here's a spec for how it should work:

``` prettyprint
describe Task do
  describe '.clear' do
    it 'empties out all of the saved tasks' do
      Task.new('wash the lion').save
      Task.clear
      Task.all.should eq []
    end
  end
end
```

And the method:

``` prettyprint
class Task
  def Task.clear
    @@all_tasks = []
  end
end
```

Now, we can update our spec file to clear things out before each spec run:

``` prettyprint
describe Task do
  before do
    Task.clear
  end
```

New programmers often get confused about when to write a class method rather than an instance method. Here's an analogy I've found to be helpful. You can think of classes like a car factory, and instances like that cars the factory makes. Want to make a new car? That's the factory's job, so it should be a class method. Want to know what color a car is? That's about a particular car, so it should be an instance method. Want to know how many cars have been made? The factory creates the cars, so it knows how many have been made; any individual car doesn't know how many other cars have been made. Want to know how many green cars were made? Again, the factory knows about all of the cars, so it knows how many green cars were made. Want to change or destroy a car? That's about a particular car, so it should be an instance method.

## Cheat sheet

Use a class method when you want to do something that involves more than one instance (or, rarely, no instances at all).

Define a class method called `something`:

``` prettyprint
class Whatever
  def Whatever.something
    # do something
  end
end
```

Define a class variable using `@@` at the beginning:

``` prettyprint
class Whatever
  @@my_class_variable = []
end
```

Some useful class methods:

``` prettyprint
class Task
  @@all_tasks = []

  def Task.all
    @@all_tasks
  end

  def Task.clear
    @@all_tasks = []
  end
end
```

Class variables can be accessed by instance methods:

``` prettyprint
class Task
  @@all_tasks = []

  def save
    @@all_tasks << self
  end
end
```
