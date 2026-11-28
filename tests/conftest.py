
import os
import socket
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen

import pytest


@pytest.fixture(scope="session")
def app_server(tmp_path_factory):
    # Find our separate OrderSprout project
    ordersprout = Path(__file__).resolve().parents[2] / "OrderSprout"
    python = ordersprout / ".venv" / "bin" / "python"

    assert python.is_file(), "OrderSprout's Python environment was not found"

    # Give this test run a fresh database
    database = tmp_path_factory.mktemp("ordersprout") / "orders.sqlite3"

    # Choose an available local port
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    url = f"http://127.0.0.1:{port}"

    # Tell Flask where its test database is
    env = os.environ.copy()
    env["QA_DATABASE"] = str(database)
    env["QA_PORT"] = str(port)

    # Start OrderSprout automatically
    server = subprocess.Popen(
        [
            str(python),
            "-c",
            (
                "import os; "
                "from app import create_app; "
                "create_app(database_path=os.environ['QA_DATABASE']).run("
                "host='127.0.0.1', port=int(os.environ['QA_PORT']), "
                "use_reloader=False)"
            ),
        ],
        cwd=ordersprout,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    try:
        # Wait until OrderSprout is ready
        for attempt in range(50):
            if server.poll() is not None:
                pytest.fail("OrderSprout stopped before tests could start")

            try:
                with urlopen(url, timeout=1) as response:
                    if response.status == 200:
                        break
            except OSError:
                time.sleep(0.1)
        else:
            pytest.fail("OrderSprout did not start")

        # Share the server address and database with our tests
        yield {"url": url, "database": str(database)}

    finally:
        # Stop OrderSprout after the tests finish
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait()
