# Architecture

## Request path

Browser -> Flask routes -> Business logic -> Database

The response returns the same way. The route fills a Jinja2 template with the result
and sends the finished HTML page back to the browser.

## Responsibilities

- **Browser:** shows pages and sends requests (links, forms).
- **Flask routes:** receive a request, read its input, call the business logic, and
  return a rendered template or a redirect. Routes stay short.
- **Business logic:** holds the rules: stock checks, quantity limits, price and total
  calculation, order creation, status changes. Totals are always calculated here, on the server.
- **Database:** stores products, variants, users, orders and order items (SQLite via SQLAlchemy).

## Example: Add to cart

1. Browser sends POST /cart/add with a variant ID and quantity.
2. The route reads the input and calls the cart logic.
3. The logic checks the variant exists and the quantity is within stock (PR-08, PR-10 to PR-13).
4. The cart (stored in the session) is updated with the variant ID and quantity only.
5. The route redirects to the cart page, which reads current prices from the database.