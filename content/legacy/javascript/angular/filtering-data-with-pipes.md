In this lesson, we'll explore a feature in Angular called **pipes**. Pipes allow us to filter data in realtime. We'll create a pipe so we can sort our `Task`s based on whether they are complete or incomplete. We'll also use event bindings to add checkboxes so users can mark `Task`s complete.

## Angular Pipes

In Angular, a **pipe** is a special function that transforms values in a template. This can include anything from reformatting a timestamp to filtering a list of data.

In addition to built-in pipes ([in the Angular documentation](https://angular.io/docs/ts/latest/api/#!?apiFilter=pipe)), Angular also allows developers to create custom pipes. We'll be making a custom pipe in this lesson. Once you have an understanding of how pipes work, you can also learn about Angular's built-in pipes, too.

### Creating a Pipe

We'll start by creating a new file in our *app* directory named *completeness.pipe.ts*. (Files containing pipes should end in `.pipe.ts`. **Pipes should be named using camelCase and should not contain any non-alphanumeric characters**). As always, we'll start with our import statements:

app/completeness.pipe.ts

``` prettyprint
import {Pipe, PipeTransform} from '@angular/core';
import {Task} from './models/task.model';
```

We import `Pipe` and `PipeTransform` from the Angular core as well as our `Task` model.

Let's add a `@Pipe` decorator and class declaration:

app/completeness.pipe.ts

``` prettyprint
import {Pipe, PipeTransform} from '@angular/core';
import {Task} from './models/task.model';

@Pipe({

})

export class CompletenessPipe implements PipeTransform {

}
```

The `@Pipe` decorator informs Angular that this is a pipe much as a `@Component` decorator signifies a component.

#### `PipeTransform` Interface

The class definition above includes `implements PipeTransform`. `PipeTransform` is an interface built into Angular. If you've learned Java or another strictly-typed language, you may have already worked with interfaces. If you haven't yet worked with interfaces, an **interface** is a group of methods multiple different classes may inherit. This is somewhat comparable to a module in Ruby; however, interfaces are much stricter.

Interfaces are like "contracts" the developer "signs." When a class implements an interface, it must include *every* method outlined in the interface. If it doesn't, the class won't compile and there will be errors.

Because we use the `implements` keyword, we must implement the properties or methods outlined in Angular's `PipeTransform` interface. This ensures developers are correctly integrating built-in Angular functionality into their own code.

As outlined in the [Angular Documentation](https://angular.io/docs/ts/latest/api/core/index/PipeTransform-interface.html), the `PipeTransform` interface contains only one method: `transform()`.

This means the `CompletenessPipe` class must contain a `transform()` method with the same method signature.

app/completeness.pipe.ts

``` prettyprint
import {Pipe, PipeTransform} from '@angular/core';
import {Task} from './models/task.model';

@Pipe({

})
export class CompletenessPipe implements PipeTransform {
  transform(input: Task[], args) {
    return input;
  }
}
```

The first parameter, `input`, is an array of objects to be transformed (or filtered). In our case, this is an array of `Task`s.

Next, let's add code to filter incomplete tasks. We'll write a basic function for this logic. If the `done` property on a `Task` is false, it is incomplete:

app/completeness.pipe.ts

``` prettyprint
import {Pipe, PipeTransform} from '@angular/core';
import {Task} from './models/task.model';

@Pipe({

})

export class CompletenessPipe implements PipeTransform {

  transform(input: Task[]){
    var output: Task[] = [];
    for (var i = 0; i < input.length; i++) {
      if (input[i].done === false) {
        output.push(input[i]);
      }
    }
    return output;
  }
}
```

- We define an `output` array to return the result of the `transform()` method's filtering.

- We loop through each `Task` in our `input` array. If its `done` property is `false`, we push it to the `output` array.

- We return `output`, which should now only contain `Task`s that fit our criteria.

Let's fill in the `@Pipe` decorator:

app/completeness.pipe.ts

``` prettyprint
import {Pipe, PipeTransform} from '@angular/core';
import {Task} from './models/task.model';

@Pipe({
  name: "completeness",
  pure: false
})

export class CompletenessPipe implements PipeTransform {
  transform(input: Task[]){
    var output: Task[] = [];
    for (var i = 0; i < input.length; i++) {
      if (input[i].done === false) {
        output.push(input[i]);
      }
    }
    return output;
  }
}
```

We've added two properties here:

- The first is called `name`. This will be used in our templates.

- The second is called `pure`. Set this to `false` for now. By setting `pure` to true, our pipe becomes **stateless**. This means it transforms input to output but doesn't do anything else or store any information until we explicitly tell it to.

- Conversely, we can make our pipe **stateful** by setting `pure` to false. This tells Angular to check if output has changed more often, causing it to update as soon as we change something about a `Task`, not only when the menu option changes.

### Implementing a Pipe

Next, let's see how to fit this into the rest of our program. We'll need to import it in *app.module.ts* and add it to the `declarations` array just as we do with components.

app/app.module.ts

``` prettyprint
...
import { CompletenessPipe } from './completeness.pipe';

@NgModule({
  ...
  declarations: [ AppComponent,
                  TaskListComponent,
                  EditTaskComponent,
                  NewTaskComponent,
                  CompletenessPipe],
  bootstrap:    [ AppComponent ]
})
...
```

Now we can add our pipe to the `task-list` template. We include the pipe's name, `completeness`, wherever we'd like to implement its filtering capabilities:

app/task-list/task-list.component.html

``` prettyprint
...
<li *ngFor="let currentTask of childTaskList | completeness">
...
```

Here we instruct our application to filter all `Task`s through the `completeness` pipe *before* displaying them. Only `Task`s that meet the criteria outlined in `completeness` will be rendered.

Note the `|` character prefacing our pipe in the code above. In Angular, this character is called a **pipe operator**. It tell Angular to flow the data *before* the `|` operator (`childTaskList`) *through* the pipe that appears after the `|` operator (`completeness`).

The `transform()` method in our pipe currently returns all *incomplete* `Task` objects so everything should appear the same in the browser. All `Task`s are created with a `done` property that defaults to `false` so they're all currently incomplete. We'll add the ability to mark `Task`s done in the next section. ***Note:** If you receive an error at this point, restart your server and rebuild your project.*

### Filtering Based on Menu Criteria

Let's add a menu to our `TaskListComponent` with options for "All Tasks", "Completed Tasks", and "Incomplete Tasks". Here's what our `TaskListComponent`'s HTML template should look like:

app/task-list/task-list.component.html

``` prettyprint
<select>
  <option value="allTasks">All Tasks</option>
  <option value="completedTasks">Completed Tasks</option>
  <option value="incompleteTasks" selected="selected">Incomplete Tasks</option>
</select>

<ul>
  <li [class]="priorityColor(currentTask)" *ngFor="let currentTask of childTaskList | completeness">{{currentTask.description}} {{currentTask.priority}}
    <input *ngIf="currentTask.done === true" type="checkbox" checked (click)="toggleDone(currentTask, false)"/>
    <input *ngIf="currentTask.done === false" type="checkbox" (click)="toggleDone(currentTask, true)"/>
    <button (click)="editButtonClicked(currentTask)">Edit!</button>
  </li>
</ul>
```

If you refresh the page, the application has checkboxes and a dropdown menu. However, they still don't work yet.

## Change Event Emitter

Now we need to retrieve the value of our drop-down menu when the user selects a new option. Let's create a `filterByCompleteness` property in our `TaskListComponent`. It will contain the user's filtering choice. We'll set it to a default value of `"incompleteTasks"`:

app/task-list/task-list.component.ts

``` prettyprint
...
filterByCompleteness: string = "incompleteTasks";
...
```

Next we'll add an event binding to our `<select>` field that listens for a `change`. This is a DOM event that is triggered whenever a new item is selected from a drop-down menu:

app/task-list/task-list.component.html

``` prettyprint
<select (change)="onChange($event.target.value)">
  <option value="allTasks">All Tasks</option>
  <option value="completedTasks">Completed Tasks</option>
  <option value="incompleteTasks" selected="selected">Incomplete Tasks</option>
</select>
...
```

When a `change` is registered in the `<select>` field, `onChange()` will be called. It includes this argument: `$event.target.value`. This is special Angular syntax used to fetch the `value` of the `<option>` selected in our `<select>` drop-down menu.

Let's create an `onChange()` method now:

app/task-list/task-list.component.ts

``` prettyprint
...
onChange(optionFromMenu) {
  this.filterByCompleteness = optionFromMenu;
}
...
```

Here, `onChange()` takes the `value` of the `<option>` the user selected in our dropdown (`"allTasks"`, `"completedTasks"`, or `"incompleteTasks"`) and resets our `filterByCompleteness` property to the user's selected option, allowing the user to filter `Task`s in different ways.

Next, let's make sure our Pipe is prepared to handle the three different filtering options we're offering to users.

The `transform()` method will require a second parameter to contain the filtering option selected by the user in our drop-down menu. We'll call it `desiredCompleteness`. Using a series of `if` and `else` statements, let's push different `Task`s to the `output` array depending on how the user chooses to filter the list:

app/completeness.pipe.ts

``` prettyprint
export class CompletenessPipe implements PipeTransform {
  transform(input: Task[], desiredCompleteness) {
    var output: Task[] = [];
    if(desiredCompleteness === "incompleteTasks") {
      for (var i = 0; i < input.length; i++) {
        if (input[i].done === false) {
          output.push(input[i]);
        }
      }
      return output;
    } else if (desiredCompleteness === "completedTasks") {
      for (var i = 0; i < input.length; i++) {
        if (input[i].done === true) {
          output.push(input[i]);
        }
      }
      return output;
    } else {
      return input;
    }
  }
}
```

We've also added branching:

- If the user selects complete `Task`s, only `Task` objects with a `done` property of `true` are added to the `output` array.

- If the user selects incomplete `Task`s, only those with a `false` `done` property are pushed to the `output` array.

- If the user selects all `Task`s, we simply return the `input` array containing all `Task` objects *without* filtering it.

## Implementing a Pipe

Next we can provide our user's filtering selection to the pipe like this:

app/task-list/task-list.component.html

``` prettyprint
...
      <li [class]="priorityColor(currentTask)" *ngFor="let currentTask of childTaskList | completeness:filterByCompleteness">{{currentTask.description}} {{currentTask.priority}}
...
```

We've added a `:` directly after the name of our pipe. In Angular, we pass parameters into pipes with colons. In the code above, we're passing our `filterByCompleteness` property into the `completeness` pipe's `transform()` method.

Now our pipe should work. If we select "All Tasks" or "Incomplete Tasks," we'll see all `Task`s. However, if we select "Completed Tasks", there are *no* `Task`s. Let's update the code so our checkboxes are working.

## Marking `Task`s Done

We've already added checkboxes to *task-list.component.html* but they aren't working yet. Let's take a look at the code again:

app/task-list/task-list.component.html

``` prettyprint
<ul>
  <li [class]="priorityColor(currentTask)" *ngFor="let currentTask of childTaskList | completeness:filterByCompleteness">{{currentTask.description}} {{currentTask.priority}}
    <input *ngIf="currentTask.done === true" type="checkbox" checked (click)="toggleDone(currentTask, false)"/>
    <input *ngIf="currentTask.done === false" type="checkbox" (click)="toggleDone(currentTask, true)"/>
    <button (click)="editButtonClicked(currentTask)">Edit!</button>
  </li>
</ul>
```

- Each checkbox has an event binding that triggers a `toggleDone()` method when clicked. The method takes a `Task` and a boolean.

- Each checkbox also includes an `*ngIf` directive. If a `Task` is already complete, we'll display a checkbox that can mark the `Task` incomplete by calling `toggleDone()` with an argument of `false`. This will mark a completed `Task` *incomplete*.

- If a `Task` is already incomplete, we'll display a checkbox that can mark it complete by calling `toggleDone()` with an argument of `true`. This will mark a `Task` complete.

Let's create our `toggleDone()` method now:

app/task-list/task-list.component.ts

``` prettyprint
…
  toggleDone(clickedTask: Task, setCompleteness: boolean) {
     clickedTask.done = setCompleteness;
   }
…
```

Now we can launch the application and click a checkbox to mark a `Task` done. This should immediately remove it from the set of "incomplete" `Task`s. When we opt to show "complete" `Task`s instead, we can see the newly-completed `Task` is on this list.

Great work! For more information on pipes, check out their entry in the [Angular Documentation](https://angular.io/docs/ts/latest/guide/pipes.html).
