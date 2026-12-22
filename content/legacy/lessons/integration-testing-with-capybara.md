We've stressed unit testing on our models very heavily throughout Epicodus. But what about the other parts of your application? You could have a typo in your views, controllers, or routes that causes an error to show up for your users, and if you forget to manually check a single page, you could miss an important bug. Or you could improperly integrate a gem into your app, and have some functionality not work properly.

To help catch these kinds of problems, developers use **integration testing**. The type of integration tests we'll write will simulate a user using your app, clicking links, and filling out forms. Your goal should be to write an integration test for every flow through your app: make sure every page gets visited, that every form gets submitted correctly one time and incorrectly one time, and test each flow for different types of users who may have different permissions (to make sure they can visit the pages they're allowed to, and not visit the pages they're not allowed to).

To write integration tests, we'll use a gem called *Capybara*. Add `'capybara'` to your `Gemfile` in the `test` section, `bundle install`, add `require 'capybara/rails'` to your `spec_helper`, and then create a `spec/features` folder for your integration tests. Now, you can create files in that folder with tests for each of the flows through your app. For example:

signin_pages_spec.rb

``` prettyprint
require 'spec_helper'

describe "the signin process" do
  it "signs a user in who uses the right password" do
    visit '/sessions/new'
    user = User.create(:email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
', :password => 'password')
    fill_in 'Login', :with => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
'
    fill_in 'Password', :with => 'password'
    click_button 'Sign in'
    page.should have_content 'Welcome!'
  end

  it "gives a user an error who uses the wrong password" do
    visit '/sessions/new'
    user = User.create(:email => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
', :password => 'password')
    fill_in 'Login', :with => '[email protected]
/* <![CDATA[ */
(function(){try{var s,a,i,j,r,c,l,b=document.getElementsByTagName("script");l=b[b.length-1].previousSibling;a=l.getAttribute('data-cfemail');if(a){s='';r=parseInt(a.substr(0,2),16);for(j=2;a.length-j;j+=2){c=parseInt(a.substr(j,2),16)^r;s+=String.fromCharCode(c);}s=document.createTextNode(s);l.parentNode.replaceChild(s,l);}}catch(e){}})();
/* ]]> */
'
    fill_in 'Password', :with => 'wrong'
    click_button 'Sign in'
    page.should have_content 'wrong'
  end
end
```

Here are a couple things to note:

- Notice how I have two specs, one for each possible flow through the signin process.
- Presumably, in some other test I'm testing the pages and forms where users get created, so I'm skipping that step and just creating users directly with Ruby, rather than filling out the forms again. Integration tests run slowly, so you only want to test each flow once. Also, if you change the flow, you don't want to have to change a bunch of tests.
- My assertion (`page.should have_content`) just tests for one snippet of text on the page. Again, this makes it easier to change our app (if we want to update the welcome or failure messages) without change a lot of tests.
- I'm only testing one error - wrong password. I'm not bothering to check for the wrong email. My model tests already cover how authentication should work, and I don't need to duplicate every single model test in an integration test. I just want to make sure the general flows of the app work properly, and I'll trust my model tests to cover the rest.
- The filename ends in `_pages_spec.rb`. This is fairly conventional.

Let's look at one more example:

votes_pages_spec.rb

``` prettyprint
require 'spec_helper'

describe "voting for your favorite celebrity" do
  it "allows a signed-in user to upvote" do
    Celebrity.create(:name => 'Madonna')
    visit '/celebrities'
    click_button 'Cast your vote!'
    page.should have_content 'You voted for Madonna!'
  end

  it "redirects users who are not signed in to create an account" do
    Celebrity.create(:name => 'Madonna')
    visit '/celebrities'
    click_button 'Cast your vote!'
    page.should have_content 'create an account'
  end
end
```

For more info on what you can do with Capybara, check out the [Capybara README](https://github.com/jnicklas/capybara); the good stuff comes at [Using Capybara with RSpec](https://github.com/jnicklas/capybara#using-capybara-with-rspec) and [The DSL](https://github.com/jnicklas/capybara#the-dsl). Also, check out the [launch gem](https://github.com/copiousfreetime/launchy) which makes debugging Capybara tests much easier.
