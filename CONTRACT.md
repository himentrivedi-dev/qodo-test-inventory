# Inventory service contract

- `POST /reservations`: product_id and positive quantity.
- Known products: sku-100 and sku-200.
- Returns reserved quantity and remaining stock.

Consumer: qodo-test-orders. Inventory reservation is a prerequisite for order confirmation.
