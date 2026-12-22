**Reminder**: Wednesday afternoon is the deadline to sign up for group projects. For more information, see *here*.

**Goal**: Use a many-to-many relationship and continue practice using validations, callbacks and scopes and integration testing.

## Warm Up

------------------------------------------------------------------------

- When might we use a `redirect` in Sinatra? How does this differ from other methods of navigation?
- What is the difference between declaring a `has_and_belongs_to_many` relationship, and a `has_many :through` relationship? Come up with an example use case for each.
- How can we delete an entry from a join table using Active Record? What does this code look like?

## Code

------------------------------------------------------------------------

### Employee/Project Tracker

#### *Using Many-to-Many*

If you would like to practice building a many-to-many association *before* starting the Recipe Box project, clone the *employees-projects* [repo](https://github.com/epicodus-lessons/employees-projects). This application currently has a one-to-many association in place. Update it to reflect a many-to-many relationship between employees and projects .

### Recipe Box

Build an app that allows users to keep track of recipes. Before coding, think through your design using SQL Designer to visualize the relationships between tables and models. Determine what kind of many-to-many relationships you will implement.

- As a user, I want to add a recipe with ingredients and instructions, so I remember how to prepare my favorite dishes.
- As a user, I want to tag my recipes with different categories, so recipes are easier to find. A recipe can have many tags and a tag can have many recipes.
- As a user, I want to be able to update and delete tags, so I can have flexibility with how I categorize recipes.
- As a user, I want to edit my recipes, so I can make improvements or corrections to my recipes.
- As a user, I want to be able to delete recipes I don't like or use, so I don't have to see them as choices.
- As a user, I want to rate my recipes, so I know which ones are the best.
- As a user, I want to list my recipes by highest rated so I can see which ones I like the best.
- As a user, I want to see all recipes that use a certain ingredient, so I can more easily find recipes for the ingredients I have.

## Peer Code Review

------------------------------------------------------------------------

- Is a many-to-many relationship successfully implemented?
- Does the project include at least one functional validation?
- Does the project include least one functional callback?
- Is complete testing coverage present (both unit and integration)?
- Does the application function as expected?
- Is the code clean and well-refactored?
