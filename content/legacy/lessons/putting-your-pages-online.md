Unfortunately, site44 no longer has a free plan. [Brace](http://brace.io/) offers a similar service that you can use instead.

It's more fun to make web pages when you can show them off to your friends. There are a lot of ways to put your pages online; here's the easiest one I've found.

First, sign up for a [Dropbox](https://www.dropbox.com/) account; a free Basic plan is just fine to get started. You can install Dropbox on your computer, but I'm going to show you how to use it from the web interface, as that's how you'll use it if you go to Epicodus. (Dropbox syncs all your files if you install it on your computer, and since we switch computers every day at Epicodus, that would mean downloading all your files to each new computer every day.)

Next, make an account on [Site44](http://www.site44.com/). They have a free option that will suit you just fine - click on *Learn about other plans* to see it. When it says "site44 would like to create a folder in your Dropbox.", click *Allow*. Now, click *Create a new website*, and choose a name for your site - I'll call mine *michaelepicodus*. Finally, Site44 brings you to your newly-created site and shows you the default homepage it created.

If you go back to dropbox.com, you'll see a new folder called *Apps*, in it a folder called *site44*, and in that a folder for your new website. In your website's folder is a file called `index.html`, which is that default Site44 homepage. Most websites will load `index.html` if you don't specify what file to load. If that isn't clear, here's an example. If you go to *www.epicodus.com/students.html*, it will load `students.html`; if you go to *www.epicodus.com/index.html*, it will load `index.html`; and if you go to just plain old *www.epicodus.com*, you haven't told it what file to load, so it will load `index.html` by default.

So, if you want to change your default homepage, create a new file called `index.html`, and then drag and drop it into that Dropbox page. Now you have a new homepage for yourself! You can also drag and drop the other webpages you've made into your Dropbox, and they'll show up if you type in their address in your browser: for example, if I add `favorite-things.html` to my Dropbox, I can access it from [michaelepicodus.site44.com/favorite-things.html](http://michaelepicodus.site44.com/favorite-things.html).

This leads me to another nice trick for using site44. As you create more and more pages, put them each in their own folder, and rename the HTML file to `index.html`. For example, for your Favorite Things page, create a sub-folder in your site44 folder, and copy your HTML file and your CSS folder into it. Now, rename the HTML file from `favorite-things.html` to `index.html`. If you navigate to *http://your-site-name.site44.com/favorite-things/*, it will automatically load the `index.html` file in that folder. I'd suggest you create folders for each of your projects this way, so that it's easy to share them with other people.

When you add images to your Site44 pages, be careful of the image size! The free plan only includes 100MB per month of data transfer, so if you have a 1MB image, your page can only be viewed 100 times before Site44 will ask you to pay or shut down your site. Keep your images to a few hundred KB at most.

One last thing to keep in mind about Dropbox - any time you change something on your computer, you'll need to drag the updated version into your Dropbox folder. If you'd like to avoid that step, you can download the Dropbox program, which will create a folder on your computer that will automatically sync with Dropbox (and thus Site44). But remember, at Epicodus, we'll just use the web interface, so make sure you're comfortable with that.

## Cheat sheet

Use [Dropbox](https://www.dropbox.com/) and [Site44](http://www.site44.com/) to easily host your web pages.

`index.html` is the default page loaded for any website, and within any folder.

Create subfolders in your Site44 folder for each of your projects. Name the HTML files `index.html` so that they are loaded when you go to the folder name (e.g., `michaelepicodus.site44.com/cute-kittens/` will load `cute-kittens/index.html` from my Site44 folder).

Keep your images small so that they don't take up extra bandwidth (not to mention they load faster).

If you use the Dropbox web interface, be sure to upload your files each time you change them.
