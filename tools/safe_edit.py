import datetime
import shutil
import tempfile
from pathlib import Path
from typing import Optional, Union

from config import BACKUP_FOLDER


def _sanitize_path(p: Path) -> str:
    """
    Convert a path to a filename‑safe string by replacing path separators.
    """
    return str(p).replace("/", "_").replace("\\", "_")


def backup_file(path: Union[str, Path]) -> Optional[Path]:
    """
    Create a timestamped backup of ``path`` inside ``BACKUP_FOLDER``.

    The backup filename is a sanitized version of the original path plus a
    ``YYYYMMDDHHMMSSffffff`` timestamp to avoid collisions.

    Returns the full ``Path`` to the backup file, or ``None`` if ``path`` does
    not exist.
    """
    src = Path(path)

    # Ensure the backup directory exists.
    backup_dir = Path(BACKUP_FOLDER)
    backup_dir.mkdir(parents=True, exist_ok=True)

    if not src.is_file():
        return None

    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")
    backup_name = f"{_sanitize_path(src)}_{timestamp}"
    backup_path = backup_dir / backup_name

    # Preserve metadata (permissions, timestamps, etc.).
    shutil.copy2(src, backup_path)

    return backup_path


def apply_edit(path: Union[str, Path], new_code: str) -> Optional[Path]:
    """
    Overwrite ``path`` with ``new_code`` while keeping a backup.

    The write is performed atomically: the new content is first written to a
    temporary file in the same directory and then renamed over the original
    file.  Returns the backup ``Path`` (or ``None`` if no backup was made).
    """
    backup = backup_file(path)
    target = Path(path)

    # Write to a temporary file in the same directory to guarantee atomicity.
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        delete=False,
        dir=target.parent,
        prefix=".tmp_",
        suffix=".py",
    ) as tmp_file:
        tmp_file.write(new_code)
        temp_path = Path(tmp_file.name)

    # Replace the original file with the temporary one.
    temp_path.replace(target)

    return backup


def rollback(path: Union[str, Path], backup: Union[str, Path]) -> None:
    """
    Restore ``path`` from a previously created ``backup``.

    Raises ``FileNotFoundError`` if the backup file does not exist.
    """
    target = Path(path)
    backup_path = Path(backup)

    if not backup_path.is_file():
        raise FileNotFoundError(f"Backup file not found: {backup_path}")

    shutil.copy2(backup_path, target)


__all__ = ["backup_file", "apply_edit", "rollback"]