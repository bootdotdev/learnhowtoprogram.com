A couple things I glossed over in this lesson:

Association methods like `belongs_to(:list)` work similarly to `attr_reader(:whatever)` - they're a method that's run when the class is loaded that dynamically create methods on instances of the class. In this case, `belongs_to(:list)` creates a `#list` method that returns the list that the particular task instance belongs to. In other words, if a task has `list_id` of 5, the `Task#list` method will return the list with ID 5.

Active Record requires that your class names be the singular form of your table names, and that your file names be the lower-snake-case form of your class names. For example, a `CuteKitten` class would be backed by the `cute_kittens` table and be in a file called `cute_kitten.rb`.

A class method that returns an Active Record query result is often called a **scope**.

I've removed shoulda-matchers from the text in favor of writing out the tests by hand. If you're watching the video, check out how the text or cheat sheet to see how the tests can be written out without shoulda.

General advice: We're moving from writing everything out explicitly ourselves to using pre-built tools that do a huge amount of work for us. Your job as a programmer has just shifted: instead of figuring out a good solution to a problem with a relatively straightforward toolset (e.g. Ruby and SQL), you need to figure out how to leverage existing very well-built but often poorly-documented tools to solve your problems for you. Documentation and search engines are your new best friends.

I'm going to re-purpose the interface from our old To-do app for this project. Here it is, with a couple changes to suit Active Record:

to_do_list.rb

``` prettyprint
require 'active_record'
require './lib/task'

database_configurations = YAML::load(File.open('./db/config.yml'))
development_configuration = database_configurations['development']
ActiveRecord::Base.establish_connection(development_configuration)

def welcome
  puts "Welcome to the To Do list!"
  menu
end

def menu
  choice = nil
  until choice == 'e'
    puts "Press 'a' to add a task, 'l' to list your tasks, or 'd' to mark a task as done."
    puts "Press 'e' to exit."
    choice = gets.chomp
    case choice
    when 'a'
      add
    when 'l'
      list
    when 'e'
      puts "Good-bye!"
    else
      puts "Sorry, that wasn't a valid option."
    end
  end
end

def add
  puts "What do you need to do?"
  task_name = gets.chomp
  task = Task.new({:name => task_name, :done => false})
  task.save
  puts "'#{task_name}' has been added to your To Do list."
end

def list
  puts "Here is everything you need to do:"
  tasks = Task.all
  tasks.each { |task| puts task.name }
end

welcome
```

At the top, I've opened the `db/config.yml` file and parsed it into a hash of hashes, taken out the hash with the configuration for the development database, and used it for configuring Active Record's database connection.

Now that we have a database and a table for our tasks, let's create a model. Create a file in `lib` called `task.rb` and type the following code:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
end
```

And... that's it. Run your interface and try adding and listing tasks. It works! Well, that was ridiculously easy.

You might be thinking that we should have written some tests for the `Task.new`, `Task#save`, `Task#name`, and `Task.all` methods. We actually shouldn't. Those methods are provided by Active Record, and Active Record is already very well-tested. It's a waste of time to test other people's code if it's already been tested (and if it hasn't, you should write tests for their code directly, outside of the scope of your own code).

Let's write the user interface for marking a task as done:

to_do_list.rb

``` prettyprint
def mark_done
  puts "Which of these tasks would you like to mark as done?"
  Task.all.each { |task| puts task.name }

  done_task_name = gets.chomp
  done_task = Task.where({:name => done_task_name}).first
  done_task.update({:done => true})
end
```

If you guessed that ActiveRecord already supplies every one of these methods on `Task` and its instances, you guessed correctly. Seriously. There's nothing we need to do to the model. This code already works.

To update a database record, `update` accepts a hash just like the `new` class method and updates the database record accordingly.

We're going to add a few features beyond what the `Task` model gets by inheriting from `ActiveRecord::Base`, but before we do that, we need to set up our testing environment. First, let's create a `spec_helper` like this:

spec_helper.rb

``` prettyprint
require 'active_record'
require 'rspec'

ActiveRecord::Base.establish_connection(YAML::load(File.open('./db/config.yml'))["test"])

RSpec.configure do |config|
  config.after(:each) do
    Task.all.each { |task| task.destroy }
  end
end
```

I've refactored the connection to our database (the test database, in this case) onto one line and used Active Record to clean up the database instead of raw SQL.

Now, we need to prepare our test database. When we run `rake db:migrate`, it only migrates our development database. You should make a habit of also always preparing your test database after you run a migration, by running `rake db:test:prepare`, which will create a test database using your `schema.rb`. Go ahead and prepare your test database now.

Currently, we're listing all of our tasks with `Task.all`. But we should probably only list tasks that are not yet done; perhaps later we can create a feature to list finished tasks in another part of our program. Let's start by changing our UI:

to_do_list.rb

``` prettyprint
def list
  puts "Here is everything you need to do:"
  Task.not_done.each { |task| puts task.name }
end
```

Now, let's add a `task_spec.rb` like this:

task_spec.rb

``` prettyprint
require 'spec_helper'

describe Task do
  it 'can return the not done tasks' do
    not_done_tasks = (1..5).to_a.map { |number| Task.create(:name => "task #{number}", :done => false) }
    done_task = Task.create({:name => "done task", :done => true})
    Task.not_done.should eq not_done_tasks
  end
end
```

Now, run RSpec. You should get an error that includes *undefined method \`not*done'\_ in it. Now, let's implement that method. Open up `task.rb` and type:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  def self.not_done
    where({:done => false})
  end
end
```

RSpec should be green now.

