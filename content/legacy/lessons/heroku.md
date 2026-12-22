Watch [this screencast on Heroku](http://www.codeschool.com/code_tv/heroku), a platform that lets you put your Rails sites online. The video is from [Code School](http://www.codeschool.com/), which offers a lot of mini-courses on web and mobile development.

As you go through the video, keep in mind that some of their suggestions don't apply to the way we've set things up. For example, we're using the [rubygems-bunder](https://github.com/mpapis/rubygems-bundler) gem instead of `bundle exec`, and we have installed Postgres through homebrew. Also, the video shows how to install the Heroku toolbelt with the graphical installer, but on a Mac, you can just run `brew install heroku-toolbelt` (that's how the computers at Epicodus are set up).

This video shows how to deploy with a Rails 3 app. The only change for Rails 4 is that you need to include the `rails_12factor` gem for your app to work on Heroku.

When you're working in pairs on a project, it's best to not create a separate app for each of you. Instead, one of you can make the app on Heroku, and then on the Heroku website, share it with the other pair.

If you set up an app to push to Heroku on one computer (such as your laptop), and then want to push from another computer (such as an Epicodus computer), you'll need to tell Heroku to trust the new computer you're working on. Heroku establishes the identity of the machine through SSH keys, which can only be used by one account. At Epicodus, that means you'll need to create new SSH keys every time you're on a new machine, and then tell Heroku to trust them. So that nobody else can access your account, and so that the keys you're using don't interfere with anybody else's, you'll delete the SSH keys from the machine you're using before you move to a new one. Here is how to manage your Heroku account on Epicodus computers:

1.  When you start working on a new computer, generate a new pair of SSH keys by typing `$ ssh-keygen -t rsa -C `[`[email protected]`](http://www.cloudflare.com/email-protection)
    . Press enter without typing anything when it prompts you for the file and for the passphrase. If it prompts you to overwrite the existing keys, say yes.
2.  Run `$ heroku login` and enter your Heroku credentials when prompted.
3.  Run `$ heroku keys:add` to add the SSH keys for this machine to your Heroku account.
4.  Set up your Heroku app.
    - If you haven't created a Heroku app yet, run `$ heroku create your_app_name`.
    - If you have already created a Heroku app for this project, run `$ heroku git:remote -a your_app_name` to add a Git remote called `heroku` that points to your Heroku app.
5.  Push your code to Heroku with `$ git push heroku master`.
6.  Give your pair access to the app with `$ heroku sharing:add your_pairs_email@their_address.com`.
7.  When you're done with the machine, remove your SSH keys from Heroku with `$ heroku keys:remove `[`[email protected]`](http://www.cloudflare.com/email-protection)
    , delete them from the computer with `$ rm ~/.ssh/*`, and log out of Heroku with `$ heroku logout`.

If you get the error `Permission denied (publickey)`, run `$ rm ~/.ssh/*` to clear the SSH settings off the machine, and then try again starting with step 1.
