import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, port: int, log_path: Path) -> None:
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline and process.poll() is None:
        if f"Server is running on http://localhost:{port}" in log_path.read_text():
            return
        time.sleep(0.1)
    raise RuntimeError(
        f"Java server failed to start on port {port}\n{log_path.read_text()}"
    )


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    project_root = Path(__file__).resolve().parents[4]
    working_dir = tmp_path_factory.mktemp("java-server")
    for jar in (project_root / "server").glob("*.jar"):
        shutil.copyfile(jar, working_dir / jar.name)

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]

    log_path = working_dir / "server.log"
    with log_path.open("w") as log:
        process = Popen(
            ["java", "-jar", "HomeTask04Java.jar", str(port)],
            cwd=working_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        )
        try:
            _wait_for_server(process, port, log_path)
            yield f"http://127.0.0.1:{port}"
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.kill()
                process.communicate()


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)
