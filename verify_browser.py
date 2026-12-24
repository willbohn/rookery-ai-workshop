"""Open a standalone workshop download in a fresh offline browser."""
from collections.abc import Iterator
from contextlib import contextmanager, suppress
import os
from pathlib import Path
import shutil
import tempfile
from typing import Literal
from uuid import uuid4

from playwright.sync_api import Page, ViewportSize, sync_playwright


@contextmanager
def offline_page(
    path: Path, label: str, *, viewport: ViewportSize, has_touch: bool = False,
    reduced_motion: Literal['reduce', 'no-preference'] = 'no-preference',
) -> Iterator[Page]:
    diagnostics = os.getenv('ROOKERY_DIAGNOSTICS')
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        download = Path(shutil.copy(path, tmp))
        # The deck needs H.264 support.
        executable = shutil.which('google-chrome') or shutil.which('chromium')
        browser = pw.chromium.launch(executable_path=executable)
        try:
            page = browser.new_page(
                offline=True, viewport=viewport, has_touch=has_touch, reduced_motion=reduced_motion,
            )
            errors: list[str] = []
            requests: list[str] = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.on('request', lambda req: requests.append(req.url)
                    if req.url.startswith(('http:', 'https:')) else None)
            if diagnostics:
                page.context.tracing.start(screenshots=True, snapshots=False, sources=False)
            try:
                page.goto(download.as_uri())
                yield page
                assert not errors and not requests, (errors, requests)
            except Exception:
                if diagnostics:
                    stem = Path(diagnostics) / f'{label}-{uuid4().hex}'
                    # Neither capture should mask the failure or prevent the other.
                    with suppress(Exception):
                        stem.parent.mkdir(parents=True, exist_ok=True)
                        page.screenshot(path=stem.with_suffix('.png'), timeout=5000)
                    with suppress(Exception):
                        page.context.tracing.stop(path=stem.with_suffix('.zip'))
                raise
            else:
                if diagnostics:
                    page.context.tracing.stop()
        finally:
            with suppress(Exception):
                browser.close()
