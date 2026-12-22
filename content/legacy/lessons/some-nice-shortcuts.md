A really common way to initialize an object is with a hash. For example:

``` prettyprint
describe Task do
  it 'is initialized with a hash of attributes' do
    task = Task.new({'name' => 'learn SQL', 'list_id' => 1})
    task.should be_an_instance_of Task
  end
end
```

``` prettyprint
class Task
  def initialize(attributes)
    @name = attributes['name']
    @list_id = attributes['list_id']
  end
end
```

The nice thing about this is that it makes it really easy to deal with optional arguments - if, for example, `list_id` is optional and isn't contained in the `attributes` hash, Ruby will just return `nil` when you call `attributes['list_id']`.

If you're writing an `update` method, I'd encourage you to have it accept a hash, too.

Another thing that's really common is to use a method called `attr_reader`. These two classes are exactly equivalent:

``` prettyprint
class Task
  def initialize(attributes)
    @name = attributes['name']
    @list_id = attributes['list_id']
  end

  def name
    @name
  end

  def list_id
    @list_id
  end
end
```

``` prettyprint
class Task
  attr_reader :name, :list_id

  def initialize(attributes)
    @name = attributes['name']
    @list_id = attributes['list_id']
  end
end
```

`attr_reader` is just a special method that creates other methods in your class. You give it a symbol, and it creates a method with the same name as that symbol, and that method returns an instance variable with the symbol name. It's just a useful shortcut so that you don't have to write methods that look so similar over and over. You still need to write tests for the methods first, though!

I've updated my [To Do List example](https://github.com/michaelrkn/to-do-sql) on Github to use these shortcuts. You should try them out, too!
