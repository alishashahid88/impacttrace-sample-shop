# ImpactTrace Sample Shop - Project Reference

## 1. Business Rule

Standard shipping adds a fixed fee of 5.

The order total is calculated using:

Subtotal + Standard Shipping Fee

## 2. Expected Function Calls

The `calculate_order_total()` function in `orders.py` performs the following operations:

1. Calls `calculate_subtotal()` from `pricing.py` to calculate the sum of item prices.
2. Calls `get_shipping_fee()` from `shipping.py` to retrieve the standard shipping fee.
3. Adds the subtotal and shipping fee.
4. Returns the final order total.

## 3. Baseline Version

Branch name: `baseline`

Business rule:
Standard shipping adds a fixed fee of 5.

Example input:
- Item prices: [10, 20]

Expected calculation:
- Subtotal: 30
- Shipping fee: 5
- Final total: 35

Expected test:
- Test assertion: `calculate_order_total([10, 20]) == 35`
- Expected pytest result: 1 passed

## 4. Changed Version

Branch name: `changed-shipping`

Modification:
Only the standard shipping fee in `shipping.py` changes from 5 to 7.

All other source files and the existing test remain unchanged.

Example input:
- Item prices: [10, 20]

Expected calculation:
- Subtotal: 30
- Shipping fee: 7
- Actual final total: 37

Existing test expectation:
- `calculate_order_total([10, 20]) == 35`

Expected pytest result:
- 1 failed
- Actual result: 37
- Expected result: 35

The test failure is intentional and demonstrates the effect of changing the shipping fee.

## 5. Git Branches

- `baseline`: Original working version with a shipping fee of 5.
- `changed-shipping`: Modified version with a shipping fee of 7.

Both branches must remain separate.

Do not merge `changed-shipping` into `baseline`.

## 6. Dependencies

- Python
- pytest

Dependencies are declared in `requirements.txt`.

The local `.venv` directory is excluded from Git using `.gitignore`.