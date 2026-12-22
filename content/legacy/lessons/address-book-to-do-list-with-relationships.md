## Address book, continued

- Start off by following along with the lesson to make an address book that will accept multiple addresses per contact.
- Extend your address book so that a single contact can have multiple phone numbers and email addresses.

## To do list

Continue your to do list, so that you can have multiple lists, each with its own set of tasks. Here's a **wireframe** of how it should roughly look:

Wireframes are a common tool for communicating the gist of how a page should look, without having to be explicit about every last pixel.

There are two approaches to the form for adding new tasks to a list:

1.  When a list's name is clicked, remove the form for the previously-displayed list from the DOM, and insert a new form to add a task to the current list.
2.  Code the form into HTML. Each time that a list's name is clicked, use the [jQuery `off` method](http://api.jquery.com/off/) to remove any existing event listener. Then bind a new event listener that causes the form to create a task and add it to the newly-selected list.
