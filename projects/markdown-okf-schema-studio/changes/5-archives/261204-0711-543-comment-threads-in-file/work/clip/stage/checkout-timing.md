# Checkout page: timing budget

The checkout page is ready in under one second. Each step has its budget.

| Step | Side | Budget |
| --- | --- | --- |
| Load the cart | Backend | 120 ms |
| Compute prices and tax | Backend | 300 ms |
| Render the summary | Frontend | 80 ms |
| Show the payment form | Frontend | 200 ms |
