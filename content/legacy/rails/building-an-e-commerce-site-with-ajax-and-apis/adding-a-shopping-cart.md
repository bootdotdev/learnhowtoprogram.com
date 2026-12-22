Let's add a shopping cart to a Rails application. Users will be able to add and remove items from their shopping carts. They’ll also be able to view their shopping carts and see an updated total price for their orders. We'll use highly abstracted class names such as `Product`, `Order` and `Order_Item` so our shopping cart code is reusable for other applications we make in the future.

## Setting Up Our Schema

First, we'll build our schema. For now, our schema will be very basic.

Let’s briefly go over these tables.

**Accounts:** We’ll start with the `accounts` table. Why have `accounts` instead of `users`? If your application includes Devise for authentication, the Devise User model should be kept separate from your application logic. In this example, a `User` would have a one-to-one relationship with an `Account`. Even if you use bcrypt or other authentication, any table that stores passwords should be kept separate from other tables in the database for security purposes. We'll leave it to you to set up authentication on your own. Note that it's a bit more challenging to set up the one-to-one relationship between `Account` and `User` and get it all working with authentication. So while it's a best practice to separate out tables in this way, it's by no means required. If you choose not to do the one-to-one relationship, then there'd be no `Account` model, just a `User` model (which would take the place of the accounts table in the illustration above).

**Products:** This is fairly self-explanatory. Our products will have a name and price. Each `product` will have many `order_items`. You may want to add Paperclip for images and other fields such as description. Note that price should be a `BigDecimal` field. We'll use `BigDecimal` because it has more precision than `Float`, which can have rounding errors due to the way binary numbers are stored in memory. Floats are computed more quickly but `BigDecimal` should be used when working with currency.

**Orders:** Our orders need to have a `status`. For instance, are they `pending` or `shipped`? An `order` belongs to a `user` and a `user` can have many `orders`.

Our orders also need to have a `total_price` which will be updated each time an item is added or subtracted from a customer's shopping cart. Once again, this is very basic. You may also want to consider fields for `tax`, `shipping`, and `subtotal` as well as for the total price. Most real world orders also include an order number so they can be tracked.

**Order_items:** Our `order_items` belong to both `products` and `orders`. An `order` can have many `order_items`. This way, a customer can put many products into a shopping cart. A `product` can have many `order_items` as well, since many customers could order the same product.

Alternatively, we could create a `has_many :through` relationship between `products` and `orders`. If we did that, the `quantity` field would be on the join table instead. For simplicity's sake, we are using one-to-many relationships instead (where `product_items` belongs to both `products` and `orders`).

Go ahead and set up your database. You can start with this barebones schema or customize your schema further.

## Getting Started

Our application will need the following:

- **Models:** Add models for *product.rb*, *order.rb*, and *order_item.rb* and then set up your model relationships. Here are the relationships we're using: OTM between `product` and `order_item`, OTM between `order`and `order_item`. We won't cover setting up a OTM relationship between an `account` and `orders` here, but you can add that later if you choose to include authentication in your application.
- **Routes:** Add routes in `config/routes.rb` for `products` and `order_items`. Don't worry about the cart just yet.
- **Seeding the Database:** Create a seed file for products and run `$ rake db:seed`.

Now we're ready to build our shopping cart!

## Building a current_order helper method

We'll start by adding a `current_order` helper method to our Application Controller so it's available to all controllers and views. This will provide similar functionality as Devise's `current_user` helper method. Instead of determining the current user, though, we'll have access to the current order.

controllers/application_controller.rb

``` prettyprint
class ApplicationController < ActionController::Base
  protect_from_forgery with: :exception
  helper_method :current_order

  def current_order
    if session[:order_id]
      Order.find(session[:order_id])
    else
      Order.new
    end
  end
end
```

Let's quickly summarize what this method does. When `current_order` is called, we'll check if there's an `order_id` associated with the session and then find that order. If there isn't, we'll create a new order.

We've also added `helper_method :current_order`, making this method available to our controllers and views.

We haven't created a `session[:order_id]` yet, but we'll get to that soon.

## Adding an Item to the Cart

Our *index.html.erb* should have an "Add to Cart" button for each product, so our *index.html.erb* should include code like this:

views/products/index.html.erb

``` prettyprint
 <% @products.each do |product| %>
  <p><%= product.name %> | <%= number_to_currency product.price %>
  <%= form_for @order_item do |f| %>
    <%= f.hidden_field :product_id, value: product.id %>
    <%= f.number_field :quantity %>
    <%= f.submit "Add to cart" %>
  <% end %></p>
<% end %>
```

Let's go over a few things here. First, we have the `number_to_currency` helper method. This built-in Rails helper method automatically converts the price to a currency format. Check out the [documentation](http://api.rubyonrails.org/classes/ActionView/Helpers/NumberHelper.html#method-i-number_to_currency) on Rails number helpers for more information.

Next, we specify that our form is for `@order_item`, **not** product. Remember, we don't want to save products to the shopping cart. We want to save `order_item`s to each order instead. Passing in a hidden field for the `product_id` will allow us to associate an `order_item` with the correct product.

Once we add this form, our *index.html.erb* page doesn't work anymore. That's because we need to define our `@order_item` instance variable in *products_controller.rb*. We'll modify the index route to look like this:

controllers/products_controller.rb

``` prettyprint
def index
  @products = Product.all
  @order_item = current_order.order_items.new
end
```

When a user submits the form, a new `order_item` will be instantiated inside of `current_order`, so it will be available to the create route in *order_Items_controller.rb*.

