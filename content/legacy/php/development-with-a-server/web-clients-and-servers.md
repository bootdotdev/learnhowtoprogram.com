You're about to learn your first web framework! But before we begin we'll address several concepts that apply to the internet in general. A series of lessons this week, all prefixed with *How the Web Works*, will walk through the basic concepts that create the Internet, and allow users to visit sites like those we're about to create. This will provide context to understand how our websites will function, both in our code and behind-the-scenes.

This first lesson will walk through the process by which our computers or devices locate, communicate with, and load websites and other resources.

## Internet Protocol (IP) Addresses

First let's discuss *the Internet*. When we use the term **Internet**, we're referring to millions of networks that are connected to allow devices (computers, laptops, phones, etc.) to communicate and access web content.

Similar to the address of your home, devices connected to the Internet have a unique address too. It's called an **Internet Protocol Address**, or [**IP Address**](https://en.wikipedia.org/wiki/IP_address) for short. This address is assigned by an [**Internet Service Provider (ISP)**](https://en.wikipedia.org/wiki/Internet_service_provider) (e.g. Comcast, CenturyLink, Verizon). Servers for websites also have IP addresses.

IP addresses are represented by four groups of three numbers separated by periods:

``` prettyprint
198.185.159.145
```

Sometimes there's an extra number after an IP address, separated from others by a colon `:` like this:

``` prettyprint
198.185.159.145:43
```

This additional number is a port number. A **port number** is like a home address having an additional mailbox or apartment number appended to the end. It indicates an even more specific location that information travels to at that address.

## Requests

We've covered two addresses so far: Device IP addresses, and website server IP addresses. Next we'll explore how these two addresses interact when we visit a website on an internet-connected device.

To access a website we make a **request** from a **client**.

- The **client** is usually a web browser, like Chrome, Firefox, Safari, etc., but can be anything that facilitates our interaction with the web.

- A **request** generally consists of entering a web address in a browser's URL bar, clicking a link, or submitting a form; essentially just anything that triggers us navigating to a new location on the web.

### Request Message

When we create a request, the client constructs a special message. Among other things, this message includes the web address we are sending a request to. (For example, when we click a link to visit this area of the website, the web address `https://www.learnhowtoprogram.com/courses` is included.)

This message is formatted using a strict set of rules, or protocol, called [Hypertext Transfer Protocol (HTTP)](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol) Continuing with the postal mail example, **Hypertext Transfer Protocol**, **HTTP** for short, is similar to formatting rules for addressing paper envelopes. We can't write an address *anywhere* on an envelope, or format it however we please. The postal service outlines distinct protocol for what information is required (street address, city, state, zip), how it's formatted, and where it's written on the envelope. Deviation from this protocol results in letters not reaching their destinations.

HTTP has similar standards. In order for the client to reach its destination, HTTP requires certain information be present and formatted in a specific manner. (Don't worry about *how* it must be formatted quite yet, we'll explore that in a later lesson on HTTP Requests.)

### Locating a Server's IP Address

After this message is constructed following HTTP protocol, it leaves the client, and the ISP collects that page's corresponding content from the server it resides in.

But before the server can be located, its IP address must be identified using the web address URL provided in the client's request message. This is the job of **Domain Naming System** ([DNS](https://en.wikipedia.org/wiki/Domain_Name_System)) servers.

There are hundreds of DNS servers that house databases to resolve web addresses to IP addresses. In our example, a DNS server matches `https://www.learnhowtoprogram.com/courses` to the IP address `104.28.25.13:443`. Our request message is then sent to that specific IP address, the server containing the [Learn How To Program website](https://www.learnhowtoprogram.com).

### Contacting the Server

The web server receives the message. Based on its contents, the server determines which **resource** is being requested or interacted with. For example, a request to view `https://www.learnhowtoprogram.com/courses` will gather the resources necessary to display our main *Courses* page. This resource is an HTML document. Depending on the specific site and its content, other resources like images, stylesheets, scripts and videos be gathered too.

## Responses

Once this content is collected, a **response** is sent from the website's server back to the client. This response contains all those resources necessary to load the page. The client interprets this response and the page is displayed in the browser window.

Then, when we interact with the site again by clicking a link or navigating to a different area, the whole process repeats!

This process we've just discussed can also be visualized in the following diagram:

## Other Client Types

One more important note: We're probably most familiar with making web requests through a browser. But *any* program can actually be a client! For instance, installed programs that automatically check for/downloads updates, apps running on a tablet, even a web server making a request to another web server. They all use the same HTTP protocol!

## Cheat sheet

## Terminology

------------------------------------------------------------------------

- **Client**: A computer program that sends a request to another program for data or services (e.g., a web browser is a client that sends requests to a web server).

- **Server** or **Web Server**: A computer program or device that uses HTTP to distribute information to a client.

- **Internet Protocol (IP) Address**: A set of numbers separated by periods that uniquely identifies a device on the Internet.

- **Port number**: Part of the addressing information used to identify the sender/receiver of requests at an IP address (e.g., 43 is the port number with this IP address: 198.185.159.145:43).

- **Internet Service Provider (ISP)**: A company that provides access to the Internet and assigns an IP address to the connecting device.

- **Hypertext Transfer Protocol (HTTP)**: A protocol that defines how requests are formatted, transmitted and processed between web clients and web servers.

- **Domain Naming System (DNS) Servers**: The "address book" of the Internet; servers that maintain all domain names and translate them to Internet Protocol (IP) addresses.

- **Web Resource**: The target of a web address; Examples of web resources include files, documents, images, videos, stylesheets, scripts.

## Additional Resources

------------------------------------------------------------------------

To further explore any of these concepts, visit the following articles linked in this lesson:

- [Web Server](https://en.wikipedia.org/wiki/Client%E2%80%93server_model)

- [Client](https://en.wikipedia.org/wiki/Client_(computing))

- [IP Address](https://en.wikipedia.org/wiki/IP_address)

- [Internet Service Provider (ISP)](https://en.wikipedia.org/wiki/Internet_service_provider)

- [Hypertext Transfer Protocol (HTTP)](https://en.wikipedia.org/wiki/Hypertext_Transfer_Protocol)

- [Domain Naming System (DNS)](https://en.wikipedia.org/wiki/Domain_Name_System)
