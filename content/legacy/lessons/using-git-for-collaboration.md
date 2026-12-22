So far, you've been using Git mainly as a fancy "Save" button for your projects. But most of Git's advantages actually come from how it lets you collaborate with others. Since you're going to be working on teams for the rest of Epicodus, let's learn how to use more of Git's features.

One of the greatest features of Git is its ability to *branch*. By default, all of your commits are on your *master* branch. It's a good practice to create a branch each time that you want to work on a new feature, and only merge your changes in from your branch once you're done with the feature and someone else has reviewed it. This way, the master branch is always in good working order, so that other people can create their own feature branches off of it in the meantime.

Here's how to use branching in Git. Let's say you're working on a feature called *kittenify*. Here's how to set up your branches:

1.  Make a branch for your feature: `$ git branch kittenify`.
2.  Switch to the kittenify branch: `$ git checkout kittenify`.
3.  Implement the kittenify feature, making commits as you go.

After you've finished your feature, sync up with any changes the rest of your team has made, and have somebody else review your code:

1.  Switch to master and pull any changes that other people on your team have made: `$ git checkout master` followed by `$ git pull origin master`.
2.  Switch back to your feature branch and merge master into your branch: `$ git checkout kittenify` followed by `$ git merge master`.
3.  Resolve any conflicts and make sure all of your tests still pass.
4.  Push your branch to Github: `$ git push origin kittenify`.
5.  Open a [pull request on Github](https://help.github.com/articles/using-pull-requests), which asks other people on your team to pull your branch, review your code, and give their thoughts. Resolve any issues that come up in the pull request discussion.

Repeat the above steps as necessary until your feature is finished and your code is up to date. Then, merge your changes into master:

1.  Switch to the master branch: `$ git checkout master`.
2.  Merge your branch into master: `$ git merge kittenify`.
3.  Commit your changes: `$ git add .` followed by `$ git commit -m 'kittenify everything'`.
4.  Push your changes to Github: `$ git push origin master`.
5.  Delete your feature branch on Github: `$ git push origin --delete kittenify`.
6.  Delete your feature branch locally: `$ git branch -D kittenify`.

This particular way of using branching to manage features was codified by Github in a blog post called [Github Flow](http://scottchacon.com/2011/08/31/github-flow.html).

Sometimes, after making a commit, you'll see a message that says something like `# Your branch is ahead of 'origin/master' by 1 commit.`. This just means that you have a commit on your computer that you haven't pushed up to Github.
