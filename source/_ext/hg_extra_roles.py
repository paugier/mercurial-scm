"""Extra documentation roles."""

from docutils import nodes
from typing import Final

from sphinx.application import Sphinx
from sphinx.util.docutils import ReferenceRole
from sphinx.util.typing import ExtensionMetadata


class HgIssueRole(ReferenceRole):
    """A role for hg issues.

    This role generates a link to the specified Mercurial issue.

    Example usage::

        :hg-issue:`1234` or :hg-issue:`custom title <1234>`
    """

    _BASE_URL: Final = (
        "https://foss.heptapod.net/mercurial/mercurial-devel/-/work_items/"
    )

    def run(self) -> tuple[list[nodes.Node], list[nodes.system_message]]:
        refuri = f"{HgIssueRole._BASE_URL}{self.target}"
        if self.has_explicit_title:
            title = self.title
        else:
            title = f"mercurial-devel#{self.title}"
        reference = nodes.reference(
            title, title, internal=False, refuri=refuri, classes=["hg-issue"]
        )
        return [reference], []


class HgChangesetRole(ReferenceRole):
    """A role for hg changesets

    This role generates a link to the specified commit in the main Mercurial
    repo.

    Example usage::

        :hg-changeset:`1234567890ab` or :hg-changeset:`custom title <1234567890ab>`
    """

    _BASE_URL: Final = "https://foss.heptapod.net/mercurial/mercurial-devel/-/commit/"

    def run(self) -> tuple[list[nodes.Node], list[nodes.system_message]]:
        refuri = f"{HgChangesetRole._BASE_URL}{self.target}"
        if self.has_explicit_title:
            title = self.title
        else:
            # full changeset hashes will get shortened
            title = self.title[:12]
        reference = nodes.reference(
            title, title, internal=False, refuri=refuri, classes=["hg-changeset"]
        )
        return [reference], []


def setup(app: Sphinx) -> ExtensionMetadata:
    app.add_role("hg-issue", HgIssueRole())
    app.add_role("hg-changeset", HgChangesetRole())

    return {
        "version": "0.1",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
