If you'd like to follow along with the next lessons, you'll need to install a database. We're going to use **PostgreSQL**, or **Postgres** for short. Postgres is a popular database that uses **SQL**, or **Structured Query Language**, the standard language of databases. Other databases that use SQL are SQLite, MySQL, Microsoft SQL Server, and Oracle databases. They all have different implementations and features, but the common, basic SQL commands that we're going to learn are fairly standard among all of them.

## Nitrous.io

If you have Windows or an old Mac and are using Nitrous.io, it's easy to set up Postgres. Run `$ parts install postgresql` to install it, then `$ parts start postgresql`.

## Mac

Homebrew makes it really easy to install Postgres. Just run:

    $ brew install postgres

After it finishes installing, you'll need to configure your computer a bit. First, you need to tell Postgres where to find the database cluster where your databases will be stored:

    echo "export PGDATA=/usr/local/var/postgres" >> ~/.bash_profile

This command will help some programs find Postges more easily:

    echo "export PGHOST=/tmp" >> ~/.bash_profile

To load these configuration changes, run:

    source ~/.bash_profile

To start the Postgres server, simply run:

    postgres

You'll have to leave that window open while you need the server. To stop the server, press Ctrl + C (\_not\_ Cmd + C). If you want Postgres to boot at startup and run in the background, run:

    ln -sfv /usr/local/opt/postgresql/*.plist ~/Library/LaunchAgents

And to start it now (since it won't boot automatically until you restart your computer), run:

    pg_ctl start

The computers at Epicodus are configured to have Postgres launch at startup, so you don't need to start it manually in class.

To prepare for the next lesson, create a default database with your computer's username:

    createdb $USER

And you're done.
