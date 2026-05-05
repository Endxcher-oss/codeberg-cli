import httpx
from rich.status import Status


BASE_URL = "https://codeberg.org/api/v1"


class ClientError(RuntimeError):
    """Raised when the API returns a non-2xx status."""


class Client:
    """HTTP client for the Codeberg API."""

    def __init__(self, token: str | None = None) -> None:
        headers = {
            "Accept": "application/json",
            "User-Agent": "cb-cli/0.1.0",
            "Content-Type": "application/json",
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"
        self._client = httpx.Client(base_url=BASE_URL, headers=headers, timeout=30.0)

    def get(self, path: str, params: dict | None = None) -> dict | list:
        return self._request("GET", path, params=params)

    def post(self, path: str, data: dict | None = None) -> dict | list:
        return self._request("POST", path, json=data)

    def patch(self, path: str, data: dict | None = None) -> dict | list:
        return self._request("PATCH", path, json=data)

    def delete(self, path: str) -> None:
        self._request("DELETE", path)

    def _request(self, method: str, path: str, **kwargs) -> dict | list | None:
        with Status(f"{method} {path}..."):
            response = self._client.request(method, path, **kwargs)
        if not response.is_success:
            msg = response.json().get("message", "unknown error") if response.text else "unknown error"
            raise ClientError(f"{response.status_code} {msg}")
        if response.status_code == 204:
            return None
        return response.json()
