"""Main Nobuk API Client"""

import os
from typing import Optional
from .exceptions import NobukAuthError


class NobukClient:
    """
    Main client for interacting with Nobuk Payments API.

    Args:
        api_key: Your Nobuk API key
        org_id: Your organization ID
        base_url: Base URL for the API (defaults to production)
        paylink_id: Your paylink ID (optional, can be set per request)
        sale_trx_code: Your sale transaction code (optional)
        collection_id: Your collection ID (optional)

    Example:
        >>> client = NobukClient(
        ...     api_key="your_api_key",
        ...     org_id="your_org_id"
        ... )
        >>> # Or load from environment
        >>> client = NobukClient.from_env()
    """

    DEFAULT_BASE_URL = "https://api.nobuk.africa" # TODO: Change to use env variables instead

    def __init__(
        self,
        api_key: str,
        org_id: str,
        base_url: Optional[str] = None,
        paylink_id: Optional[str] = None,
        sale_trx_code: Optional[str] = None,
        collection_id: Optional[str] = None,
    ):
        if not api_key or not org_id:
            raise NobukAuthError("api_key and org_id are required")

        self.api_key = api_key
        self.org_id = org_id
        self.base_url = base_url or self.DEFAULT_BASE_URL
        self.paylink_id = paylink_id
        self.sale_trx_code = sale_trx_code
        self.collection_id = collection_id

    @classmethod
    def from_env(cls) -> "NobukClient":
        """
        Create a client instance from environment variables.

        Required environment variables:
            - NOBUK_API_KEY
            - NOBUK_ORG_ID

        Optional environment variables:
            - NOBUK_BASE_URL
            - NOBUK_PAYLINK_ID
            - NOBUK_SALE_TRX_CODE
            - NOBUK_COLLECTION_ID

        Returns:
            NobukClient instance

        Raises:
            NobukAuthError: If required environment variables are missing
        """
        api_key = os.getenv("NOBUK_API_KEY")
        org_id = os.getenv("NOBUK_ORG_ID")

        if not api_key or not org_id:
            raise NobukAuthError(
                "NOBUK_API_KEY and NOBUK_ORG_ID environment variables are required"
            )

        return cls(
            api_key=api_key,
            org_id=org_id,
            base_url=os.getenv("NOBUK_BASE_URL"),
            paylink_id=os.getenv("NOBUK_PAYLINK_ID"),
            sale_trx_code=os.getenv("NOBUK_SALE_TRX_CODE"),
            collection_id=os.getenv("NOBUK_COLLECTION_ID"),
        )

    def get_headers(self) -> dict:
        """Get default headers for API requests"""
        return {
            "Content-Type": "application/json",
            "apikey": self.api_key,
            "org": self.org_id,
        }
