Before we learn some more advanced concepts, I want to show you one more type of objects: **hashes**.

Hashes are like phonebooks. Open up IRB and try this:

``` prettyprint

  phones = {"Elizabeth" => 4155551212, "Robert" => 6505551212, "Christopher" => 5105551212}
  phones["Elizabeth"]
```

It's sort of like an array, but instead of using a numbered index to retrieve an element from an array, we use use a **key** to retrieve the **value**.

The `=>` is called a **hash rocket**; the key is on its left, and the value is on the right.

You can update values in an existing hash like this:

``` prettyprint

  phones["Elizabeth"] = 3105551212
  phones
```

One thing to know about a hash is that, unlike an array, it doesn't store its elements in any particular order.

Make nicknames for your friends, put them in a hash, and then retrieve their real names using their nickname as a key.

Make a hash containing menu items and their prices at a restaurant. Then use the `each` method to lower all of the prices by 20%.

At this point, you should be able to find the Ruby documentation on Hashes without me linking to it.
