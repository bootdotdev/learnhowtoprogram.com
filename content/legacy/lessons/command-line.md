Go through the [Treehouse Console Foundations](http://teamtreehouse.com/library/console-foundations-2) section on *Getting Started with the Console*.

It's handy to be able to launch Sublime from the command line. Run `$ ln -s "/Applications/Sublime Text 2.app/Contents/SharedSupport/bin/subl" /usr/local/bin/subl`; this will create a symbolic link to Sublime's command-line launcher that is placed in the /usr/local/bin directory, which is already in your PATH (the list of places Bash checks when you run a command). Now, you can run \$`subl` to open Sublime.

To open a file, run `$ subl my_file.js`; to open a folder, run `$ subl my_folder`. To open the current folder you're in, type `$ subl .`.
