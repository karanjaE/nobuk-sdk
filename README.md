# Nobuk SDK

Python SDK for integrating with the Nobuk Payments API.

## Installation
```bash
pip install nobuk-sdk
```

Or with Poetry:
```bash
poetry add nobuk-sdk
```

## Quick Start

### 1. Set up environment variables

Create a `.env` file:
```bash
NOBUK_API_KEY=your_api_key
NOBUK_ORG_ID=your_org_id
NOBUK_PAYLINK_ID=your_paylink_id
NOBUK_SALE_TRX_CODE=your_sale_trx_code
NOBUK_COLLECTION_ID=your_collection_id
```

### 2. Initialize the client
```python
from nobuk_sdk import NobukClient, StkPush

# Option 1: Load from environment variables
client = NobukClient.from_env()

# Option 2: Initialize with explicit credentials
client = NobukClient(
    api_key="your_api_key",
    org_id="your_org_id",
    paylink_id="your_paylink_id",
    sale_trx_code="your_sale_trx_code",
    collection_id="your_collection_id",
)
```

### 3. Send an STK Push
```python
from nobuk_sdk import NobukClient, StkPush
from nobuk_sdk.exceptions import NobukAPIError

client = NobukClient.from_env()
stk = StkPush(client)

try:
    response = stk.send(
        phone_number="0722XXXXXX",
        amount="100",
        payer_name="John Doe",
        payment_details="Payment for order #123"
    )
    print("STK Push sent successfully!", response)
except NobukAPIError as e:
    print(f"Error: {e}")
```

## Features

- ✅ STK Push (M-Pesa prompt) support
- ✅ Environment variable configuration
- ✅ Comprehensive error handling
- ✅ Type hints for better IDE support
- ✅ Flexible configuration (per-client or per-request)

## API Reference

### `NobukClient`

Main client for interacting with the Nobuk API.

**Methods:**
- `__init__(api_key, org_id, base_url=None, paylink_id=None, sale_trx_code=None, collection_id=None)`
- `from_env()` - Create client from environment variables

### `StkPush`

Handle STK Push requests.

**Methods:**
- `send(phone_number, amount, payer_name, payment_details, **kwargs)` - Send STK push request

## Development

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/nobuk-sdk.git
cd nobuk-sdk

# Install dependencies
poetry install

# Copy environment variables
cp .env.example .env
# Edit .env with your credentials
```

### Run tests
```bash
poetry run pytest
```

### Run example
```bash
poetry run python examples/stk_push_example.py
```

## License

MIT License - see LICENSE file for details.

## Support

For issues and questions, please open an issue on GitHub or contact support@nobuk.africa.
