"""Profile Parquet tables in a ZIP archive.

Read a user-provided ZIP and write the profile to a separate JSON file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import BadZipFile, ZipFile

import pandas as pd


class ParquetReadError(Exception):
    """Identify the input that could not be read."""


class ReportWriteError(Exception):
    """Indicate that the report could not be saved."""


@dataclass(frozen=True, slots=True)
class ColumnSummary:
    """Store a column type and its missing and distinct value counts."""

    name: str
    dtype: str
    null_count: int
    distinct_count: int


@dataclass(frozen=True, slots=True)
class TableSummary:
    """Summarize a table and count duplicate rows across all columns."""

    name: str
    rows: int
    columns: tuple[ColumnSummary, ...]
    duplicate_rows: int


@dataclass(frozen=True, slots=True)
class ArchiveSummary:
    """Record the source archive alongside its table profiles."""

    archive: str
    tables: tuple[TableSummary, ...]


class ParquetReader:
    """Read and profile one ZIP member at a time."""

    def read_archive(self, archive_path: Path) -> ArchiveSummary:
        tables: list[TableSummary] = []
        try:
            with ZipFile(archive_path, mode="r") as archive:
                table_names: list[str] = []
                for name in archive.namelist():
                    # Skip macOS metadata entries.
                    if name.startswith("__MACOSX/"):
                        continue
                    if name.lower().endswith(".parquet"):
                        table_names.append(name)
                if not table_names:
                    raise ParquetReadError(f"No Parquet tables found in ZIP: {archive_path}")
                if len(table_names) != len(set(table_names)):
                    raise ParquetReadError(f"Duplicate Parquet member names in ZIP: {archive_path}")
                for name in sorted(table_names):
                    tables.append(self._read_table(archive, name))
        except (OSError, BadZipFile) as exc:
            raise ParquetReadError(f"Could not read ZIP {archive_path}: {exc}") from exc
        return ArchiveSummary(archive=str(archive_path.resolve()), tables=tuple(tables))

    @staticmethod
    def _read_table(archive: ZipFile, name: str) -> TableSummary:
        try:
            # Wrap the member bytes in a file-like object for PyArrow.
            with BytesIO(archive.read(name)) as buffer:
                table = pd.read_parquet(buffer, engine="pyarrow")
        except (OSError, ValueError, ImportError, RuntimeError, BadZipFile) as exc:
            raise ParquetReadError(f"Could not parse {name} in {archive.filename}: {exc}") from exc

        columns: list[ColumnSummary] = []
        for name_in_table in table.columns:
            column = table[name_in_table]
            columns.append(
                ColumnSummary(
                    name=str(name_in_table),
                    dtype=str(column.dtype),
                    # Count missing values without imputing them.
                    null_count=int(column.isna().sum()),
                    distinct_count=int(column.nunique(dropna=True)),
                )
            )
        return TableSummary(
            name=name,
            rows=len(table),
            columns=tuple(columns),
            # Compare full rows. Primary keys require a separate check.
            duplicate_rows=int(table.duplicated().sum()),
        )


def save_report(summary: ArchiveSummary, output_path: Path) -> None:
    """Write a temporary file before replacing the output with the complete report."""
    if output_path.resolve() == Path(summary.archive).resolve():
        raise ReportWriteError("The output cannot overwrite the input ZIP.")
    if output_path.suffix.lower() != ".json":
        raise ReportWriteError("The output must have a .json extension.")

    temporary_path: Path | None = None
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=output_path.parent, delete=False
        ) as temporary_file:
            temporary_path = Path(temporary_file.name)
            # Preserve Unicode names in the UTF-8 report.
            json.dump(asdict(summary), temporary_file, ensure_ascii=False, indent=2)
            temporary_file.write("\n")
        os.replace(temporary_path, output_path)
    except OSError as exc:
        raise ReportWriteError(f"Could not save report {output_path}: {exc}") from exc
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Profile Parquet tables in a ZIP archive.")
    parser.add_argument("--archive", type=Path, required=True, help="Path to the input ZIP archive")
    parser.add_argument("--output", type=Path, required=True, help="Path to the output JSON report")
    arguments = parser.parse_args()
    archive_path = Path(arguments.archive)
    output_path = Path(arguments.output)

    try:
        summary = ParquetReader().read_archive(archive_path)
        save_report(summary, output_path)
    except (ParquetReadError, ReportWriteError) as exc:
        print(f"Could not create the profile: {exc}", file=sys.stderr)
        return 1

    # Print table sizes and write the detailed profile to JSON.
    for table in summary.tables:
        print(f"{table.name}: rows={table.rows:,}, columns={len(table.columns)}")
    print(f"Report saved to: {output_path.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
