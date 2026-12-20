"""Tests for extra roles and replacements from hg_extra_roles extension."""

import pytest

from hg_extra_roles import apply_replacements, SOURCE_REPLACEMENTS


@pytest.fixture
def rst_repls():
    return SOURCE_REPLACEMENTS["restructuredtext"]


@pytest.fixture
def md_repls():
    return SOURCE_REPLACEMENTS["myst-nb"]


@pytest.mark.parametrize(
    "source, expected",
    [
        (
            "We have issue1234! And also issue5678.",
            "We have :hg-issue:`1234`! And also :hg-issue:`5678`.",
        ),
        (
            "Fixed in 1234567890ab and ba0987654321.",
            "Fixed in :hg-changeset:`1234567890ab` and :hg-changeset:`ba0987654321`.",
        ),
        (
            "Fixed in 1234567890abcdef000000000000000000000000",
            "Fixed in :hg-changeset:`1234567890abcdef000000000000000000000000`",
        ),
        (
            "Already marked: :hg-issue:`1234` and :hg-issue:`already marked <5678>`.",
            "Already marked: :hg-issue:`1234` and :hg-issue:`already marked <5678>`.",
        ),
        (
            "Already marked: :hg-changeset:`1234567890ab` and :hg-changeset:` already marked <ba0987654321>`.",
            "Already marked: :hg-changeset:`1234567890ab` and :hg-changeset:` already marked <ba0987654321>`.",
        ),
        (
            "Old wiki format: Bts:issue1234 and Cset:1234567890ab.",
            "Old wiki format: :hg-issue:`1234` and :hg-changeset:`1234567890ab`.",
        ),
        (
            "run the hg debug-repair-issue6528 command",
            "run the hg debug-repair-issue6528 command",
        ),
    ],
)
def test_restructuredtext(rst_repls, source, expected):
    assert apply_replacements(source, rst_repls) == expected


@pytest.mark.parametrize(
    "source, expected",
    [
        (
            "We have issue1234! And also issue5678.",
            "We have {hg-issue}`1234`! And also {hg-issue}`5678`.",
        ),
        (
            "Fixed in 1234567890ab and ba0987654321.",
            "Fixed in {hg-changeset}`1234567890ab` and {hg-changeset}`ba0987654321`.",
        ),
        (
            "Fixed in 1234567890abcdef000000000000000000000000",
            "Fixed in {hg-changeset}`1234567890abcdef000000000000000000000000`",
        ),
        (
            "Already marked: {hg-issue}`1234` and {hg-issue}`already marked <5678>`.",
            "Already marked: {hg-issue}`1234` and {hg-issue}`already marked <5678>`.",
        ),
        (
            "Already marked: {hg-changeset}`1234567890ab` and {hg-changeset}` already marked <ba0987654321>`.",
            "Already marked: {hg-changeset}`1234567890ab` and {hg-changeset}` already marked <ba0987654321>`.",
        ),
        (
            "Old wiki format: Bts:issue1234 and Cset:1234567890ab.",
            "Old wiki format: {hg-issue}`1234` and {hg-changeset}`1234567890ab`.",
        ),
        (
            "run the hg debug-repair-issue6528 command",
            "run the hg debug-repair-issue6528 command",
        ),
    ],
)
def test_markdown(md_repls, source, expected):
    assert apply_replacements(source, md_repls) == expected
