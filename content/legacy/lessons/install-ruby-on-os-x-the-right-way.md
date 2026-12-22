In my previous lesson, I told Mac users to use the Ruby that comes with OS X. It's an older version, though, and at some point, you should get a more recent version installed. It's no rush, but here's how to do it when you're ready. Just a warning: this process is very error-prone (I'd estimate about 20% of installs go awry), so be prepared to do some Googling and head-scratching to figure out how to get past any problems.

Also, if you've installed Ruby before, be careful. You've probably followed instructions for using RVM. There's no reason to change your setup unless you really want to (I recommend using chruby because it's lighter-weight and can be managed with Homebrew). If you'd like to use the Homebrew + chruby approach below, uninstall RVM first by typing `rvm implode`.

Okay, here goes:

First, install the command line tools from https://developer.apple.com/downloads. You'll need OS X 10.7 or higher to do this.

If you are on 10.6, download and run the installer from [here](https://github.com/kennethreitz/osx-gcc-installer/). If you are on an even older version of OS X, the easiest way to get these tools is to install Xcode from your computer's installation disc. There's an option in Xcode's preferences for installing the Command Line Tools that you'll need to check. Let me know if you get stuck, or if you figure it out but these directions suck.

Next, run `ruby -e "$(curl -fsSL https://raw.github.com/mxcl/homebrew/go/install)"`. This will install [Homebrew](http://brew.sh/), a package manager for OS X. Then run `echo 'export PATH=./bin:/usr/local/bin:$PATH' >> ~/.bash_profile` to make sure that anything Homebrew installs takes precedence over any versions that come with OS X. Then, run `source ~/.bash_profile` to add this configuration to your open terminal window.

Run `brew doctor` and fix any problems it tells you about. If you are on OS X 10.6, Homebrew will complain that you don't have Xcode installed - you can safely ignore this.

Run `brew install chruby`. This will install chruby, a program to manage which versions of Ruby you're using. Then run `echo 'source /usr/local/opt/chruby/share/chruby/chruby.sh' >> ~/.bash_profile` and `echo 'source /usr/local/opt/chruby/share/chruby/auto.sh' >> ~/.bash_profile`. This will set up Bash to use chruby and also set up auto-switching of Ruby versions. Again, run `source ~/.bash_profile` to add this configuration to your open terminal window.

Run `brew install ruby-install` to install ruby-install, a tool for installing Ruby. (Duh.) Then run `ruby-install ruby 2.0` to install Ruby. Woot! Finally, run `echo "ruby-2.0" > ~/.ruby-version` to set your default Ruby version to 2.0. Also, you can run `rm -rf ~/src/` to remove the source code that ruby-install downloaded.

The last configuration I'd recommend is that you run `echo "gem: --no-rdoc --no-ri" > ~/.gemrc` so that when you install Ruby gems (more on this later), you won't install the documentation by default. (It takes longer than installing the gems themselves, and better documentation is available online.)

And with that, you're ready to go. I'd recommend you take a look through the READMEs for [chruby](https://github.com/postmodern/chruby) and [ruby-install](https://github.com/postmodern/ruby-install), or at least bookmark them for later, so you know how to install other versions of Ruby and switch between them as needed. Also, we'll cover a bit more on these topics later.
