The last few lessons introduced tons of flexbox properties. While this is a long list, keep in mind the CSS necessary to 'manually' organize layouts with `position`, `float`, and other properties would require much more CSS than flexbox!

And, despite the brevity of CSS required for flexbox layouts, as opposed to 'old fashion' float-based layouts, there's *still* a few shortcuts we can use to make flexbox CSS more DRY.

## Flexbox Shortcuts

There are two main shortcuts we can employ to keep our flexbox CSS DRY:

1.  The `flex-flow` rule can be used to set multiple flexbox properties on a parent flex container.

2.  The `flex` property can declare multiple flexbox properties on a child flex item.

### `flex-flow` Shortcut for Flex Containers

`flex-flow` on a parent can specify `flex-direction` and `flex-wrap` properties in the same style declaration. We simply use the `flex-flow` property and provide both `flex-direction` and `flex-wrap` values in the following order:

``` prettyprint
.parent {
  flex-flow: (FLEX-DIRECTION) (FLEX-WRAP);
}
```

For example, the following CSS:

``` prettyprint
.parent {
  display: flex;
  flex-direction: column;
  flex-wrap: wrap;
}
```

Could be shortened into this:

``` prettyprint
.parent {
  display: flex;
  flex-flow: column wrap;
}
```

### `flex` Shortcut for Flex Items

Similarly, we can use the `flex` property on flex item children to specify their `flex-grow`, `flex-shrink` and `flex-basis` values in a single declaration, using the following format:

``` prettyprint
.child {
  flex: (FLEX-GROW) (FLEX-SHRINK) (FLEX-BASIS);
}
```

Which means the following CSS:

``` prettyprint
.child {
  flex-grow: 0;
  flex-shrink: 0;
  flex-basis: 150px;
}
```

Could be condensed into this:

``` prettyprint
.child {
  flex: 0 0 150px;
}
```

## Additional Materials and Resources

If you'd like to learn more about flexboxes, we've compiled the following list of recommended resources:

### Quick Reference

In addition to our lessons on flexbox, here are several quick-reference guides and cheatsheets:

- The *[Flexbox One Page Cheat Sheet](https://gapintelligence.com/blog/2017/the-flexbox-one-page-cheat-sheet)* created by Eric Gomez for Gap Intelligence.

- Joni Trythall's [Flexbox Cheatsheet](http://jonibologna.com/flexbox-cheatsheet/), which includes a handy flowchart to help determine which flexbox properties to employ for which end results.

### Sandboxes and Experimentation

The following tools allow us to experiment with flexbox elements in a live 'sandbox':

- Bennett Feely's *[Flexplorer](http://bennettfeely.com/flexplorer/)* tool allows us to experiment with applying different combinations of properties to a flexbox container.

- This [Flexbox Playground](https://codepen.io/enxaneta/pen/adLPwv) by CodePen user [Gabi](https://codepen.io/enxaneta/) allows us to observe the effects of individual flexbox properties.

### Lessons and Other Material

- CSS Tricks' *[A Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)* offers a comprehensive guide to flexbox basics.

- *[Solved by Flexbox](https://philipwalton.github.io/solved-by-flexbox/)* by Philip Walton demonstrates how common layout issues can be easily resolved with flexbox.

- *[Coding A Navbar in 7 Simple Steps With Flexbox](https://www.youtube.com/watch?v=hn7MNdfn10k)* by Ryan Bonhardt demonstrates flexible navbars.

- *[Flexbox: Real Layout Examples](https://youtu.be/k32voqQhODc)* by LearnWebCode offers examples use cases of flexboxes.

- *[Designing A Product Page Layout with Flexbox](https://css-tricks.com/designing-a-product-page-layout-with-flexbox/)* by CSS-Tricks demonstrates how an E-commerce platform can use flexbox to create an aesthetically-pleasing storefront.

- *[How to Build a News Website Layout with Flexbox](http://webdesign.tutsplus.com/tutorials/how-to-build-a-news-website-layout-with-flexbox--cms-26611)* by Tuts+ offers more real-world examples of creating layouts with flexbox.
