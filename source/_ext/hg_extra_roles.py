"""Extra documentation roles."""

import re
from docutils import nodes
from typing import Final

from sphinx.application import Sphinx
from sphinx.util import get_filetype, logging
from sphinx.util.docutils import ReferenceRole
from sphinx.util.typing import ExtensionMetadata


logger = logging.getLogger(__name__)

# The original relnotes conventions, see contrib/relnotes in core
# fmt: off
ISSUE_RE = re.compile(
    r"(?<!-)"            # reject e.g. "debug-repair-issue6528"
    r"(?:Bts:)?"         # may be prefixed by "Bts:" (old wiki syntax)
    r"\b"                # word boundary
    r"issue([0-9]{,5})"  # e.g. "issue1234", can be up to 5 digits
    r"\b"                # word boundary
    r"(?!`)"             # reject already marked up items
)
CHANGESET_RE = re.compile(
    r"(?<![`<])"         # reject already marked up items
    r"(?:Cset:)?"        # may be prefixed by "Cset:" (old wiki syntax)
    r"\b"                # word boundary
    r"("                 # either...
    r"[0-9a-f]{12}"      # short changeset hash
    r"|"                 # or...
    r"[0-9a-f]{40}"      # full changeset hash
    r")"
    r"\b"                # word boundary
    r"(?![`>])"          # reject already marked up items
)
# fmt: on
SOURCE_REPLACEMENTS: dict[str, tuple[tuple[re.Pattern, str], ...]] = {
    # the parser for .rst files
    "restructuredtext": (
        (ISSUE_RE, r":hg-issue:`\1`"),
        (CHANGESET_RE, r":hg-changeset:`\1`"),
    ),
    # the parser for .md and .ipynb files
    "myst-nb": (
        (ISSUE_RE, r"{hg-issue}`\1`"),
        (CHANGESET_RE, r"{hg-changeset}`\1`"),
    ),
}


def apply_replacements(
    source: str, replacements: tuple[tuple[re.Pattern, str], ...]
) -> str:
    """Replace patterns in plain text with extra documentation roles"""
    result = str(source)
    for pattern, repl in replacements:
        result = pattern.sub(repl, result)
    return result


def hg_rolify_relnotes(app: Sphinx, docname: str, content: list[str]) -> None:
    """Add useful roles to release notes and news items before parsing them"""
    if not docname.startswith(("news", "relnotes")):
        # otherwise short changeset hash would be replaced all over the place
        return

    source_path = app.env.doc2path(docname)
    filetype = get_filetype(app.config.source_suffix, source_path)

    if filetype not in SOURCE_REPLACEMENTS:
        logger.warning(
            "no replacements found for a file in %s format",
            filetype,
            location=docname,
            type="hg_extra_roles",
            subtype="unhandled_filetype",
        )
        return

    content[0] = apply_replacements(content[0], SOURCE_REPLACEMENTS[filetype])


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
    app.connect("source-read", hg_rolify_relnotes)

    app.add_role("hg-issue", HgIssueRole())
    app.add_role("hg-changeset", HgChangesetRole())

    return {
        "version": "0.1",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
