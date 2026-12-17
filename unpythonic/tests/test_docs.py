# -*- coding: utf-8; -*-
"""The documentation's links and tables of contents resolve.

Checked by `spiritlevel` over every tracked Markdown file, with its settings in `[tool.spiritlevel.links]`
in `pyproject.toml`. The documents are the ones git tracks, so outside a git work tree this is skipped.
"""

from ..syntax import macros, test, warn  # noqa: F401
from ..test.fixtures import session, testset

import os
import subprocess

from spiritlevel.config import load_settings
from spiritlevel.links import check_repo

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def _in_git_work_tree():
    result = subprocess.run(["git", "-C", ROOT, "rev-parse", "--is-inside-work-tree"],
                            capture_output=True, text=True)
    return result.returncode == 0 and result.stdout.strip() == "true"

def runtests():
    with testset("documentation: links and tables of contents resolve"):
        if not _in_git_work_tree():
            warn["not in a git work tree, so there is no list of tracked documents to check; skipped"]
            return
        settings = load_settings(ROOT, "links")
        results, n_checked = check_repo(ROOT, complete_toc=settings.get("complete-toc", ()),
                                        exclude=settings.get("exclude", ()))
        test[n_checked > 0]  # no tracked Markdown found would mean this checked nothing
        test[results == {}]

if __name__ == '__main__':  # pragma: no cover
    with session(__file__):
        runtests()
