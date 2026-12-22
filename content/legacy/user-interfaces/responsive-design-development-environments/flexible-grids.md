As we've discussed, responsive web layouts are created with three ingredients:

> 1.  A flexible, grid-based layout
> 2.  Flexible images and media
> 3.  Media queries

The last lesson discussed media queries. This lesson will discuss that first item on the list; **flexible grids**. We'll learn what they do, and how they can be used to create beautifully-responsive layouts.

## Flexible (or Fluid) Grids

The term **flexible grid** was also introduced by Ethan Marcotte (yep, same person who coined *responsive design*) in an article titled *[Fluid Grids](http://alistapart.com/article/fluidgrids)*, which tells the story of redesigning a client's content-heavy site. The client wanted their design to resize with the browser window, but this created a serious hurdle...you see, there simply weren't any grid-based responsive options back in 2009. They were all *very* rigid. So Marcotte had to develop his own. And after a series of attempts he found a solution:

> ...as I was working on relative font sizing, that’s when it hit me: every aspect of the grid–and the elements laid upon it–can be expressed as a **proportion relative to its container**...This will allow us to convert our design’s pixel-based widths into percentages, and keep the proportions of our grid intact as it resizes.
>
> In short, we’ll have a **fluid grid**.

This is an important distinction. **Fluid/flexible grids *do not* inherently refer to flexboxes, or even a feature called CSS grids** (that we'll explore in the next lesson). They're a *general type* of layout that has existed long before either of these features. We *could* create a flexible grid layout with CSS grids or flexboxes, yes, but they're not the only approach. Just remember that "flexible grid" is a general term, whereas CSS Grids and Flexboxes are specific CSS features.

Marcotte provides an example of a fluid grid layout in his *[Fluid Grids](http://alistapart.com/article/fluidgrids)* article. Check out the following web layout. Pretty standard, right?

Here's that same layout with grid lines superimposed:

Notice how elements and areas of the layout line up perfectly on this grid. Then notice how each area of the grid retains proportions as the viewport resizes:

Fluid grid layouts are the combined use of relative values *and* a media query-based grid system. They aim to be structural rigid enough to organize content consistently, yet still flexible enough to dynamically resize for any viewport.

Grids are a construct that abstracts other tools. So it's difficult to declare precise rules for their usage. There's no single, universal best practice for flexible grid-based layouts. They differ greatly depending on needs of the specific project. That said, the priorities of flexible grids lie on a spectrum;

- On one end exists the snappy, rigid design focusing on displaying content in the clearest, most consistent way possible.

- On the other end exist flowing grids that maintain the same viewport ratio regardless of screen size. These grids gently decrease or increase their content sizes as the browser window expands or contracts, as opposed to "snapping".

And responsive layouts can exist anywhere between these two ends of the spectrum.

## Examples

Here are two examples that prioritize these goals differently. Visit each and expand/contract your browser window to observe how they change:

### [Deutsche & Japaner](http://deutscheundjapaner.com/)

This slick agency site has an highly-stylized grid system brimming with media. As we resize the browser window, we see grid sections are dictated by relative values (pictures, for example, take up 100%, 50%, or 25% of the screen width). At media breakpoints the grid changes shape drastically.

### [NPR News](https://www.npr.org/)

In contrast, NPR's homepage uses a simple grid with lots of margin to keep content cleanly separated. Notice there are also fewer breakpoints. This prevents article titles from "snapping" or "jumping" out of visual focus, as they would if the grid changed drastically over more than three breakpoints.

What other differences do you notice between these two? Is there one you're more drawn toward? Do you think different content is best represented by different approaches? How will the grids *you* use maximize user experience?
