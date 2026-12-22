To access the Postgres server, open a terminal and run `postgres`. You should see the following code:

``` prettyprint
LOG:  MultiXact member wraparound protections are now enabled
LOG:  database system is ready to accept connections
LOG:  autovacuum launcher started
```

now, open another terminal window, and then run `$ psql`. You should have a prompt that looks something like this:

``` prettyprint
Guest=#
```

The `epicodus` at the beginning of the prompt is the name of the default database we created with our username. To keep things easy to read, I'll shorten the prompt to just: `#`.

Let's create a real database of our own. In psql, type:

``` prettyprint
CREATE DATABASE test_database;
```

This is our first SQL statement. SQL keywords are case insensitive but are conventionally typed in all caps. All SQL statements must end with a semicolon. If you press enter and nothing happens, check to see if the prompt has changed from `=#` to `-#` - if so, you forgot to put a semicolon at the end of your statement. Just type one and press **enter**, and your statement should run.

Let's list out all of the databases in our Postgres server with the following command (a forward-slash followed by a lowercase "L"):

``` prettyprint
\l
```

This is a command to psql, the program that is interacting with our Postgres server, and not a SQL statement. psql commands start with a backslash and don't end with a semicolon.

There are a couple databases used as templates for other databases, `template0` and `template1`. You shouldn't ever delete those. Postgres also makes a default database called `postgres`, and if you're on a Mac and created a database with your username, that one will be there, too. And now you should have a database called `test_database`.

To create tables and columns in our database, we need to connect to it:

``` prettyprint
\c test_database
```

Now our prompt should shows that we're connected to the`test_database`:

``` prettyprint
test_database=#
```

To see a list of psql commands, we can type `# \?`. We can press the down arrow to scroll through them, or `q` to quit before the end.

Now, let's create a table in our database:

``` prettyprint
CREATE TABLE contacts (name varchar, age int, birthday timestamp);
```

This creates a table called `contacts` with a column for name, age, and birthday. Just like objects have a class, SQL columns have a **data type**. In this case, `name` has the data type **varchar**, which is means a varying number of characters (this is more or less the SQL equivalent of a string); `age` is an **int**, or integer; and `birthday` is a **timestamp**, which includes a date and time.

## Cheat sheet

## Common SQL Commands

------------------------------------------------------------------------

``` prettyprint
CREATE DATABASE database_name; # From the $USER database.
CREATE TABLE table_name (id serial PRIMARY KEY, some_column varchar, another_column int, yet_another_column timestamp);
ALTER TABLE table_name ADD column_name boolean;
ALTER TABLE table_name DROP column_name;
INSERT INTO contacts (name, age, birthday) VALUES ('Wes', 43, '1969-05-01') RETURNING id;
SELECT * FROM table_name WHERE age >= 18;
SELECT * FROM contacts WHERE NOT age >= 18;
UPDATE contacts SET name = 'Wes Anderson' WHERE id = 1;
DELETE FROM contacts WHERE id = 1;
DROP TABLE table_name; # From the database that holds the table.
DROP DATABASE test_database; # From the $USER database.
```

## Common psql Commands

------------------------------------------------------------------------

- List all databases: `\l`
- Connect to database: `\c database_name`
- List tables in current database: `\dt`
- List columns in a table: `\d table_name`
- Exit out of help menu: `\q`
- See a list of all psql commands: `\?` (Press the down arrow to scroll through, or `q` to exit list.)

## Common Terminal Commands

------------------------------------------------------------------------

- `$ psql` to launch psql.
- `$ postgres` to launch postgres.
- `CMD` + `T` (or *Terminal \> Shell \> New Tab* from menu options) to open a new tab in the Terminal. This allows you to run postgres and psql at the same time in a single terminal window.

## Common Column Types

------------------------------------------------------------------------

- `int`
- `float`
- `varchar`
- `text` (for long strings of text)
- `timestamp`
- `boolean`

## Operators for `WHERE` clauses

------------------------------------------------------------------------

- `=`
- `!=`
- `>`
- `<`
- `>=`
- `<=`
- `BETWEEN`
- `LIKE`
- `IN`
