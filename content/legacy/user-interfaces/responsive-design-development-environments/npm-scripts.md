In the last lesson we tried to run the `$ webpack` command, but received a warning telling us to specify whether the project is in development, or production mode. So we added this info to our command, like so:

``` prettyprint
$ webpack --mode development
```

Then it worked without error! Additional information added to a command, preceded by hyphens like this, are called **flags**.

## npm Scripts

Remembering to add the `--mode development` flag to our Webpack command isn't *too* inconvenient. But we can actually make this process easier. Notice this section in *package.json*?

package.json

``` prettyprint
...
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  }
...
```

`scripts` refers to code that runs in the terminal to complete a task. And `test` is a type of script that came with this file by default.

### Running npm Scripts

We run `scripts` included in *package.json* by preceding them with `npm run` in the command line. So we can try out this `test` script by running the following in our project:

``` prettyprint
$ npm run test
```

The terminal will respond with this:

    echo "Error: no test specified" && exit 1

    Error: no test specified
    npm ERR! Test failed.  See above for more details.

Hmm. Notice this matches text from *package.json*:

package.json

``` prettyprint
...
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  }
...
```

So, we ran that `test` script from *package.json* by preceding it with `npm run`, like this: `$ npm run test`. Then npm spat the content associated with `test` in *package.json* into the terminal. Following this same pattern, we can define scripts that insert *whatever we want* into terminal; including other commands!

### Writing npm Scripts

We'll add the following to *package.json*:

package.json

``` prettyprint
...
"scripts": {
  "build": "webpack --mode development",
  "test": "echo \"Error: no test specified\" && exit 1"
},
...
```

If we run `$ npm run build`, npm will insert the text associated with the `build` entry in `scripts` into the terminal. In this case, the `$ webpack --mode development` command! This command is then run, and our project is bundled.

It might not feel efficient to just map one command to another command like this, but it's actually best practice! You see, `build` is standard naming convention for scripts that compile or bundle a project. So by mapping *whatever* our bundling command is to the standardized `$ npm run build` command, *any* developer can use this same industry standard to launch our project. And we don't have to remember that `--mode development` flag either!

**Map your Webpack bundle command to the npm `build` command in all future projects.** We'll explore other helpful npm scripts in future lessons too!
