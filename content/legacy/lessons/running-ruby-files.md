`gets` doesn't work in Sublime, because there's no way for Sublime to capture user input. And for programs with input that are more than a few lines long, using IRB is clunky. We need to be able to run Ruby files from the command line.

Make a file called `awesome_input.rb` and save it on your Desktop. In the file, type:

``` prettyprint
puts "Type something awesome here:"
user_input = gets.chomp
puts "You know what's awesome? #{user_input}"
```

Now, we're going to run this from the command line.

### Mac

Open up Terminal. Your prompt should look something like this:

    michael:~ michael$ 

The `~` means that you are in your home directory. To list out everything in that directory, type:

      ls

    Desktop         Downloads       Movies          Pictures
    Documents       Library         Music           Public

To go to the Desktop directory, type `cd Desktop`. Don't forget to capitalize the "D"; names are case-sensitive. Now, your prompt should look something like:

    michael:Desktop michael$ 

To run your `awesome_input.rb` file, just type `ruby awesome_input.rb`.

To go *up one level* - to the folder that holds the folder you're currently in - type `cd ..`. And to go back to your home directory from anywhere else, just type `cd ~`.

### Windows

Open up your command prompt. Your prompt should look something like this:

    C:\Users\michael>

`C:\Users\michael` tells you the directory that you're in. To list out everything in that directory, type:

      dir

To go to the Desktop directory, type `cd Desktop`. Now, your prompt should look something like:

    C:\Users\michael\Desktop>

To run your `awesome_input.rb` file, just type `ruby awesome_input.rb`.

To go *up one level* - to the folder that holds the folder you're currently in - type `cd ..`.

### Mac users, don't miss this bit here

One final note before we move on. I'm going to start using methods and syntax that I haven't formally introduced before. One of the great things about Ruby is that it is very readable, so it should usually be clear what I'm doing. If you want more information, use a search engine or take a look at the [Ruby documentation](http://ruby-doc.org/).

And with that, we're ready to start writing some programs.
