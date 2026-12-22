I added a couple more examples of migrations in the text. If you're watching the video, when you're done, read starting at "NEW STUFF BEGINS HERE".

Have you noticed how all of your database-backed models often share many similar methods? Pretty much all of them have a `save` method; many of them have an `all` class method; and so on. This seems ripe for DRYing up, doesn't it?

Active Record is an **object-relational mapping** library, or **ORM**. In its own words, from its `readme`: "Active Record connects classes to relational database tables to establish an almost zero-configuration persistence layer for applications. The library provides a base class that, when subclassed, sets up a mapping between the new class and an existing table in the database." Instead of dealing directly with your database by writing SQL queries and inserts, you can use Active Record's prebuilt functionality. Let's see how this works by creating a To Do list app again.

The first thing we need to do is install Active Record by running `$ gem install activerecord`.

Now, install a gem called `rake`. Rake is a tool that's used to run one-off tasks; Active Record provides rake tasks for creating, destroying, and changing your databases. With Active Record, changes to your database are done through **migrations**, which we'll learn more about later.

Active Record is part of **Ruby on Rails**, a framework for building web applications. Active Records mostly works without Rails, but its migrations and other rake tasks are tied to Rails. To use them without Rails, we need a gem called `active_record_migrations`. Go ahead and install it now.

Let's create a project directory called `to_do`, with subfolders for `lib` and `spec`, and a new one for `db`.

When you run `rake`, it looks in your current directory for a file called `Rakefile` (no file extension) where you can define your rake tasks. Create a `Rakefile` in your project directory and add this to it:

``` prettyprint
require 'active_record_migrations'
ActiveRecordMigrations.load_tasks
```

Now all of Active Record's rake tasks will be loaded by ActiveRecordMigrations whenever rake opens your Rakefile.

By the way, `load_tasks` has nothing to do with the fact that we're about to make a `tasks` table - it's just the name of the Active Record Migration gem's method that loads all of the Active Record Rake tasks.

The first thing we need to do with Active Record is to tell it what kind of database we're using and what it's called. In the `db` folder, create a file called `config.yml` (the extension is pronounced "YAM-uhl"), and add the following:

``` prettyprint
development:
  adapter: postgresql
  database: to_do_development

test:
  adapter: postgresql
  database: to_do_test
```

Here, we've configured one database for developing our app, and one for our testing.

Now, let's run our first rake task to create the databases:

``` prettyprint
$ rake db:create
```

This is exactly the same as running `# CREATE DATABASE to_do_development;` and `# CREATE DATABASE to_do_test;`, but with less code, and it's easier to run over and over. Check it out in psql, and you can see that the databases are, indeed, there.

If you want to drop the databases, just run `$ rake db:drop`.

Now, let's add a `tasks` table to our database:

``` prettyprint
$ rake db:new_migration name=create_tasks
create  db/migrate/20121229023145_create_tasks.rb
```

Active Record creates a `migrate` subfolder in your `db` folder with the name of your migration, preceded with the current timestamp (which will of course be different for you than in my example). The timestamp is added so that Active Record knows what order to run the migrations in, as well as which have and haven't been run.

Open your new migration. It should look like:

20121229048975_create_tasks.rb

``` prettyprint
class CreateTasks < ActiveRecord::Migration
  def change
    create_table :tasks do |t|
    end
  end
end
```

Change that to:

20121229088721_create_tasks.rb

``` prettyprint
class CreateTasks < ActiveRecord::Migration
  def change
    create_table :tasks do |t|
      t.column :name, :string
      t.column :done, :boolean

      t.timestamps
    end
  end
end
```

When we run this migration, it will create a table called `tasks`. In that table, it will create a column called `name` of the type `varchar` (which maps to `string`) and a column called `done` of the type `boolean`. The `t.timestamps` line tells it to create columns called `created_at` and `updated_at` that Active Record will automatically populate with the appropriate values. Finally, Active Record will automatically create a primary key called `id`.

Let's run the migration:

``` prettyprint
$ rake db:migrate
```

If you want to take a look directly at the database to see what we've done, open psql and type:

``` prettyprint
> \c to_do_development
> \d tasks
```

There's our `tasks` table in all of its glory.

Check out your `db` folder; there's a new file in there called `schema.rb`. Open it up; it's Active Record's representation of your current database schema. This file is used to generate the schema for your test database, and also for any new systems on which you install your app. Notice how Active Record keeps track of which migrations have been run with the `:version => 20121229023145` code.

The beauty of migrations is that we have a clear way of updating our database when we make changes. Before, if you had made a change to your program's database, you would have had to tell any other developers working on the project, and they would have had to make the changes themselves. And if you moved from one computer to another, you had to recreate the database yourself. Now, we can easily move the project between computers, and if other people are working on a project with you, they'll be able to follow the database updates by just running the migrations.

NEW STUFF BEGINS HERE

