It's easy to mistype a phone number and accidentally only enter six digits, or forget to include the ".com" at the end of an email address. Computer programs often check user input to make sure that it is valid according to some internal specifications. Before running those checks, they usually transform the input into some standard form: for example, by taking out all non-numeric characters from a phone number.

Here are some features around validation for you to build:

- Users sould receive an error and be prompted to re-enter the phone number if they input a number that is not 10 digits.
- Users sould receive an error and be prompted to re-enter the mailing address if they input an address that includes an invalid state or zip code.
- Users sould receive an error and be prompted to re-enter the email address if they input an invalid email.
- Phone numbers should be displayed in the format (234) 567-8901.
- Street names and cities should be displayed in title case (first letter capitalized).
- Email addresses should be displayed in all lowercase.

Here are a couple hints.

Normalize the data before validating.

For mailing addresses, ask the user to input one piece of information at a time - street address, city, state, and zip. Model each one with its own class. For business addresses, you might have them inherit from the regular address, and have a field for the business name. Validating the state will require you to get a list of every state and check to make sure the user inputs a value from that list.

To validate emails, you'll need to use a **regular expression**, or **regex**. A regex describes the format of some data; for example, it could describe that an email starts with some string, then has an "@", then comes another string, then a ".", and finally another string of no more than four characters. You can search online to find prebuilt regexes for many common validations, like emails, dates, and URLs. Or, you can use [Rubular](http://rubular.com/), a tool to play around with regexes and sample strings, to create your own. To figure out how to actually match input to a regex validation, check out the Ruby documentation.

Create a `valid?` method that tells if an object passes validation.

If an object doesn't pass validation, return `false` from `save` and don't persist it to the database. If it does pass validation, return `true`.
