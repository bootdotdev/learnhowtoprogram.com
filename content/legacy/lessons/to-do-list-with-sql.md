In this lesson, I totally glossed over something. These two code snippets do the exact same thing:

``` prettyprint
class Task
  def Task.all
  end
end
```

``` prettyprint
class Task
  def self.all
  end
end
```

When defining a method, `self` refers to the class that the method is being defined on.

In the real world, class methods are virtually always defined using `self` rather than the class name. We started out using the class name to provide clarity, but you've now graduated to getting to use `self`. :)

Also, you'll often compare two objects of a different class. In that case, you'll need some extra logic in your `==` method to make sure you don't get an `undefined method` error for the other class:

``` prettyprint
class Task
  def ==(another_task)
    self.class == another_task.class && self.name == another_task.name
  end
end
```

Now that we know how to use SQL in Ruby, let's build a to-do list app together. First, I'm going to create a folder called `to_do`, and create `spec` and `lib` folders inside it.

Before we start writing tests, we'll need to open psql, create a database name `to_do`, and make a table called `tasks` with a primary key and a `varchar` column called `name`:

``` prettyprint

  CREATE DATABASE to_do;
  \c to_do
  CREATE TABLE tasks (id serial PRIMARY KEY, name varchar);
```

The first thing I want to do is write a spec for `Task#initialize` so that it takes the task name as an argument. I also want to be able to get the name back. Here are the specs and the code:

task_spec.rb

``` prettyprint
require 'task'
require 'rspec'

describe Task do
  it 'is initialized with a name' do
    task = Task.new('learn SQL')
    task.should be_an_instance_of Task
  end

  it 'tells you its name' do
    task = Task.new('learn SQL')
    task.name.should eq 'learn SQL'
  end
end
```

task.rb

``` prettyprint
class Task
  def initialize(name)
    @name = name
  end

  def name
    @name
  end
end
```

Now, let's work on getting all of the tasks out of the database. To start off with, there shouldn't be any tasks in the database, so here's my test:

task_spec.rb

``` prettyprint
describe Task do
  it 'starts off with no tasks' do
    Task.all.should eq []
  end
end
```

You can see that `Task.all` will be similar to the `.all` methods we wrote before - but now, instead of adding objects to a class method, we'll be saving them to the database.

Now, I'm going to implement my `Task.all` method. Keeping in the sprit of BDD, I'm not even going to make it really query the database - I'm just going to return an empty array, and come back to this test later, after we've inserted some data:

``` prettyprint
class Task
  def self.all
    []
  end
end
```

When you start a method name with `self.`, it creates the method as a class method, rather than an instance method.

Now, let's make it so that we can save tasks to the database:

task_spec.rb

``` prettyprint
describe Task do
  it 'lets you save tasks to the database' do
    task = Task.new('learn SQL')
    task.save
    Task.all.should eq [task]
  end
end
```

This will force us to not only implement `Task#save`, but also to flesh out `Task.all`.

Here's my code to try to make our tests pass:

task.rb

``` prettyprint
require 'pg'

class Task
  def initialize(name)
    @name = name
  end

  def name
    @name
  end

  def self.all
    database = PG.connect({:dbname => 'to_do'})
    results = database.exec("SELECT * FROM tasks;")
    tasks = []
    results.each do |result|
      name = result['name']
      tasks << Task.new(name)
    end
    tasks
  end

  def save
    database = PG.connect({:dbname => 'to_do'})
    database.exec("INSERT INTO tasks (name) VALUES ('#{@name}');")
  end
end
```

Whoops, there's a problem when we run our tests:

``` prettyprint
expected: [#<Task:0x007fa273ae50e8 @name="learn SQL">]
     got: [#<Task:0x007fa273ae4378 @name="learn SQL">]
```

These objects have the same properties, but are different objects. Ruby doesn't know to treat them like they're the same. Here's another example of what's going on, in IRB:

``` prettyprint

  class Foo
  end
  foo1 = Foo.new
  foo2 = Foo.new
  foo1 == foo2
```

Let's write a failing test and then fix this.

task_spec.rb

``` prettyprint
describe Task do
  it 'is the same task if it has the same name' do
    task1 = Task.new('learn SQL')
    task2 = Task.new('learn SQL')
    task1.should eq task2
  end
end
```

I'll tell you why in a minute, but I'm going to just run this one test for now by specifying the filename and line number when I run Rspec:

``` prettyprint

  rspec spec/task_spec.rb:25
```

Of course, it's failing. Here's how to make it pass:

task.rb

``` prettyprint
class Task
  def ==(another_task)
    self.name == another_task.name
  end
end
```

This looks a little funny, but here's what's going on. When we say something like `5 == 5` or `foo1 == foo2`, this is just a shortcut for a method that looks like `5.==(5)` or `foo1.==(foo2)`. What we're doing with our `==(another_task)` method is *overwriting* the default Ruby `==` method with our own, that says that two `Task` objects are equivalent if they have the same name.

Now that we have that test passing, let's run our entire test suite again and see if we're green.

