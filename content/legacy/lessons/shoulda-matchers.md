Tests like this:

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

or this:

``` prettyprint
describe Classroom do
  it "has many students" do
    classroom = Classroom.create({:name => "classroom"})
    student1 = Student.create({:name => "student1", :classroom_id => classroom.id})
    student2 = Student.create({:name => "student2", :classroom_id => classroom.id})
    classroom.students.should eq [student1, student2]
  end
end
```

bother me a bit. Every time I write an association in Active Record, I have to write pretty much the same test, over and over again.

Similarly with this:

``` prettyprint
describe Task do
  it "validates presence of name" do
    task = Task.new({:name => ''})
    task.save.should eq false
  end
end
```

and this:

``` prettyprint
describe Car do
  it "validates presence of color" do
    car = Car.new({:color => ''})
    car.save.should eq false
  end
end
```

It's not much work, but it does make me wonder if I could package up a generic test that I could drop in every time I wanted to write one of these very common tests. For example, what if I could change that first test to simply:

``` prettyprint
describe List do
  it { should have_many :tasks }
end
```

and the second one to:

``` prettyprint
describe Classroom do
  it { should have_many :students }
end
```

and then have the rest of the test automatically built out for me?

There's a tool called *shoulda-matchers* that lets us do just that. In our `Gemfile`, we can simply add:

``` prettyprint
gem 'shoulda-matchers'
```

And then we can write tests like the ones above. For a full list of the matchers available and some examples, check out the [shoulda-matchers documentation](http://rubydoc.info/github/thoughtbot/shoulda-matchers/master/Shoulda/Matchers), specifically the sections for Active Record and Active Model. (Active Record uses Active Model for all of the non-database-specific functionality it provides. If your model isn't backed by a database table, you can use Active Model alone to do things like validation.) Going forward, you should use shoulda-matchers for testing associations and validations.
