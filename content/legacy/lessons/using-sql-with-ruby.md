Now that we know the basics of SQL, we need a way for our Ruby programs to connect to our Postgres server. There's a gem for that. We can run:

      gem install pg

Before we can use the `pg` gem, we need to create a database. Let's open `psql` and create a database called `address_book` with a table called `contacts` that has a column for a primary key and a `varchar` column called `name`.

Now, in IRB, we can connect to the database and execute SQL commands on it:

      require 'pg'
      address_book_db = PG.connect({:dbname => 'address_book'})
      address_book_db.exec("INSERT INTO contacts (name) VALUES ('michael');")

Pretty easy - the argument to the `exec` method is just a string that gets turned into a SQL statement.

Now let's run a query:

      results = address_book_db.exec("SELECT * FROM contacts;")

     => #<PG::Result:0x007faa83151f78> 

Hm, what is this `PG::Result` object?

      results.each { |result| p result }
      results.each { |result| p result.class }

Looks like it's a collection of hashes. The keys are the column names, and the values are the column values.

Since the `exec` method just executes a SQL statement, we could have actually created the table with it. But creating and modifying tables are one-off tasks: you create the database schema once, and then the application can just assume it exists. Since we'll be using the `pg` gem in our application code, which will assume that the database and schema already exist, we'll continue to create and modify tables (and databases themselves) from `psql`.

## Cheat sheet

Connect to a database:

``` prettyprint
some_db = PG.connect({:dbname => 'some_db'})
```

Run SQL:

``` prettyprint
some_db.exec("INSERT INTO contacts (name) VALUES ('michael');")
```

The results are a collection of hashes:

``` prettyprint
results = address_book_db.exec("SELECT * FROM contacts;")
results.each { |result| p result }
results.each { |result| p result.class } #each result is a hash
```