Let's write another migration together to add a due date to our table:

20121229023145_add_due_date_to_tasks.rb

``` prettyprint
class AddDueDateToTasks < ActiveRecord::Migration
  def change
    add_column :tasks, :due_date, :datetime
  end
end
```

This adds a column to the `tasks` table called `due_date` with the type `datetime`.

If you mess up a migration and need to roll your database back to the previous state, simply run:

``` prettyprint
$ rake db:rollback
```

But generally, you should only roll back a migration if you mess something up, not if you need to change something after you've been working on it for a while. When you start working in teams, if you change a migration, other developers on your team may have already run the migration, and won't be able to follow the migration path without you specifically telling them to run the rollback before updating their code and migrating again. Instead, you should create a new migration, so that everybody on your team can continue to migrate forward seamlessly. For example, if later on it turned out that we didn't want the `due_date` column, we'd make a new migration like this:

20121229023145_remove_due_date_from_tasks.rb

``` prettyprint
class RemoveDueDateFromTasks < ActiveRecord::Migration
  def change
    remove_column :tasks, :due_date, :datetime
  end
end
```

If it feels like you're going to end up with a LOT of migrations for a big project, you're right. It's okay to have a lot of migrations - they are incremental changes to your database. A large project will have hundreds or even thousands of migrations.

Active Record provides a huge amount of functionality, and I'm only going to cover the bare basics and a few examples in this text. A great source of more comprehensive information on Rails (and, in this case, Active Record) are the [Ruby on Rails Guides](http://guides.rubyonrails.org/). Take a look at their section on [migrations](http://guides.rubyonrails.org/migrations.html); don't feel like you need to read through the whole thing now, but at least take a quick skim so you have an idea of what's in there. (One thing to note is that it will tell you to create a new migration by running `$ rails generate migration`; since we aren't using Rails yet, you will just need to replace that with `$ rake db:new_migration`.) Later, I'd suggest you also read the section on [Active Record Basics](http://guides.rubyonrails.org/active_record_basics.html). When you're working on a project and need a reference on how to write a migration (or anything else dealing with Active Record), I'd suggest using the Rails Guides.

Another important resource is the [Ruby on Rails API documentation](http://api.rubyonrails.org/). It's huge and overwhelming, but it's also comprehensive, and if you know where to look, can help you better understand how to use Active Record (and Rails, when we start learning it next week). I'd suggest you have a look at the [API documentation for migrations](http://api.rubyonrails.org/classes/ActiveRecord/Migration.html) at some point.

## Cheat sheet

## Set up a project to use Active Record:

- Install Active Record: `$ gem install activerecord`.
- Install Rake: `$ gem install rake`.
- Install Active Record Migrations: `$ gem install active_record_migrations`.
- Create a `db` folder in your project directory.
- Create a file called `Rakefile` in your project directory and add:

Rakefile

``` prettyprint
require 'active_record_migrations'
ActiveRecordMigrations.load_tasks
```

- Create a file in `db` called `config.yml` and add:

db/config.yml

``` prettyprint
development:
  adapter: postgresql
  database: to_do_development

test:
  adapter: postgresql
  database: to_do_test
```

## Common one-off database tasks:

- Create your test and development databases: `$ rake db:create`.
- Drop your databases: `$ rake db:drop`.
- Create an empty migration: `$ rake db:new_migration name=descriptive_migration_name`.
- Run a migration: `$ rake db:migrate`.
- Roll back a migration: `$ rake db:rollback`.
- Prepare your test database: `$ rake db:test:prepare`.

## Basic migration structure:

db/migrate/20121229023145_descriptive_migration_name.rb

``` prettyprint
class DescriptiveMigrationName < ActiveRecord::Migration
  def change
    # migration code goes here
  end
end
```

Add a table with a migration (this replaces the `# migration code goes here` comment:

``` prettyprint
create_table :tasks do |t|
  t.column :name, :string
  t.column :done, :boolean

  t.timestamps
end
```

Add a column:

``` prettyprint
add_column :tasks, :due_date, :datetime
```

Remove a column:

``` prettyprint
remove_column :tasks, :due_date, :datetime
```

## Facts about migrations:

- A migration is a Ruby file that changes your database.
- It can create, update and drop tables and columns.
- Migrations are stored in the `db/migrate` folder.
- The current database schema is stored in `db/schema.rb`.
- You should not edit `schema.rb` directly; it is automatically updated when you run (or rollback) a migration.
- Each migration filename starts with a timestamp of when it was created.
- You can tell which migrations have or haven't been run by comparing the version in `schema.rb` with the timestamps on the migrations.

## Documentation:

- [Rails Guide on migrations](http://guides.rubyonrails.org/migrations.html); where it says to run `$ rails generate migration`, use `$ rake db:new_migration` for now.
- [Rails API documentation on migrations](http://api.rubyonrails.org/classes/ActiveRecord/Migration.html).