Uh-oh. More problems. This looks a bit strange - we have one too many tasks in each of our tests. Let's run our tests again - now we have two too many tasks. What's going on?

When we save something to the database, it's saved between tests. In fact, it's not deleted until we specifically delete it. This creates a couple problems. First, our tests won't pass, because data from old tests is messing up each new test. Second, the data from our test database will actually be used in our real app with our user interface.

What we need to do is set up a separate database for testing.

Let's create a new database called `to_do_test` with the same schema as the original `to_do` database. As a shortcut, we can copy our schema like this:

``` prettyprint

  CREATE DATABASE to_do_test WITH TEMPLATE to_do;
```

Now, instead of having the database connection initialized in each method of our code, let's just initialize it once. Here's how to implement this in `task_spec.rb`:

task_spec.rb

``` prettyprint
require 'rspec'
require 'pg'
require 'task'

DB = PG.connect({:dbname => 'to_do_test'})

describe Task do
  # tests are here
end
```

That `DB` thing is called a **constant**. A constant is a variable that's available everywhere in your program. They should be used very rarely, and generally only for application-wide configuration settings like the name of your database. Constants start with a capital letter and by convention have all upper-case names.

Let's change our user interface to initialize the `DB` constant as well:

to_do_list.rb

``` prettyprint
require 'pg'
require './lib/task'

DB = PG.connect({:dbname => 'to_do'})

def welcome
  puts "Welcome to the To Do list!"
  menu
end
```

Now, our user interface uses the `to_do` database, and our tests use the `to_do_test` database.

Next, after each test, we should delete the data it creates to make sure that our specs don't interfere with each other. Let's add this to our spec file, before our tests but after the database connection is established:

task_spec.rb

``` prettyprint
RSpec.configure do |config|
  config.after(:each) do
    DB.exec("DELETE FROM tasks *;")
  end
end
```

Each time we add a new table to our database, we'll just add another line in this configuration to clear that table as well.

Finally, we need to go back to our original code and change it to use the `DB` constant:

task.rb

``` prettyprint
class Task
  def self.all
    results = DB.exec("SELECT * FROM tasks;")
    tasks = []
    results.each do |result|
      name = result['name']
      tasks << Task.new(name)
    end
    tasks
  end

  def save
    DB.exec("INSERT INTO tasks (name) VALUES ('#{@name}');")
  end
end
```

Now, our tests are green.

Let's go through this again with a class and table for lists. First, we'll create a table for our lists in psql, and drop and re-recreate the test database with the new schema:

``` prettyprint

  CREATE TABLE lists (id serial PRIMARY KEY, name varchar);
  DROP DATABASE to_do_test;
  CREATE DATABASE to_do_test WITH TEMPLATE to_do;
```

Now, we'll write our basic tests for list:

list_spec.rb

``` prettyprint
require 'rspec'
require 'pg'
require 'list'

DB = PG.connect({:dbname => 'to_do_test'})

RSpec.configure do |config|
  config.after(:each) do
    DB.exec("DELETE FROM lists *;")
  end
end

describe List do
  it 'is initialized with a name' do
    list = List.new('Epicodus stuff')
    list.should be_an_instance_of List
  end

  it 'tells you its name' do
    list = List.new('Epicodus stuff')
    list.name.should eq 'Epicodus stuff'
  end

  it 'is the same list if it has the same name' do
    list1 = List.new('Epicodus stuff')
    list2 = List.new('Epicodus stuff')
    list1.should eq list2
  end
end
```

And the beginning of our model:

list.rb

``` prettyprint
class List
  def initialize(name)
    @name = name
  end

  def name
    @name
  end
end
```

Now, let's work on saving lists to the database and pulling them out:

list_spec.rb

``` prettyprint
describe List do
  it 'starts off with no lists' do
    List.all.should eq []
  end

  it 'lets you save lists to the database' do
    list = List.new('learn SQL')
    list.save
    List.all.should eq [list]
  end
end
```

list.rb

``` prettyprint
class List
  def self.all
    results = DB.exec("SELECT * FROM lists;")
    lists = []
    results.each do |result|
      name = result['name']
      lists << List.new(name)
    end
    lists
  end

  def save
    DB.exec("INSERT INTO lists (name) VALUES ('#{@name}');")
  end
end
```

Now, let's get the tasks and lists talking to each other. In my new version of this program, I'm going to require that a task belong to a list, and be initialized with the list ID:

task_spec.rb

``` prettyprint
describe Task do
  it 'is initialized with a name and a list ID' do
    task = Task.new('learn SQL', 1)
    task.should be_an_instance_of Task
  end

  it 'tells you its name' do
    task = Task.new('learn SQL', 1)
    task.name.should eq 'learn SQL'
  end

  it 'tells you its list ID' do
    task = Task.new('learn SQL', 1)
    task.list_id.should eq 1
  end

  it 'starts off with no tasks' do
    Task.all.should eq []
  end

  it 'lets you save tasks to the database' do
    task = Task.new('learn SQL', 1)
    task.save
    Task.all.should eq [task]
  end

  it 'is the same task if it has the same name and ID' do
    task1 = Task.new('learn SQL', 1)
    task2 = Task.new('learn SQL', 1)
    task1.should eq task2
  end
end
```

