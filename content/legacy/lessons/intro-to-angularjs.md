As you've increasingly used AJAX and JavaScript in your Rails sites, you might be itching to take things a step further and try to build an awesome site like [Virgin America's new website](https://www.virginamerica.com). Notice how much interaction they have - when you click a destination city, new options are presented in place. Everything is super snappy and interactive. Take a moment to think about how difficult this would be to implement with just jQuery and AJAX.

To build complex user interfaces like these, a new set of tools has evolved called *client-side MVCs*. These tools provide structure for your JavaScript code and automate common tasks, much like Rails does for your server-side code. AngularJS is one of the most popular client-side MVCs. To start learning how to use it, we're going to build a simple app to manage all the students in a class. With Angular, we can add, edit and delete students as well as filter them on a single page, with relatively little work.

To get started, let's download Angular from the [AngularJS homepage](https://angularjs.org/). Choose the version that isn't minified since that will give us better error messages sometimes.

We'll start by creating a main folder called ‘student-roster’. Inside that folder, we can create folders called `lib`, `js` and `css`. Let's put the `angular.js` inside of `lib`. I’m using Bootstrap, so I’ll put the `bootstrap.min.css` file in the `css` folder.

To create an application with Angular, we need to start off with this one line of code:

student-roster/app.js

``` prettyprint
var studentRoster = angular.module('studentRoster', []);
```

The first argument to `angular.module` is the name of our app, which we are calling `studentRoster`. The second argument is any dependencies that the app might have; since our app has none, we put an empty array.

Just so we can make sure the app is actually loading, let's create a skeleton `index.html` file and open it in the browser:

student-roster/index.html

``` prettyprint
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Student App</title>
  <script src="lib/angular.js"></script>
  <script src="app.js"></script>
  <link rel="stylesheet" href="css/bootstrap.min.css">
</head>
<body>
</body>
</html>
```

At this point, we'll see a blank page. But if we open the console and type `studentRoster`, we should get an object returned. This object is our new Angular app. Since we haven't written any code yet, there's not much to see there besides for the `name` property. Let's write some code to display a list of current students.

In Angular, we use something called `controllers` to handle the logic of the app. Let's create our first controller and populate it with some sample data so that we have students to list:

student-roster/js/StudentsController.js

``` prettyprint
studentRoster.controller('StudentsCtrl', function StudentsCtrl($scope) {
  $scope.students = [
    { "name":"Sam Schmidt" },
    { "name":"Jessica Martin" },
    { "name":"Sandy Smith" },
    { "name":"Ryan Samuels" },
    { "name":"Brentwood Davis" }
  ]
});
```

Notice that our controller has the `$scope` variable passed through as an parameter, and we've added the data as a property to that `$scope`. To help us better understand how `$scope` works, let's display our sample student data:

student-roster/index.html

``` prettyprint
<!doctype html>
<html lang="en" ng-app="studentRoster">
<head>
  <meta charset="UTF-8">
  <title>Student App</title>
  <script src="lib/angular.js"></script>
  <script src="app.js"></script>
  <script src="js/StudentsController.js"></script>
  <link rel="stylesheet" href="css/bootstrap.min.css">
</head>
<body>
  <div class="container" ng-controller="StudentsCtrl">
    <div class="row">
      <div class="col-md-12">
        <h2>Student List</h2>
        <ul>
          <li ng-repeat="item in students">
            {{item.name}}
          </li>
        </ul>
      </div>
    </div>
  </div>
</body>
</html>
```

If we refresh the browser, we should see a list of the sample students!

Notice the `ng-` attributes that we've added to our HTML tags. These are called **directives** in Angular. They are used to extend the HTML with dynamic content and special behaviors. When the HTML gets compiled, Angular also looks at these attributes, and attaches the specified behavior to each element. This rendered HTML is called a **view** in Angular.

Next we have the `ng-controller` directive. As you might expect, this designates the controller of the element where it is placed. By adding it to the `<div>`, we’re specifying that any directives inside of that `<div>` should refer to the `StudentsCtrl` controller, and any data that it pulls should come from the `$scope` in that controller.

Lastly, the `ng-repeat` directive is used to iterate through data that is stored in the `$scope` via the controller. `item in students` is referring to to each object in in the `students` array. Since we defined `ng-controller` in a parent `<div>`, Angular knows where to find that `students` array. We then use the double curly braces to display the name inside of each ‘item’ or object with ‘item.name’. Just so you know, the word *item* isn’t special - this could be called ‘student in students’ or anything else just as well. Angular developers use `item` a lot, so we'll stick with that for clarity.

It's important to remember that in order for a given directive to have access to a specific controller, it must be nested inside of an element with that controller defined via `ng-controller`.

That was a lot to take in! As you can see, directives serve a variety of different purposes. But they all share the common job of dealing with display logic and have direct access to `$scope`.

Next, let's make it possible to add new students so that we don't have to rely on sample data. We'll switch the order up and start with our HTML and directives this time, so that we have an idea of how we want the page to look:

student-roster/index.html

``` prettyprint
...
<body>
  <div class="container" ng-controller="StudentsCtrl">
    <div class="row">
      <div class="col-md-12">
        <h2>Student List</h2>
        <ul>
          <li ng-repeat="item in students">
            {{item.name}}
          </li>
        </ul>
      </div>
      <div class="col-md-4">
        <h2>New Student</h2>
        <form ng-submit="addStudent()" class="form-inline" role="form">
          <div class="form-group">
            <input type="text" ng-model="studentName" class="form-control" id="student-name" placeholder="Enter name">
          </div>
          <button type="submit" class="btn btn-default">Submit</button>
        </form>
      </div>
    </div>
  </div>
</body>
...
```

The `ng-submit` directive will trigger the `addStudent` method as soon as that form is submitted. `ng-model` creates a new property on `$scope` called `studentName` and sets it to the value of the input. When we set a property on `$scope` this way, we call that property a **model**.

Now, let's create the `addStudent` method to make this form work:

student-roster/js/StudentsController.js

``` prettyprint
...
studentRoster.controller('StudentsCtrl', function StudentsCtrl($scope) {
  $scope.students = [];
  $scope.addStudent = function() {
    $scope.students.push({"name": $scope.studentName});
    $scope.studentName = null;
  };
});
```

We've removed the sample data since we now have our own method to add a new student. The `addStudent()` method will create a new student object based on the user's input and push it into the `students` array. It then resets the `studentName` model to `null` so that the field in the HTML is cleared.

We can now add our own students to the page!

Next, let's add the ability to delete students. Again, we'll start with the HTML and directives:

student-roster/index.html

``` prettyprint
...
<div class="col-md-12">
  <h2>Student List</h2>
  <ul>
    <li ng-repeat="item in students">
      {{item.name}} <a ng-click="deleteStudent(item)">Delete</a>
    </li>
  </ul>
</div>
...
```

`ng-click` is very similar to `ng-submit` - except, as you might have guessed, it gets triggered on a click instead of a submit action. Here's the controller method:

student-roster/js/StudentsController.js

``` prettyprint
...
$scope.deleteStudent = function(student) {
  var index = $scope.students.indexOf(student)
  $scope.students.splice(index, 1);
};
...
```

We've added a really straight-forward method called `deleteStudent` which takes the clicked `student` object as an argument and removes it from the `students` array.

All right, I think we're getting comfortable with the basics. Time to learn about a really handy feature of Angular called **two-way data binding**. To help us understand this concept, let's first implement the editing functionality. I’d like to make it so that the user doesn’t have to leave the page to edit the student name. After all, that is a big part of the reason to use a framework like Angular.

We won't need to write any code in the controller to accomplish this, just the HTML:

student-roster/index.html

``` prettyprint
...
<h2>Student List</h2>
<ul>
  <li ng-repeat="item in students">
    <span ng-hide="editing" ng-click="editing = true">
      {{item.name}} <a ng-click="deleteStudent(item)">Delete</a>
    </span>
    <span class="form-group" ng-show="editing" ng-submit="editing = false">
      <form class="form-inline" role="form">
        <input type="text" class="form-control input-sm" ng-model="item.name" placeholder="Name" required/>
        <button class="btn btn-default btn-sm" type="submit">Save</button>
      </form>
    </span>
  </li>
</ul>
...
```

Now we can click a student name, edit it and hit save - all without leaving the page! And this was all done by just adding a few directives.

Let's see how all of this is working. First, we use the `ng-click` directive to set a new property called `editing` equal to `true` as soon as the name is clicked. We've also attached the `ng-hide` directive to that same span, which will automatically hide the given element **when** the expression provided evaluates to `true`. Since `editing` gets set to true by being clicked, the `div` gets hidden when it is clicked.

In the next `<span>`, we use the `ng-show` directive (which works exactly opposite to `ng-hide`) to reveal our new form. So when the first `<span>` is clicked and gets hidden, this next `<span>` is revealed.

Finally, we've also specified via `ng-submit` that when that form gets submitted, our `editing` variable should be set to `false`, which will switch back which `<span>` is hidden and which is shown.

Now for the magic. We've set \`ng-model="item.name", but how does Angular save the new value we provide after editing the form? That is the two-way data binding I mentioned earlier. Two-way data binding in Angular apps is the automatic synchronization of data between the model and view components. Remember the view simply refers to the rendered HTML in Angular. So when the model changes, the view reflects the change, and vice versa.

This means that while you are editing, your changes are continuously being saved to the model as they are being made. The view is a projection of the model at all times. So there is no specific action required when you submit the changes, since they have already been synced.

If you don't fully understand this aspect yet, don't worry. It will start making more sense soon enough.

Let's move along. Say we've added a bunch of students to our class and we need an easy way to search or filter the list of students. Angular provides a really simple way to accomplish this. Here's the new code:

student-roster/index.html

``` prettyprint
<body>
  <div class="container" ng-controller="StudentsCtrl">
    <div class="row">
      <div class="col-md-12">
        <h4>Search Students</h4>
        <form class="form-inline" role="form">
          <div class="form-group">
            <input ng-model="query" type="text" class="form-control" id="student-name" placeholder="Search">
          </div>
        </form>
      </div>
    </div>
    <div class="row">
      <div class="col-md-12">
        <h2>Student List</h2>
      </div>
      <div class="col-md-12">
        <ul>
          <li ng-repeat="item in students | filter:query">
            <span ng-click="editing = true" ng-hide="editing">
              {{item.name}} <a ng-click="deleteStudent(item)">Delete</a>
            </span>
            <span class="form-group" ng-show="editing" ng-submit="editing = false">
              <form class="form-inline" role="form">
                <input type="text" class="form-control input-sm" ng-model="item.name" placeholder="Name" required/>
                <button class="btn btn-default btn-sm" type="submit">Save</button>
              </form>
            </span>
          </li>
        </ul>
      </div>
      <div class="col-md-4">
        <h2>New Student</h2>
        <form ng-submit="addStudent()" class="form-inline" role="form">
          <div class="form-group">
            <input type="text" ng-model="studentName" class="form-control" id="student-name" placeholder="Enter name">
          </div>
          <button type="submit" class="btn btn-default">Submit</button>
        </form>
      </div>
    </div>
  </div>
</body>
```

Now if we start typing in the search field, it will automatically filter the results! Let’s take a look at how this was done. First we use the `ng-model` directive to set a new model called `query`. Thanks to the two-way binding, this model will constantly remain updated as the user is typing.

We then use the `filter` filter (`filter` is only one type of filter in Angular) and pass it `query` as the expression. The filter will generate a new array of students based on the expression passed. Again, thanks to the two-way data binding, `filter` will automatically narrow the results displayed based on the changing value of our `query` model.

To make this page look a little cleaner, let's hide the search `div` and the Student List if no students have been added yet. Here’s the code:

student-roster/index.html

``` prettyprint
<body>
  <div class="container" ng-controller="StudentsCtrl">
    <div class="row" ng-show="students.length">
      <div class="col-md-12">
        <h4>Search Students</h4>
        <form class="form-inline" role="form">
          <div class="form-group">
            <input ng-model="query" type="text" class="form-control" id="student-name" placeholder="Search">
          </div>
        </form>
      </div>
    </div>
    <div class="row">
      <div class="col-md-12">
        <h2 ng-show="students.length && filtered.length">Student List</h2>
        <h2 ng-show="students.length && !filtered.length">No Matches</h2>
        <ul>
          <li ng-repeat="item in filtered = (students | filter:query)">
            <span ng-click="editing = true" ng-hide="editing">
              {{item.name}} <a ng-click="deleteStudent(item)">Delete</a>
            </span>
            <span class="form-group" ng-show="editing" ng-submit="editing = false">
              <form class="form-inline" role="form">
                <input type="text" class="form-control input-sm" ng-model="item.name" placeholder="Name" required/>
                <button class="btn btn-default btn-sm" type="submit">Save</button>
              </form>
            </span>
          </li>
        </ul>
      </div>
      <div class="col-md-4">
        <h2>New Student</h2>
        <form ng-submit="addStudent()" class="form-inline" role="form">
          <div class="form-group">
            <input type="text" ng-model="studentName" class="form-control" id="student-name" placeholder="Enter name">
          </div>
          <button type="submit" class="btn btn-default">Submit</button>
        </form>
      </div>
    </div>
  </div>
</body>
```

We've added `ng-show="students.length"` to the search `<div>` and Student List `<h2>` to ensure they are only displayed once a student is added. Because `students.length` evaluates to `0` when there are no students, and `0` is falsy in JavaScript, this causes these elements to be hidden when there are no students.

Lastly, we made a new variable called `filtered` that is set to the filtered array of students that we made earlier. This allows us to remove the Student List `<h2>` and add a No Matches `<h2>` if the search doesn't produce any results.

All right, that's it for the basics of Angular!
