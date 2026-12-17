# -*- coding: utf-8; -*-
"""The documentation's links and tables of contents resolve.

Checked by `spiritlevel` over every tracked Markdown file, with its settings in `[tool.spiritlevel.links]`
in `pyproject.toml`. The documents are the ones git tracks, so outside a git work tree this is skipped.
"""

from ..syntax import macros, test, warn  # noqa: F401
from ..test.fixtures import session, testset

import os

from spiritlevel.links import NotInGitWorkTree, check_project

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def runtests():
    with testset("documentation: links and tables of contents resolve"):
        try:
            results, n_checked = check_project(ROOT)
        except NotInGitWorkTree:
            warn["not in a git work tree, so there is no list of tracked documents to check; skipped"]
            return
        test[n_checked > 0]  # no tracked Markdown found would mean this checked nothing
        test[results == {}]

if __name__ == '__main__':  # pragma: no cover
    with session(__file__):
        runtests()
