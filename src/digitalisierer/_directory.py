"""Descriptor-bound directory reads with a fresh open file description."""
import os


def fresh_listdir(directory_fd: int) -> list[str]:
    """Enumerate the same directory without stale per-open readdir state.

    Reopen dot relative to the already bound descriptor, not a mutable path.
    In particular, Btrfs can omit entries created after the original open
    on the first enumeration of that description.
    """
    fd = os.open(
        ".", os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC | os.O_NOFOLLOW,
        dir_fd=directory_fd,
    )
    try:
        return os.listdir(fd)
    finally:
        os.close(fd)
