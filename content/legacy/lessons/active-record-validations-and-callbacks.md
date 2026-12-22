I've removed shoulda-matchers tests from the text in favor of explicit tests. If you're watching the video, check out the text or cheat sheet to see the longer-form version. After practicing with the long-form tests, you'll have a better appreciation for shoulda-matchers when you learn about it in a few lessons.

Besides making it really easy to create database-backed models, Active Record provides really handy tools for validating the information that goes into your database. Currently, it's possible to add a task with a blank name. Let's prevent that from happening. First, let's change the user interface:

to_do.rb

``` prettyprint
def add
  puts "What do you need to do?"
  task_name = gets.chomp
  task = Task.new(:name => task_name, :done => false)
  if task.save
    puts "'#{task_name}' has been added to your To Do list."
  else
    puts "That wasn't a valid task."
  end
end
```

Active Record's `save` method returns `true` if it the model's attributes are valid and it can successfully save it to the database; otherwise it returns `false`.

Next, we'll write a test. Add `require 'task'` to your `spec_helper.rb`, and then create a `task_spec.rb` and type:

task_spec.rb

``` prettyprint
describe Task do
  it "validates presence of name" do
    task = Task.new({:name => ''})
    task.save.should eq false
  end
end
```

Run RSpec and watch it fail. Then, open `task.rb` and type:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  validates :name, :presence => true
end
```

And we're green. It's that easy.

Here's another example of a validation:

task_spec.rb

``` prettyprint
describe Task do
  it "ensures the length of name is at most 50 characters" do
    task = Task.new({:name => 'a' * 51})
    task.save.should eq false
  end
end
```

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  validates :name, :presence => true, :length => { :maximum => 50 }
end
```

I'm going to stop after giving these examples of validations and let you read the rest in the [Rails Guides](http://guides.rubyonrails.org/active_record_validations.html#exclusion) article. At some point, you should skim section 2.4 through 2.11 to get an overview of the most common validations you'll use. You should also check out the [Rails API documentation on validations](http://api.rubyonrails.org/classes/ActiveModel/Validations/ClassMethods.html).

If a task isn't valid, we should tell the user why. Let's change our user interface:

to_do.rb

``` prettyprint
if task.save
  puts "'#{task_name}' has been added to your To Do list."
else
  puts "That wasn't a valid task:"
  task.errors.full_messages.each { |message| puts message }
end
```

Again, no change to our model is necessary; Active Record provides all of this functionality for free.

Sometimes, we want to have our objects take a particular action at some point in their lifecycle, such as normalizing their data before saving it. Let's save all of our task names in lowercase letters, mainly because I can't think of a better simple example to illustrate callbacks. First, the test:

task_spec.rb

``` prettyprint
describe Task do
  it 'converts the name to lowercase' do
    task = Task.create(:name => "FINAGLE THE BUFFALO")
    task.name.should eq "finagle the buffalo"
  end
end
```

Then, the code:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  before_save :downcase_name

private

  def downcase_name
    self.name = self.name.downcase
  end
end
```

I've added the `downcase_name` method below the `private` keyword. Any methods added below `private` are only available within the class (and its subclasses), and can't be called on an object. This is in keeping with object- oriented design: only allow access to your methods if they need to be accessed from other classes. In this case, `downcase_name` is only used for the callback, so my default behavior is to make it private until I have a reason to access it from another class.

Back to callbacks. You can read a bit more about callbacks and see a list of all the points in an object's lifecycle where they can be registered in the lovely [Rails Guide](http://guides.rubyonrails.org/active_record_callbacks.html). At some point, you should read [sections 3.1 through 3.3](http://guides.rubyonrails.org/active_record_callbacks.html#available-callbacks), which is a quick overview of the available points at which a callback can be run. At some point later, you should probably read the whole article. And of course, you should take a look at the full [API documentation on callbacks](http://api.rubyonrails.org/classes/ActiveRecord/Callbacks.html) too.

## Cheat sheet

Active Record's `save` method returns `true` if it the model's attributes are valid and it can successfully save it to the database; otherwise it returns `false`.

``` prettyprint
if task.save
  puts "'#{task_name}' has been added to your To Do list."
else
  puts "That wasn't a valid task."
end
```

Test for validations:

``` prettyprint
describe Task do
  it { should validate_presence_of :name }
  it { should ensure_length_of(:name).is_at_most(50) }
end
```

Implement validations:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  validates :name, :presence => true, :length => { :maximum => 50 }
end
```

- [Rails Guide on validations](http://guides.rubyonrails.org/active_record_validations.html#exclusion)
- [Rails API documentation on validations](http://api.rubyonrails.org/classes/ActiveModel/Validations/ClassMethods.html)

Write a callback:

task.rb

``` prettyprint
class Task < ActiveRecord::Base
  before_save :downcase_name

private

  def downcase_name
    self.name = self.name.downcase
  end
end
```

- [Rails Guide on callbacks](http://guides.rubyonrails.org/active_record_callbacks.html)
- [Rails API documentation on callbacks](http://api.rubyonrails.org/classes/ActiveRecord/Callbacks.html)
