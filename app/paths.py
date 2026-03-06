from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppPaths:
    """Store important project directories in one place."""

    project_root: Path
    data_dir: Path
    config_dir: Path
    output_dir: Path


def build_paths() -> AppPaths:
    """Build application path object relative to repository root."""
    project_root = Path(__file__).resolve().parent.parent
    return AppPaths(
        project_root=project_root,
        data_dir=project_root / "data",
        config_dir=project_root / "config",
        output_dir=project_root / "output",
    )


def ensure_app_dirs(paths: AppPaths) -> None:
    """Create required runtime directories if they are missing."""
    for path in (paths.data_dir, paths.config_dir, paths.output_dir):
        path.mkdir(parents=True, exist_ok=True)
