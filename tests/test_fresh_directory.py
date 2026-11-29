import os
from pathlib import Path

from digitalisierer._directory import fresh_listdir


def test_fresh_listing_after_creation_and_path_replacement(tmp_path: Path) -> None:
    original = tmp_path / "bound"
    original.mkdir()
    fd = os.open(original, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        assert fresh_listdir(fd) == []
        (original / "created").write_text("new")
        assert set(fresh_listdir(fd)) == {"created"}
        moved = tmp_path / "moved"
        original.rename(moved)
        original.mkdir()
        (original / "foreign").write_text("other")
        assert set(fresh_listdir(fd)) == {"created"}
        (moved / "second").write_text("new")
        assert set(fresh_listdir(fd)) == {"created", "second"}
    finally:
        os.close(fd)
