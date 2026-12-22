As your applications get more complex, you'll find that you often have multiple kinds of users, each with different levels of permissions. The CanCan gem provides a simple interface to manage authorization in your app. Watch the [CanCan Railscast](http://railscasts.com/episodes/192-authorization-with-cancan) to get started. Don't worry about the `load_and_authorize_resource` method; it's not terribly common to use it.

CanCan's author disappeared for an extended vacation, so some concerned community members forked the gem and continued work on it as [CanCanCan](https://github.com/CanCanCommunity/cancancan), which you should use in your apps.

One of my favorite features of CanCan that I think people use too little is unit testing your permissions. As your authorization structures get more complex, you'll find that it gets a bit tricky to write and implement CanCan permissions. Unit tests help you isolate the permission you're working on and write a simple test around it. Here's an example of a CanCan unit test (the `admin` factory presumably is a user with the `role` attribute set to `:admin`):

``` prettyprint
require "cancan/matchers"

describe Ability do
  it 'lets a user update their own listing' do
    user = FactoryGirl.create(:user)
    listing = FactoryGirl.create(:listing, :user_id => user.id)
    ability = Ability.new(user)
    ability.should be_able_to(:update, listing)
  end

  it "prevents a user from updating somebody else's listing" do 
    other_user = FactoryGirl.create(:user)
    listing = FactoryGirl.create(:listing)
    ability = Ability.new(user)
    ability.should_not be_able_to(:update, listing)
  end
end
```