The `where` method is pretty flexible. It generates a SQL *WHERE* statement from a variety of inputs, including a hash (as shown above), a string of raw SQL, or a combination of raw SQL and Ruby code. As usual, you should take a look at the [Rails Guide on querying conditions](http://guides.rubyonrails.org/active_record_querying.html#conditions) at some point, as well as the [API documentation on query methods](http://api.rubyonrails.org/classes/ActiveRecord/QueryMethods.html), so that you can have a good idea of the full range of features Active Record provides. One very important querying method you'll use quite a bit is `find`, which lets you retrieve an object from the database with its primary key ID:

``` prettyprint
Task.find(1)
```

This would return the task with ID of 1.

Finally, let's end this guide through Active Record by adding a new feature for our to-do app: the ability to have multiple lists. I'll leave it to you to create the user interface after we build the model.

When I start building a new model, I often like to start by creating my class that inherits from Active Record, a spec file that includes just an empty `describe` block, update my `spec_helper.rb` to require the file containing my new class, and then generate a migration. That way, I have everything set up from the beginning, and if I need to use the class in the migration, it's ready to go for me. Let's go ahead and do all of that now for a List class, and then type the following in your migration:

20121229023145_create_lists.rb

``` prettyprint
class CreateLists < ActiveRecord::Migration
  def change
    create_table :lists do |t|
      t.column :name, :string

      t.timestamps
    end

    add_column :tasks, :list_id, :integer
  end
end
```

Don't forget to run your migration and prepare your test database!

Now that we've got a table to store our lists and a column to store which list a task belongs to, we need to tell Active Record about the relationship between these classes. First, let's write a test. There's a gem called `shoulda-matchers` which makes testing Active Record really easy - install it and add `require 'shoulda-matchers'` to your `spec_helper.rb`. Then, we'll write our test:

list_spec.rb

``` prettyprint
describe List do
  it "has many tasks" do
    list = List.create({:name => "list"})
    task1 = Task.create({:name => "task1", :list_id => list.id})
    task2 = Task.create({:name => "task2", :list_id => list.id})
    list.tasks.should eq [task1, task2]
  end
end
```

Now, let's make it pass:

list.rb

``` prettyprint
class List < ActiveRecord::Base
  has_many(:tasks)
end
```

This gives us the ability to run code like this:

``` prettyprint
list = List.new({:name => 'Epicodus stuff'})
list.tasks.new({:name => 'learn Active Record'})
list.tasks.new({:name => 'pair with somebody new'})
list.save
list.tasks
```

The `list.tasks` and `list.tasks.new` methods are automatically created by Active Record just by adding `has_many :tasks` to the `List` class. Crazy, huh?

Let's do something similar with the `Tasks` model:

task_spec.rb

``` prettyprint
describe Task do
  it "belongs to a list" do
    list = List.create({:name => "list"})
    task = Task.create({:name => "task", :list_id => list.id})
    task.list.should eq list
  end
end
```

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  belongs_to(:list)
end
```

Now, we can go in the other direction:

``` prettyprint
list = List.new({:name => 'Epicodus stuff'})
task = list.tasks.new({:name => 'learn Active Record'})
list.save
task.list
```

At some point, you should take a look at the Rails Guide on [Active Record associations](http://guides.rubyonrails.org/association_basics.html) and the [Rails API documentation on associations](http://api.rubyonrails.org/classes/ActiveRecord/Associations/ClassMethods.html) to learn more about what you can do with these tools.

That's it for our brief tour of Active Record. Isn't it amazing how much Active Record lets you do with so little work?

## Cheat sheet

Connect to your database with Active Record (change `'development'` to `'test'` for `spec_helper.rb`):

``` prettyprint
require 'active_record'

database_configurations = YAML::load(File.open('./db/config.yml'))
development_configuration = database_configurations['development']
ActiveRecord::Base.establish_connection(development_configuration)
```

Create a database-backed class with Active Record:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
end
```

Clear your test database between specs:

spec_helper.rb

``` prettyprint
RSpec.configure do |config|
  config.after(:each) do
    Task.all.each { |task| task.destroy }
  end
end
```

Add a scope:

``` prettyprint
def self.not_done
  where({:done => false})
end
```

Find an entry by its ID:

``` prettyprint
Task.find(1)
```

Create a one-to-many association between your models. First on the "one" side:

list_spec.rb

``` prettyprint
describe List do
  it "has many tasks" do
    list = List.create({:name => "list"})
    task1 = Task.create({:name => "task1", :list_id => list.id})
    task2 = Task.create({:name => "task2", :list_id => list.id})
    list.tasks.should eq [task1, task2]
  end
end
```

list.rb

``` prettyprint
class List < ActiveRecord::Base
  has_many(:tasks)
end
```

so you can run:

``` prettyprint
list = List.new({:name => 'Epicodus stuff'})
list.tasks.new({:name => 'learn Active Record'})
list.tasks.new({:name => 'pair with somebody new'})
list.save # saves list and associated tasks
list.tasks # returns collection of associated tasks
```

Then on the "many" side:

task_spec.rb

``` prettyprint
describe Task do
  it "belongs to a list" do
    list = List.create({:name => "list"})
    task = Task.create({:name => "task", :list_id => list.id})
    task.list.should eq list
  end
end
```

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  belongs_to(:list)
end
```

so you can run:

``` prettyprint
list = List.new({:name => 'Epicodus stuff'})
task = list.tasks.new({:name => 'learn Active Record'})
list.save
task.list # returns list
```

- [Rails Guide on querying conditions](http://guides.rubyonrails.org/active_record_querying.html#conditions)
- [Rails API documentation on query methods](http://api.rubyonrails.org/classes/ActiveRecord/QueryMethods.html)
- [Rails Guide on Active Record associations](http://guides.rubyonrails.org/association_basics.html)
- [Rails API documentation on associations](http://api.rubyonrails.org/classes/ActiveRecord/Associations/ClassMethods.html)
