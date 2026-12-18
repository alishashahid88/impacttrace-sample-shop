# ImpactTrace Sample Shop

A small Python project that calculates an order total using item prices and a fixed standard shipping fee.

## Project Structure

- `pricing.py`: Calculates the subtotal of item prices.
- `shipping.py`: Returns the standard shipping fee.
- `orders.py`: Calculates the final order total.
- `tests/test_orders.py`: Tests the order calculation.

## Business Logic

The order total is calculated as:

Subtotal + Standard Shipping Fee

The original standard shipping fee is 5.

## Example

For item prices `[10, 20]`:

- Subtotal: 30
- Shipping: 5
- Final Total: 35

## Requirements

- Python
- pytest

## Setup

Create a virtual environment:

```powershell
py -m venv .venv
```

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run Tests

Run the tests using:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Expected Test Result

The baseline version should pass:

```text
1 passed
```