If we load the products index page and click the "Add to Cart" button, we get an error: `Unable to autoload constant OrderItemsController`.

Of course. We haven't made the corresponding controller action yet. Note that the form is automatically looking for a create action in *order_items_controller.rb*, not *products_controller.rb*. Remember, we specified form_for @order_item, not @product.

Let's add *order_Items_controller.rb* along with the code to add an item to the shopping cart.

controllers/order_items_controller.rb

``` prettyprint
class OrderItemsController < ApplicationController

  def create
    @order = current_order
    @item = @order.order_items.new(item_params)
    @order.save
    session[:order_id] = @order.id
    redirect_to products_path
  end

  private

  def item_params
    params.require(:order_item).permit(:quantity, :product_id)
  end
end
```

We start by calling `current_order`. Because we haven't set `session[:order_id]` yet, our `current_order` method in *application_controller.rb* will set `@order = Order.new`. We add the `order_item` to the order and then save the order. Finally, we set the value of `session[:order_id]` to our newly instantiated `@order.id`. The next time `current_order` is called, it will automatically find the correct order for `@order`. No messy global variable necessary! Our Rails session will keep track of `[:order_id]` for us. The `[:order_id]` value will remain until the browser's cache is cleared (removing the cookie that holds the `[:order_id]`) or we execute code that clears its value.

We can use the Rails console to confirm that order_items are properly being saved to our order. Try adding a product to the shopping cart. In the Rails console, put `Order.first.order_items`.

## Viewing and Updating the Shopping Cart

Now it's time to add a shopping cart so our customers can see the items they’ve added. Let's add *carts_controller.rb*:

controllers/carts_controller.rb

``` prettyprint
class CartsController < ApplicationController

  def show
    @order_items = current_order.order_items
  end
end
```

Once again we access the `current_order` to determine the`order_item`s for the customer's order. We can now use the instance variable `@order_item`s to access all the `order_item`s in *views/carts/show.html.erb*. We only need a show route for our cart so our routes should reflect that:

config/routes.rb

``` prettyprint
resource :cart, only: [:show]
```

Note that we're using `resource` instead of `resources`. You can run `$ rake routes` to see the difference between the two. The key difference is that the routes are changed from plural to singular because a customer will have only one shopping cart. Now we have */cart/:id* instead of */carts/:id*. By default, `resource` doesn't create an `index` route (since there's no need to show all carts when we only have one). That's not a factor here since we only want the show route, but you should be aware of this difference.

Here's the view for our shopping cart:

views/carts/show.html.erb

``` prettyprint
<% if @order_items.any? %>
  <% @order_items.each do |item| %>
    <p><%= item.product.name %> | <%= link_to "Delete", order_item_path(item), :data => {:confirm => "You sure?", :method => "delete"} %></p>
    <p> Unit Price: <%= number_to_currency item.product.price %> | Quantity: <%= item.quantity %> | Total Price: <%= number_to_currency (item.product.price * item.quantity) %></p>
  <% end %>
  <p>Your Total: <%= number_to_currency current_order.total_price %></p>
<% else %>
  <p>Your shopping cart is empty.</p>
<% end %>
```

This is very basic. Our shopping cart shows each `order_item`, including the quantity and price of that item. We've also added an option to remove an item from the shopping cart with a delete path. Let's add the code for the destroy path in the *order_items.rb* controller:

order_items_controller.rb

``` prettyprint
  def destroy
    @order = current_order
    @item = @order.order_items.find(params[:id])
    @item.destroy
    @order.save
    redirect_to cart_path
  end
```

The code here is straightforward. However, why should we save `@order`? When `@item` is destroyed, the order's `order_item`s are properly updated.

Let's answer that question by addressing an issue with our shopping cart view. The current order's `total_price` is `0` even if we add items to the shopping cart. Remember, our orders also have `status` and `total_price` fields. The total price of the order should be updated whenever changes are made and the order status should be updated to "In progress" when it's created.

We can quickly add this functionality with a few callbacks. Here we go:

models/order.rb

``` prettyprint
class Order < ApplicationRecord
  has_many :order_items
  before_save :update_total
  before_create :update_status

  def calculate_total
    self.order_items.collect { |item| item.product.price * item.quantity }.sum
  end

  private

  def update_status
    if self.status == nil?
      self.status = "In progress"
    end
  end

  def update_total
    self.total_price = calculate_total
  end
end
```

We have two callbacks here: `before_save :update_total` and `before_create :update_status`.

`update_total` is a `private` method that will call the `calculate_total` method and then update the `total_price` of the order.

`update_status` is a `private` method that will change the status of the order to `"In progress"` as long as order's status is nil. An order should only have a `nil` status when it's first created, which is when we'll want to change its status to `"In progress"`.

We also have a `public` method: `calculate_total`. This method is `public` so it can be used in our views if we need it. Remember that methods should be `private` if they'll only be called in the model. If you'll need them in other parts of the code such as the controller, they'll usually be `public`. (Methods can also be `protected` as well, but that's beyond the scope of this lesson.)

If there are any `order_item`s, then we'll take the price of each item, multiply the price by its quantity, and put the value in an array. We'll then sum the array to get the total price of the order.

Now it should be clear why we're saving the order in the `order_item` destroy path. This ensures that the `update_total` callback is triggered, which will update the `total_price` each time we delete an `order_item`.

Our shopping cart is still very basic. Customers can add and remove products from their shopping carts and also see the total price of their orders. This week you'll get the chance to build your own e-commerce sites and customize this shopping cart further.
