Let's build a user interface for some of the code you wrote earlier. Here's my version of the Title Case method you built:

``` prettyprint
def title_case(input)
  input.split.map {|word| word[0].upcase + word.downcase[1..-1]}.join(' ')
end

puts "#{title_case('Gilgamesh')} should equal 'Gilgamesh'"
puts "#{title_case('macbeth')} should equal 'Macbeth'"
puts "#{title_case('1984')} should equal '1984'"
puts "#{title_case('dRaCuLa')} should equal 'Dracula'"
puts "#{title_case('les miserables')} should equal 'Les Miserables'"
puts "#{title_case('haRRy poTTer')} should equal 'Harry Potter'"
puts "#{title_case('the great gatsby')} should equal 'The Great Gatsby'"
```

I want to add a user interface that looks something like this:

``` prettyprint
puts 'Welcome to the Title Case-ifier!'
title = nil
until title == "\e"
  puts 'What would you like to convert to title case?'
  puts 'Press esc and then enter to exit.'
  title = gets.chomp
  unless title == "\e"
    puts 'I have converted that title to title case:'
    puts title_case(title)
    puts "\n"
  end
end
```

If I add this to my original file containing my unit tests, though, my unit tests will get run every time I run my program. Let's separate our program into three files: `title_case.rb` for the backend code, `title_case_spec.rb` for the unit tests (which are sometimes called **specs**, and `title_case_ui.rb` for the user interface.

Here's what `title_case.rb` looks like:

``` prettyprint
def title_case(input)
  input.split.map {|word| word[0].upcase + word.downcase[1..-1]}.join(' ')
end
```

Here's `title_case_spec.rb`

``` prettyprint
require './title_case'

puts "#{title_case('Gilgamesh')} should equal 'Gilgamesh'"
puts "#{title_case('macbeth')} should equal 'Macbeth'"
puts "#{title_case('1984')} should equal '1984'"
puts "#{title_case('dRaCuLa')} should equal 'Dracula'"
puts "#{title_case('les miserables')} should equal 'Les Miserables'"
puts "#{title_case('haRRy poTTer')} should equal 'Harry Potter'"
puts "#{title_case('the great gatsby')} should equal 'The Great Gatsby'"
```

That `require './title_case'` line tells Ruby to run all of the code from `title_case.rb`, so that the method we created in that file will be available when this file is run. Just like `..` means "up one level", `.` means "the current directory".

Finally, here's `title_case_ui.rb`:

``` prettyprint
require './title_case'

puts 'Welcome to the Title Case-ifier!'
title = nil
until title == "\e"
  puts 'What would you like to convert to title case?'
  puts 'Press esc and then enter to exit.'
  title = gets.chomp
  unless title == "\e"
    puts 'I have converted that title to title case:'
    puts title_case(title)
    puts "\n"
  end
end
```

Let's make one final change in how we organize the files. When we only have three files, having them all in one folder doesn't seem like a big deal. But in larger projects, it makes it much easier to organize if your specs go in a `spec` folder, your actual code goes in a `lib` folder (these are conventional names for Ruby projects), and your user interface stays in the project folder itself. Go ahead and organize your files this way now.

You'll need to change your `require` statements to `./lib/title_case`. You might be wondering why it's not `../lib/title_case` - the path is not the path relative to the file, but the path relative to the folder you are in when you run the code.

Finally, put all of your folders for this Title Case project in a *project folder* called `title_case`. From now on, you should organize all your projects this way.

- [Previous lesson](/lessons/running-ruby-files)
- Next lesson

- Section contents
- Table of contents

- Sign up
- Sign in
