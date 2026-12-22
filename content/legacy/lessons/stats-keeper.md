Stats keepers at basketball games need to record data quickly and calculate statistics on the fly. Let's make an app to help them out.

Start out by just creating an Ember app using the [starter kit](http://emberjs.com/) from the homepage. So that you don't have to create a Rails API app for saving and retrieving records, use the [Ember Data Local Storage Adapter](https://github.com/rpflorence/ember-localstorage-adapter/).

- Before the game starts, the stats keeper needs to enter the names of the teams who are playing, and the names of the players on the teams. To keep things simple, we'll make it so that this app can only be used for a single game at a time, at least to start (otherwise, we'd have to have a many-to-many relationship between teams and games). Hint: Read the [Ember guides on relationships in models](http://emberjs.com/guides/models/defining-models/#toc_defining-relationships); a team has many players.

- When a player shoots the ball, the stats keeper needs to record who shot it and whether they made or missed the basket. For now, we'll treat all shots the same - don't worry about free throws or 3-pointers. Hint: Make a `ShotAttempt` model.

- For each player, display the total number of shots they attempted. Hint: Add a [computed property](http://emberjs.com/guides/object-model/computed-properties/) to your `Player` model.

- Also display the percentage of shots they made and the total number of points they scored. Hint: Use Ember's [aggregate data](http://emberjs.com/guides/object-model/computed-properties-and-aggregate-data/) feature.
- Now, make the page highlight the highest-scoring player for each team. Hint: Add a boolean `highestScorer` computed property to `Player`. Then, read about [binding a class name to a boolean value](http://emberjs.com/guides/templates/binding-element-class-names/#toc_binding-to-boolean-values), so that you can add a class to highlight the highest scorer.
- Add an button to toggle between sorting the players by name or by the number of points they scored. Hint: Read about [sorting in array controllers](http://emberjs.com/guides/controllers/representing-multiple-models-with-arraycontroller/#toc_sorting).
- Build out a Rails API backend to your app. Switch from the Local Storage adapter to the Active Model adapter. Keep your Ember app separate from your Rails app; you don't need to use the `ember-rails` gem or anything like them. To get them to talk to each other, simply tell Ember where to find the Rails app:

``` prettyprint
Statskeeper.Store = DS.Store.extend({
  host: 'http://localhost:3000',
  adapter: '-active-model'
});
```

- Require your stats keepers to log in before tracking stats. Hint: Ember unfortunately doesn't have a standard way to handle authentication, but the most common is to use an auth token in your request headers. This most popular plugin for this approach is [Ember.SimpleAuth](https://github.com/simplabs/ember-simple-auth). They have a nice version that is [mostly compatible with Devise](https://github.com/simplabs/ember-simple-auth/tree/master/packages/ember-simple-auth-devise), but be sure to follow the directions for how to make the necessary changes to Devise.
