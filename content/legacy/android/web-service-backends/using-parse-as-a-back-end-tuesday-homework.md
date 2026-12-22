Now that we know how to retrieve data from a web service, let's learn how to save data from our app to a web service backend. Most production applications use a custom-built web server, similar to more complex versions of the apps you built with Spark. It takes a long time to build those kinds of servers, though, and so we're going to use a service called Parse that provides a pre-built web server.

To start using Parse, you'll need to create a free account on parse.com. We'll walk through a quick example of creating an app called Kitten Creator. We'll add a dependency for the Parse SDK:

build.gradle (app)

``` prettyprint
...
dependencies {
...
    compile 'com.parse:parse-android:1.+'
}
```

Next, we'll create a file to store the Parse access keys:

res/values/parse.xml

``` prettyprint
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="parse_application_id">APPLICATION_ID</string>
    <string name="parse_client_key">CLIENT_KEY</string>
</resources>
```

Of course, replace `APPLICATION_ID` and `CLIENT_KEY` with the values from your account.

Now we'll initialize Parse by creating a file that runs when our app boots:

KittenCreator.java

``` prettyprint
public class KittenCreator extends Application {
    @Override public void onCreate() {
        super.onCreate();

        Parse.initialize(this, this.getString(R.string.parse_application_id), this.getString(R.string.parse_client_key));
    }
}
```

Finally, we'll tell Android to run this file when the app boots:

AndroidManifest.xml

``` prettyprint
…
<application
        android:name=".KittenCreator">
…
</div>
```

And with that, we're finally ready to go! Let's just double-check that we don't get any errors when we run the app in the emulator, and then we'll continue.

When using Parse, we can make HTTP requests to save and retrieve information using OkHTTP. Parse provides an easier way to interact with their backend, though. For every model that we want to interact with Parse, we can simply have it **inherit** from a Parse class that includes saving and retrieving functionality. Here's an example:

models/Kitten.java

``` prettyprint
@ParseClassName("Kitten")
public class Kitten extends ParseObject {
    public Kitten() { };

    public Kitten(String name) {
        put("name", name);
    }

    public String getName() {
        return getString("name");
    }
}
```

By adding `extends ParseObject` to our class declaration, the `Kitten` class will have all of the methods defined on the `ParseObject` class, in addition to any method defined directly on itself. For example, in the `Kitten(String name)` constructor, we call the `put()` method, which is a method inherited from `ParseObject`.

Let's go through the rest of the code in this example.

`@ParseClassName("Kitten")` is an annotation that Parse uses to know what Parse class this Java class should map to. The Parse class name should almost always be the same as the Java class name so as to avoid confusion.

All classes that inherit from `ParseObject` must provide a default, zero-argument constructor.

In our next constructor, we set take the name as an argument. In a regular Java object without Parse, we might have used that name to set a member variable. With Parse, we instead run `put("name", name);` to set the `name` property for Parse, so that when we save the object to the Parse backend, it includes this property.

Before we actually use the class, we need to register it with Parse:

KittenCreator.java

``` prettyprint
public class KittenCreator extends Application {
    @Override public void onCreate() {
        super.onCreate();

        ParseObject.registerSubclass(Kitten.class);
        Parse.initialize(this, this.getString(R.string.parse_application_id), this.getString(R.string.parse_client_key));
    }
}
```

Now, we can use the class like this:

``` prettyprint
String name = "meowsers";
Kitten newKitten = new Kitten(name);
newKitten.saveInBackground();
```

The `saveInBackground()` method is inherited from `ParseObject`. It makes an HTTP POST request to Parse to persist the information from the object.

Now let's say we wanted to list out all of the kittens in an activity. Here's how we might update the model:

models/Kitten.java

``` prettyprint
@ParseClassName("Kitten")
public class Kitten extends ParseObject {
...
    public static void findAll(FindCallback<Kitten> callback) {
        ParseQuery<Kitten> query = ParseQuery.getQuery(Kitten.class);
        query.findInBackground(callback);
    }

    public String getName() {
        return getString("name");
    }
}
```

`ParseQuery.getQuery(Kitten.class);` will make a GET request to Parse for all of the data saved in the Parse `Kitten` class.

The query runs asynchronously, so we pass it a callback to be run when it finishes.

Just like we used `put("name", name)` to set the name, we can use the Parse method `getString("name")` to retrieve the name.

We can use our method like this:

``` prettyprint
Kitten.findAll(new FindCallback<Kitten>() {
    @Override
    public void done(List<Kitten> kittens, ParseException e) {
        ArrayList<String> kittenNames = new ArrayList<String>();
        for (int i = 0; i < kittens.size(); i++) {
            kittenNames.add(kittens.get(i).getName());
        }
        adapter = new ArrayAdapter<String>(MainActivity.this, android.R.layout.simple_list_item_1, kittenNames);
        setListAdapter(adapter);
    }
});
```

When the data is returned, Parse will automatically turn it into `Kitten` Java objects for us because we we declared the callback as `new FindCallback<Kitten>()`. We then loop through the kittens and grab their names, using the `getName()` method we defined earlier. Afterwards, we can then use the array list of strings in a list adapter to display in an activity.

The last thing we'll go through is how to create a relationship between two classes using Parse. If we are building an app for a veterinarian's office, and a kitten has many appointments, we might write code that looked something like this:

models/Kitten.java

``` prettyprint
@ParseClassName("Kitten")
public class Kitten extends ParseObject {
...
    public void getAppointments(FindCallback<Appointment> callback) {
        ParseQuery<Appointment> query = ParseQuery.getQuery(Appointment.class);
        query.whereEqualTo("kitten", this);
        query.findInBackground(callback);
    }
}
```

And of course, we'd need to set up a similar class for `Appointment`.
