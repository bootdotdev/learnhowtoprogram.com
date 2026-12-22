My favorite number is 13. Write a `favorite_number?` method that takes a number as an argument. If it's less than 13, it should return the string "Little higher..."; if it's more than 13, it should return "Little lower..."; and if it's 13, it should return "That's my favorite number!"

Use indentation to make your code easy to read. Not indenting might save you a few fractions of a second, but it will cost you enormous headaches when something goes wrong and you can't figure out why. Here's what good indentation looks like:

``` prettyprint
def my_method
  if #something
    #do something
  elsif #something else
    #do something else
  end
end
```

In Ruby, it's conventional to use two spaces for indentation. In Sublime, you can set this on the bottom toolbar under *Tab Size* - set it to *2* and check *Indent Using Spaces*. This makes your code easier to read than larger tab sizes, and also, by using spaces instead of actual tabs, ensures that it displays consistently in different editors (some editors interpret tabs differently than other). To make this the default in Sublime, click the *Sublime Text 2* menu, go to *Preferences*, and choose *Settings - User*. Replace the (mostly-empty) contents of the file with:

``` prettyprint
{
  "tab_size": 2,
  "translate_tabs_to_spaces": true
}
```

Here are your unit tests:

> `favorite_number(12)` should equal `'Little higher...'`.  
> `favorite_number(14)` should equal `'Little lower...'`.  
> `favorite_number(13)` should equal `'That's my favorite number!'`.
