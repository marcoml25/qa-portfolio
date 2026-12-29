# Checkout | Test design
Assume a cart contains one item priced at $15.00, stock is 5, and shipping and tax are zero. Reset the cart before each case. Run on desktop Chrome and mobile Safari. Capture build, OS, browser and order ID for any failure.

| ID | Action | Expected result |
|---|---|---|
| C01 | Set quantity to 5 and proceed | Checkout total is $75.00. |
| C02 | Enter 6, then try to continue | Stock limit is explained. No order is created. |
| C03 | Set quantity to 0 | Item is removed. Checkout is disabled for an empty cart. |
| C04 | Double-tap Pay during a slow response | One order, one capture, one confirmation. |
| C05 | Drop connection after the server accepts payment. Reconnect and retry the same order. | The original confirmation returns. No second charge. |
| C06 | Submit a declined payment and retry with a valid test card | The cart survives the decline. Only the successful attempt contributes to paid total. |

## Investigation
For C04 and C05, compare the order ID on the confirmation page with the API response. Compare the amount due with the net captured amount in SQL. A single confirmation screen alone cannot establish that the charge happened only once.
