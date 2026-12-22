Rails includes a feature called the asset pipeline for managing your CSS and JavaScript. The asset pipeline does two things, according to the [Rails Guide](http://guides.rubyonrails.org/asset_pipeline.html): "The asset pipeline provides a framework to concatenate and minify or compress JavaScript and CSS assets. It also adds the ability to write these assets in other languages such as CoffeeScript, Sass and ERB."

First, let's learn about one of these other languages: **Sass**. Start off by reading the official [introduction to Sass](http://sass-lang.com/guide).

Next, let's learn about the other main language supported by the asset pipeline: **CoffeeScript**. Check out the [CoffeeScript overview](http://coffeescript.org/) on its homepage.

Sass (and it's cousin [Less](http://lesscss.org/)) are becoming very popular, because CSS is so limited in its abilities (e.g. lack of variables) and encourages poor organization (e.g. lack of nesting). CoffeeScript has become somewhat popular, but I think it's popularity has started to wane somewhat, as only Rubyists make such a fuss about semicolons and curly braces. I'd encourage you to get comfortable with the basics of Sass, which shouldn't be hard because it's so similar to CSS; CoffeeScript is optional.

Now, let's learn about the asset pipeline. The [asset pipeline Rails Guide](http://guides.rubyonrails.org/asset_pipeline.html) is great, but a bit dense and parts of it may be over your head right now. So, I'm going to point you to a few specific sections to read:

- [Manifest Files and Directives](http://guides.rubyonrails.org/asset_pipeline.html#manifest-files-and-directives)
- [Preprocessing](http://guides.rubyonrails.org/asset_pipeline.html#preprocessing)
- [Use in development](http://guides.rubyonrails.org/asset_pipeline.html#in-development)
- [Use in production](http://guides.rubyonrails.org/asset_pipeline.html#in-production) (just the intro section)

When you push to Heroku, Heroku automatically precompiles your asset pipeline for you. Pretty sweet!

Finally, let's learn how to use Bootstrap with the asset pipeline. Bootstrap has a [Sass-based gem](https://github.com/twbs/bootstrap-sass). The Readme is a little confusing, so again, I'm going to point you to specific sections:

- [Installing with Rails](https://github.com/twbs/bootstrap-sass#a-ruby-on-rails)
- [Usage with Sass](https://github.com/twbs/bootstrap-sass#sass) (note: you need to rename `application.css` to `application.css.scss` for the asset pipeline to correctly interpret it as Sass)
- [Usage with JavaScript](https://github.com/twbs/bootstrap-sass#javascript)

Now, you can add Bootstrap classes to your views!
