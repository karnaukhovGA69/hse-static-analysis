import re
import shutil
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse as Response


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, payload: dict[str, str | int | float]) -> Response:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}", json=payload, timeout=5
            )
            response.raise_for_status()
            return Response.from_string(response.text)
        except (requests.ConnectionError, requests.Timeout) as error:
            return Response(Response.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return Response(Response.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> Response:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, amount: float) -> Response:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": amount}
        )

    def get_balance(self, login: str, session: int) -> Response:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> Response:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> Response:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> Response:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping(self, host: str, retry_count: int) -> bool:
        if not re.fullmatch(r"[a-zA-Z0-9:][a-zA-Z0-9.:%_-]{0,252}", host):
            return False
        ping = shutil.which("ping")
        if ping is None:
            return False
        try:
            return any(self._ping_once(ping, host) for _ in range(max(1, retry_count)))
        except OSError:
            return False

    @staticmethod
    def _ping_once(ping: str, host: str) -> bool:
        try:
            # The host is one validated argument to a fixed command.
            result = subprocess.run(  # nosec B603
                [ping, "-c", "1", host],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=3,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return False
        return result.returncode == 0
