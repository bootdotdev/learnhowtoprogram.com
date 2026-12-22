## Symbols

Ruby has a funny thing called a **symbol**. It looks like this:

``` prettyprint
:foo
```

Symbols are used to pass data around our programs. You can think of them as analogous to strings, but only for internal use in our program. A string is for human-readable input and output; a symbol is for machine-readable input and output.

## attr_reader

A common place to see a symbol is with a method called `attr_reader`. This class:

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

is the same as this class:

``` prettyprint
class Task
  attr_reader(:name)

  def initialize(name)
    @name = name
  end
end
```

`attr_reader` is just a special method that creates other methods in your class. You give it a symbol, and it creates a method with the same name as that symbol, and that method returns an instance variable with the symbol name. It's just a useful shortcut so that you don't have to write methods that look so similar over and over. You still need to write tests for the methods first, though!

## Initializing with a hash

A really common way to initialize an object is with a hash. For example:

``` prettyprint
describe Task do
  it 'is initialized with a hash of attributes' do
    task = Task.new({:name => 'learn Ruby', :description => 'a list of exercises I need to complete'})
    task.should be_an_instance_of Task
  end
end
```

``` prettyprint
class Task
  def initialize(attributes)
    @name = attributes[:name]
    @description = attributes[:description]
  end
end
```

The nice thing about this is that it makes it really easy to deal with optional arguments - if, for example, `description` is optional and isn't contained in the `attributes` hash, Ruby will just return `nil` when you call `attributes[:description]`.
