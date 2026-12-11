# Database design (version 1)

## Tables

- **users**: customers and administrators (role column)
- **categories**: Suits, Shirts, Trousers, Accessories
- **products**: product details; archived instead of deleted
- **product_images**: images per product (version 1 uses one)
- **product_variants**: one size and colour of a product, with its own stock
- **orders**: a placed order, with a snapshot of delivery details and totals
- **order_items**: lines of an order, with a snapshot of name, size, colour and price

## Diagram

```mermaid
erDiagram
  CATEGORIES ||--o{ PRODUCTS : contains
  PRODUCTS ||--o{ PRODUCT_IMAGES : has
  PRODUCTS ||--o{ PRODUCT_VARIANTS : has
  USERS ||--o{ ORDERS : places
  ORDERS ||--|{ ORDER_ITEMS : contains
  PRODUCT_VARIANTS ||--o{ ORDER_ITEMS : "bought as"
  USERS {
    int id PK
    string name
    string email UK
    string password_hash
    string role
    datetime created_at
  }
  CATEGORIES {
    int id PK
    string name UK
  }
  PRODUCTS {
    int id PK
    int category_id FK
    string name
    string description
    int price_cents
    bool is_active
    datetime created_at
  }
  PRODUCT_IMAGES {
    int id PK
    int product_id FK
    string filename
    string alt_text
    int position
  }
  PRODUCT_VARIANTS {
    int id PK
    int product_id FK
    string size
    string colour
    int stock_quantity
    bool is_active
  }
  ORDERS {
    int id PK
    string order_number UK
    int user_id FK
    string status
    int subtotal_cents
    int delivery_fee_cents
    int total_cents
    string full_name
    string phone
    string street_address
    string suburb
    string city
    string province
    string postal_code
    string delivery_notes
    datetime created_at
  }
  ORDER_ITEMS {
    int id PK
    int order_id FK
    int product_variant_id FK
    string product_name
    string size
    string colour
    int quantity
    int unit_price_cents
  }
```

## Design rules

- Money is stored as whole cents (R1,899.00 is 189900). Columns end in `_cents`.
- Email is unique and stored in lowercase.
- Each product has at most one variant per size and colour (unique together).
- Products and variants are archived (is_active = false), never deleted, so order history stays intact.
- Order items copy the product name, size, colour and price at purchase time.
- Orders store the delivery fee charged at that time.
- The cart is not a table: it lives in the session (variant ID and quantity only).
- The delivery fee is a single configuration setting, not a table.
- Table names `users` and `orders` avoid SQL reserved words.