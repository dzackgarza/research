"""The served docs site is not the render's working directory.

Quarto empties writing/.book/_site when a render starts. While nginx serves that
directory, every render -- a stopped one, a failed one, or a docs-lint of one page --
takes http://lattice-research.localhost/ down or replaces it with a partial site.
The deploy must publish a finished render to a separate directory and switch the
served link to it only after the gate passes.

The test publishes a one-page render with `just docs-publish`, serves the published link
over HTTP, empties the render output as the next render does, and reads the site again.
"""

from __future__ import annotations

import functools
import os
import shutil
import subprocess
import threading
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def _publish(root: Path, link: Path, url: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["just", "--justfile", str(REPO / "justfile"), "--working-directory", str(root), "docs-publish"],
        env=os.environ | {"DOCS_SERVED_LINK": str(link), "DOCS_SERVED_URL": url},
        capture_output=True, text=True,
    )


def test_a_new_render_leaves_the_served_site_up(tmp_path):
    git = ["git", "-C", str(tmp_path), "-c", "user.name=Test", "-c", "user.email=test@example.test"]
    subprocess.run([*git, "init", "--quiet"], check=True)
    subprocess.run([*git, "commit", "--quiet", "--allow-empty", "--message", "Book"], check=True)
    site = tmp_path / "writing/.book/_site"
    site.mkdir(parents=True)
    link = tmp_path / "served"

    handler = functools.partial(SimpleHTTPRequestHandler, directory=str(link))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/"

        unfinished = _publish(tmp_path, link, url)
        assert unfinished.returncode != 0, "a render without index.html was published"
        assert not link.exists()

        (site / "index.html").write_text("finished render")
        published = _publish(tmp_path, link, url)
        assert published.returncode == 0, published.stderr
        assert link.resolve() != site.resolve()

        shutil.rmtree(site)
        with urllib.request.urlopen(url) as page:
            assert page.read() == b"finished render"
        server.shutdown()
