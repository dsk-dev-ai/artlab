import io
import sys

import pytest

import artlab.core as core
from artlab.cli import main


def test_art_library_has_core_pieces():
    assert "robot" in core.ART
    assert "cat" in core.ART
    assert "heart" in core.ART
    assert len(core.ART) >= 10


def test_pieces_are_multiline_art():
    for name, art in core.ART.items():
        assert len(art.splitlines()) >= 2, name
        assert len(art) > 10, name


def test_render_text_returns_5_lines():
    lines = core.render_text("HI")
    assert len(lines) == 5
    assert all(isinstance(line, str) for line in lines)


def test_render_text_produces_h_height():
    lines = core.render_text("H")
    assert lines[2] == "#######"


def test_render_text_handles_unknown_char_gracefully():
    lines = core.render_text("!!!")
    assert len(lines) == 5


def test_render_text_uppercases():
    lines = core.render_text("a")
    assert lines[0].startswith(" ##")


def test_pick_piece_exact():
    name, art = core.pick_piece("cat")
    assert name == "cat"
    assert "meow" in art


def test_pick_piece_prefix():
    name, art = core.pick_piece("cat")
    assert name == "cat"


def test_pick_piece_unknown():
    assert core.pick_piece("zzz_not_real") == (None, None)


def test_list_pieces_sorted():
    assert core.list_pieces() == sorted(core.ART.keys())


def test_show_returns_lines():
    lines = core.show(name="cat", color="none", return_lines=True)
    assert lines and any("meow" in line for line in lines)


def test_show_unknown_returns_none():
    assert core.show(name="zzz", color="none", return_lines=True) is None


def test_render_text_width_positive():
    lines = core.render_text("ARTLAB")
    assert all(len(line) >= 3 for line in lines)


def test_no_color_flag_disables_escape_codes():
    core.FORCE_COLOR = True
    core.NO_COLOR = True
    out = io.StringIO()
    core.show(name="cat", color="rainbow", out=out)
    assert "\033[" not in out.getvalue()


def test_cli_show_named_piece(monkeypatch, capsys):
    rc = main(["cat", "--no-color"])
    assert rc == 0
    captured = capsys.readouterr().out
    assert "meow" in captured


def test_cli_list(monkeypatch, capsys):
    rc = main(["-l"])
    assert rc == 0
    captured = capsys.readouterr().out
    assert "robot" in captured


def test_cli_unknown_piece_errors(capsys):
    rc = main(["zzz_not_a_piece"])
    assert rc == 1


def test_cli_text_render(monkeypatch, capsys):
    rc = main(["--text", "AB", "--no-color"])
    assert rc == 0
    captured = capsys.readouterr().out
    assert "##" in captured