Before we work on our model, we need to add a column in our `tasks` table to store the `list_id`:

``` prettyprint

  ALTER TABLE tasks ADD list_id int;
```

Now, here's the updated `Task` model:

task.rb

``` prettyprint
class Task
  def initialize(name, list_id)
    @name = name
    @list_id = list_id
  end

  def name
    @name
  end

  def list_id
    @list_id
  end

  def self.all
    results = DB.exec("SELECT * FROM tasks;")
    tasks = []
    results.each do |result|
      name = result['name']
      list_id = result['list_id'].to_i # the information comes out of the database as a string
      tasks << Task.new(name, list_id)
    end
    tasks
  end

  def save
    DB.exec("INSERT INTO tasks (name, list_id) VALUES ('#{@name}', #{@list_id});")
  end

  def ==(another_task)
    self.name == another_task.name && self.list_id == another_task.list_id
  end
end
```

So far so good. But now we need to know what the ID is of each list we create. We can never know what ID we'll get back when we save to the database, since it increments each time. So our test will just make sure that the ID is an integer:

list_spec.rb

``` prettyprint
describe List do
  it 'sets its ID when you save it' do
    list = List.new('learn SQL')
    list.save
    list.id.should be_an_instance_of Fixnum # Fixnum is Ruby's name for integers below a certain very large size
  end
end
```

Now, we can make it pass:

list.rb

``` prettyprint
class List
  def save
    results = DB.exec("INSERT INTO lists (name) VALUES ('#{@name}') RETURNING id;")
    @id = results.first['id'].to_i
  end

  def id
    @id
  end
end
```

The last thing I want to do is be able to do with lists is get their IDs out when we query the database and create a new object. Here:

list_spec.rb

``` prettyprint
describe List do
  it 'can be initialized with its database ID' do
    list = List.new('Epicodus stuff', 1)
    list.should be_an_instance_of List
  end
end
```

Now, the tricky thing is that, when we make a brand new list and haven't saved it to the database, it doesn't have an ID yet. But when we read it out of the database and make a new object with it, it does have an ID. Here's how to handle this:

list.rb

``` prettyprint
class List
  def initialize(name, id=nil)
    @name = name
    @id = id
  end
end
```

Now, we'll need to modify our `List#==` and `List.all` methods to include IDs. But I'll leave that for you.

Okay, wow. That was a lot to cover. One final thing before we wrap up. Our spec files look really similar at the top - they both require most of the same files and gems, create a database connection, and set up RSpec to clean the database between test runs. Let's factor this functionality out into a file called `spec_helper.rb` that we'll require in both of our test files:

spec_helper.rb

``` prettyprint
require 'rspec'
require 'pg'
require 'list'
require 'task'

DB = PG.connect({:dbname => 'to_do_test'})

RSpec.configure do |config|
  config.after(:each) do
    DB.exec("DELETE FROM lists *;")
    DB.exec("DELETE FROM tasks *;")
  end
end
```

I've put the code for the entire project up on [Github](https://github.com/michaelrkn/to-do-sql) so that you can reference it, download it, and play around with it yourself.

## Cheat sheet

Use one database for running your program, and one database for running your specs.

Use psql to create and change databases.

Copy your development database schema to your test database:

``` prettyprint
CREATE DATABASE to_do_test WITH TEMPLATE to_do;
```

Use a `DB` constant for your database connection:

``` prettyprint
DB = PG.connect({:dbname => 'to_do'})
```

After each test, delete all the rows in all the databases in the test database:

``` prettyprint
RSpec.configure do |config|
  config.after(:each) do
    DB.exec("DELETE FROM tasks *;")
    DB.exec("DELETE FROM lists *;")
  end
end
```

Treat two tasks with the same properties as equivalent:

``` prettyprint
class Task
  def ==(another_task)
    self.name == another_task.name && self.id == another_task.id
  end
end
```

`.save` and `#all` methods:

``` prettyprint
class Task
  def self.all
    results = DB.exec("SELECT * FROM tasks;")
    tasks = []
    results.each do |result|
      name = result['name']
      id = result['id']
      tasks << Task.new(name, id)
    end
    tasks
  end

  def save
    DB.exec("INSERT INTO tasks (name) VALUES ('#{@name}') RETURNING id;")
    @id = results.first['id'].to_i
  end
end
```

Use a `spec_helper.rb` file to require gems and files, create the database connection, and clear the database between specs:

``` prettyprint
require 'rspec'
require 'pg'
require 'list'
require 'task'

DB = PG.connect({:dbname => 'to_do_test'})

RSpec.configure do |config|
  config.after(:each) do
    DB.exec("DELETE FROM lists *;")
    DB.exec("DELETE FROM tasks *;")
  end
end
```
