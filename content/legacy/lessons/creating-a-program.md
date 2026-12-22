I've updated the user interface code to be a bit cleaner in the text and cheat sheet.

When writing tests with RSpec, Rubyists usually take the parentheses off the arguments to `describe`, `it`, `should`, and `eq`. Also, Rubyists usually leave the parentheses off `require`. For example:

``` prettyprint
require 'rspec'

describe "my_method" do
  it "does something awesome" do
    true.should eq true
  end
end
```

From now on, we'll write our code this way.

Now that we know how to create a class in Ruby, we can build programs like we did with JavaScript. Unlike JavaScript, however, Ruby can't be used in the web browser. So we have to stick to command-line based programs for the moment. (This will change when we get to Rails - hang tight!)

Let's start off by building a to do app. I'm going to keep it simple and just make a model for tasks that have a description. Here's my first test:

``` prettyprint
# spec/task_spec.rb

require 'rspec'
require 'task'

describe Task do
  it 'is initialized with a description' do
    test_task = Task.new('scrub the zebra')
    test_task.should be_an_instance_of Task
  end
end
```

And here's my class:

``` prettyprint
# lib/task.rb

class Task
  def initialize(description)
  end
end
```

Now, we need some way to get the description out again. Here's a test:

``` prettyprint
describe Task do
  it 'lets you read the description out' do
    test_task = Task.new('scrub the zebra')
    test_task.description.should eq 'scrub the zebra'
  end
end
```

And the class:

``` prettyprint
class Task
  def initialize(description)
    @description = description
  end

  def description
    @description
  end
end
```

Now, we need a user interface. This should go in its own file, such as `to_do.rb`, and in the project directory (not in `lib` or `spec`). Here's a simple example:

``` prettyprint
require './lib/task'

@list = []

def main_menu
  loop do
    puts "Press 'a' to add a task or 'l' to list all of your tasks."
    puts "Press 'x' to exit."
    main_choice = gets.chomp
    if main_choice == 'a'
      add_task
    elsif main_choice == 'l'
      list_tasks
    elsif main_choice == 'x'
      puts "Good-bye!"
      exit
    else
      puts "Sorry, that wasn't a valid option."
    end
  end
end

def add_task
  puts "Enter a description of the new task:"
  user_description = gets.chomp
  @list << Task.new(user_description)
  puts "Task added.\n\n"
end

def list_tasks
  puts "Here are all of your tasks:"
  @list.each do |task|
    puts task.description
  end
  puts "\n"
end

main_menu
```

The only thing that's really new here is `gets.chomp`. `gets`, well, gets user input from the screen. If you leave `.chomp` off, though, you'll see `\n`, which is the symbol for a new line. That's caused by you pressing *Enter*. `chomp` takes off the `\n`.

To run the user interface, just type `$ ruby to_do.rb`.

## Cheat sheet

Sample specs for an object-oriented program:

``` prettyprint
describe Task do
  it 'is initialized with a description' do
    test_task = Task.new('scrub the zebra')
    test_task.should be_an_instance_of Task
  end

  it 'lets you read the description out' do
    test_task = Task.new('scrub the zebra')
    test_task.description.should eq 'scrub the zebra'
  end
end
```

Sample code:

``` prettyprint
class Task
  def initialize(description)
    @description = description
  end

  def description
    @description
  end
end
```

Sample command line user interface:

``` prettyprint
require './lib/task'

@list = []

def main_menu
  loop do
    puts "Press 'a' to add a task or 'l' to list all of your tasks."
    puts "Press 'x' to exit."
    main_choice = gets.chomp
    if main_choice == 'a'
      add_task
    elsif main_choice == 'l'
      list_tasks
    elsif main_choice == 'x'
      puts "Good-bye!"
      exit
    else
      puts "Sorry, that wasn't a valid option."
    end
  end
end

def add_task
  puts "Enter a description of the new task:"
  user_description = gets.chomp
  @list << Task.new(user_description)
  puts "Task added.\n\n"
end

def list_tasks
  puts "Here are all of your tasks:"
  @list.each do |task|
    puts task.description
  end
  puts "\n"
end

main_menu
```
