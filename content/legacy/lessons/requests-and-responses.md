# Sorry

This video isn't available. The owner has been notified.

## Text version:

So far, everything we've built has been contained within the code we write. But one of the greatest features of the web is the ability to have web pages and sites interact with each other. Let's learn how to make web pages that exchange information with other sites.

First, let's dive deeper into how the web works. Open a new tab in Chrome and pop open the JavaScript console, then click on *Network* on the tabs along the top. Now, enter *www.epicodus.com* in the address bar. When you press *Enter*, you'll see a bunch of stuff pop into the window. Whenever you view a web page in a browser, your browser sends a series of **requests** to a web server, which returns a **response** containing the HTML (and CSS, JavaScript, images, etc.) that your browser renders into the web page. The protocol that browsers and web servers use to communicate with each other is **HTTP**, or **Hypertext Transfer Protocol**.

Now, let's look more closely at what happened when we loaded www.epicodus.com. Each row in the Network panel represents some resource the page loaded. The first column tells you the file name and the path it was loaded from. The second column tells you the *HTTP method* used to retrieve the resource. Your web browser uses the GET method of HTTP to retrieve web pages and other information from web servers. HTTP methods indicate the type of action that the server should perform. The GET method is used for retrieving information. There are several other HTTP methods, but the only other one that web browsers implement is the POST method, which is used to change information on the server. We'll learn more about POST and other methods in a bit.

In the third column, you can see the *status* of the request. A successful request returns the status 200. If you've already downloaded the resource before, you might see the status 304, which means that the resource hasn't changed, so there's no need to download it again. Another common status is 301 to redirect to a new page; if you visit *epicodus.com*, you'll be redirected to *www.epicodus.com*, and you'll see a 301 status on the top of the network panel.

In the fourth column, you can see the type of resource that was returned.

To summarize, an HTTP request consists of a method (e.g. GET or POST) and the path to the resource (e.g. http://www.epicodus.com/students.html). The request can also contain headers and a body, which we'll learn about later. An HTTP response has a status (e.g. 200 or 304), headers (e.g. type="text/html"), and a body (e.g. the actual HTML or image).

Every time you load a new web page, you make an HTTP request and receive a response. But web pages can make requests and handle responses themselves without loading an entirely new page. For example, if you go to Google, open the network panel, and start typing a search, you'll notice that the page keeps making requests. This is called *AJAX*, which stands for *Asynchronous JavaScript and XML*. It works by using JavaScript to send a request, receive the response, and then update the page. The name AJAX is a little outdated - when AJAX was first introduced, the responses would generally be in an XML format, but these days, the responses are often simply in JavaScript.

Okay, enough of the theory. Let's use JavaScript to make some requests ourselves.
