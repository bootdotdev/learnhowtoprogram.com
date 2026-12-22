Okay, your turn. Practice adding some interactivity to your web pages:

- Continue on from the `talk.html` page from the last lesson. I only added the deleting functionality to one of the buttons. Now, you add it to the other ones.
- Add a feature so that each message has an "x" next to it. When you click the "x", it should delete the line.
- Make a "cat vs dog" page - if you click a button for the cat to meow, the dog should bark back, and vis versa. Include the same deleting functionality as in `talk.html` (but re-write the code yourself!).
- Extra credit: Have you noticed how there's a lot of repetition in you JavaScript? On `talk.html`, there's three sections that select a button, attach a click event listener, and pass a callback that looks the same except for the message. The only things that differ among them are the ID of the button and the message. Eliminate this repetition by creating a function that accepts two arguments for the ID and the message, and then finds the appropriate button and binds a callback with the appropriate message.
