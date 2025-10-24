"""STK Push functionality for Nobuk Payments API"""

import os
import requests
from typing import Optional, Dict, Any
from .client import NobukClient
from .exceptions import NobukAPIError


class StkPush:
    """
    Handle STK Push (M-Pesa prompt) requests.

    Args:
        client: NobukClient instance

    Example:
        >>> client = NobukClient.from_env()
        >>> stk = StkPush(client)
        >>> response = stk.send(
        ...     phone_number="0722636494",
        ...     amount="100",
        ...     payer_name="John Doe",
        ...     payment_details="Payment for order #123"
        ... )
    """

    def __init__(self, client: NobukClient):
        self.client = client
        self.endpoint = f"{client.base_url}/business/auto/stktrigger"

    def send(
        self,
        phone_number: str,
        amount: str,
        payer_name: str,
        payment_details: str,
        paylink_id: Optional[str] = None,
        sale_trx_code: Optional[str] = None,
        collection_id: Optional[str] = None,
        link_source: str = "web",
    ) -> Dict[str, Any]:
        """
        Send an STK push request to the customer's phone.

        Args:
            phone_number: Customer's phone number (format: 0722XXXXXX)
            amount: Amount to charge (as string)
            payer_name: Name of the payer
            payment_details: Description of the payment
            paylink_id: Override default paylink ID from client
            sale_trx_code: Override default sale transaction code from client
            collection_id: Override default collection ID from client
            link_source: Source of the payment link (default: "web")

        Returns:
            API response as dictionary

        Raises:
            NobukAPIError: If the API request fails
            ValueError: If required configuration is missing
        """
        # Use provided values or fall back to client defaults
        paylink_id = paylink_id or self.client.paylink_id
        sale_trx_code = sale_trx_code or self.client.sale_trx_code
        collection_id = collection_id or self.client.collection_id

        # Validate required fields
        if not paylink_id:
            raise ValueError("paylink_id is required (set on client or pass as parameter)")
        if not sale_trx_code:
            raise ValueError("sale_trx_code is required (set on client or pass as parameter)")
        if not collection_id:
            raise ValueError("collection_id is required (set on client or pass as parameter)")

        payload = {
            "paylink_id": paylink_id,
            "org_id": self.client.org_id,
            "sale_trx_code": sale_trx_code,
            "collection_id": collection_id,
            "pay_number": phone_number,
            "pay_amount": amount,
            "pay_name": payer_name,
            "pay_details": payment_details,
            "link_source": link_source,
        }

        try:
            response = requests.post(
                self.endpoint,
                headers=self.client.get_headers(),
                json=payload,
                timeout=30,
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            raise NobukAPIError(
                f"API request failed: {str(e)}",
                status_code=e.response.status_code if e.response else None,
                response_data=e.response.json() if e.response and e.response.content else None,
            )
        except requests.exceptions.RequestException as e:
            raise NobukAPIError(f"Request failed: {str(e)}")
