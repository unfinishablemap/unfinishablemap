#!/usr/bin/env python3
"""Build pipeline for The Unfinishable Map."""

import shutil
import subprocess
import sys
import time
from pathlib import Path

import click
from rich.console import Console

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from tools.sync import SyncValidationError, convert_obsidian_to_hugo
from tools.sync.redirects import generate_redirects
from tools.curate.validate import validate_directory


console = Console()

# Site sections indexed for search. research/ is deliberately excluded
# (it roughly doubles indexing time and the notes are raw material).
PAGEFIND_SECTIONS = (
    "topics",
    "concepts",
    "apex",
    "voids",
    "positions",
    "tenets",
    "arguments",
)


@click.command()
@click.option(
    "--obsidian",
    "-o",
    type=click.Path(exists=True, path_type=Path),
    default="obsidian",
    help="Path to Obsidian vault",
)
@click.option(
    "--hugo",
    "-h",
    type=click.Path(path_type=Path),
    default="hugo",
    help="Path to Hugo project directory",
)
@click.option(
    "--skip-sync",
    is_flag=True,
    help="Skip Obsidian sync step",
)
@click.option(
    "--skip-validate",
    is_flag=True,
    help="Skip validation step",
)
@click.option(
    "--skip-hugo",
    is_flag=True,
    help="Skip Hugo build step",
)
@click.option(
    "--output",
    type=click.Path(path_type=Path),
    default="public",
    help="Hugo output directory",
)
def main(
    obsidian: Path,
    hugo: Path,
    skip_sync: bool,
    skip_validate: bool,
    skip_hugo: bool,
    output: Path,
) -> None:
    """Run the full build pipeline."""
    console.print("[bold blue]The Unfinishable Map Build Pipeline[/bold blue]\n")

    content_dir = hugo / "content"

    # Step 1: Sync Obsidian → Hugo
    if not skip_sync:
        console.print("[bold]Step 1:[/bold] Syncing Obsidian -> Hugo")
        try:
            with console.status("Syncing..."):
                converted = convert_obsidian_to_hugo(
                    obsidian_path=obsidian,
                    hugo_content_path=content_dir,
                )
            console.print(f"  [green]Done[/green] Synced {len(converted)} files\n")
        except SyncValidationError as e:
            console.print(f"  [red]FAIL[/red] {e}")
            sys.exit(1)

        # Generate redirects from archived content
        archive_path = obsidian.parent / "archive"
        if archive_path.exists():
            redirects_file = hugo / "static" / "_redirects"
            num_redirects = generate_redirects(archive_path, redirects_file)
            console.print(
                f"  [green]Done[/green] Generated {num_redirects} redirects "
                f"from archived content\n"
            )
    else:
        console.print("[dim]Step 1: Skipped Obsidian sync[/dim]\n")

    # Step 2: Validate frontmatter
    if not skip_validate:
        console.print("[bold]Step 2:[/bold] Validating content")
        with console.status("Validating..."):
            results = validate_directory(content_dir)

        if results["invalid"] > 0:
            console.print(
                f"  [red]FAIL[/red] {results['invalid']} invalid files "
                f"({results['valid']} valid)\n"
            )
            # Don't fail the build, just warn
        else:
            console.print(
                f"  [green]Done[/green] All {results['valid']} files valid\n"
            )
    else:
        console.print("[dim]Step 2: Skipped validation[/dim]\n")

    # Step 3: Build Hugo site
    if not skip_hugo:
        console.print("[bold]Step 3:[/bold] Building Hugo site")

        # Check if Hugo is installed
        try:
            result = subprocess.run(
                ["hugo", "version"],
                capture_output=True,
                text=True,
            )
            if result.returncode != 0:
                console.print("  [red]FAIL[/red] Hugo not found")
                console.print("  Install Hugo: https://gohugo.io/installation/")
                sys.exit(1)
        except FileNotFoundError:
            console.print("  [red]FAIL[/red] Hugo not installed")
            console.print("  Install Hugo: https://gohugo.io/installation/")
            sys.exit(1)

        # Run Hugo build
        with console.status("Building..."):
            result = subprocess.run(
                [
                    "hugo",
                    "--source", str(hugo),
                    "--destination", str(output.absolute()),
                    "--minify",
                ],
                capture_output=True,
                text=True,
            )

        if result.returncode != 0:
            console.print("  [red]FAIL[/red] Hugo build failed")
            console.print(result.stderr)
            sys.exit(1)

        console.print(f"  [green]Done[/green] Built to {output}\n")

        # Step 4: Post-build cleanup
        # Hugo 0.153 generates a spurious /150/ page from summaryLength = 150.
        # Remove it so it doesn't appear in search results or the sitemap.
        spurious_dir = output / "150"
        if spurious_dir.is_dir():
            shutil.rmtree(spurious_dir)
            console.print("  [yellow]Cleaned[/yellow] Removed spurious /150/ directory\n")

        # Step 5: Build the Pagefind search index over the built HTML.
        # Only article sections are indexed; within a page, only the element
        # marked data-pagefind-body (see layouts/_default/single.html).
        console.print("[bold]Step 5:[/bold] Building Pagefind search index")
        sections = ",".join(PAGEFIND_SECTIONS)
        started = time.monotonic()
        result = subprocess.run(
            [
                sys.executable, "-m", "pagefind",
                "--site", str(output),
                "--glob", f"{{{sections}}}/**/*.html",
            ],
            capture_output=True,
            text=True,
        )
        elapsed = time.monotonic() - started
        if result.returncode != 0:
            console.print("  [red]FAIL[/red] Pagefind indexing failed")
            console.print(result.stdout)
            console.print(result.stderr)
            sys.exit(1)
        indexed = next(
            (
                line.strip()
                for line in result.stdout.splitlines()
                if "Indexed" in line and "page" in line
            ),
            "",
        )
        console.print(f"  [green]Done[/green] {indexed} in {elapsed:.1f}s\n")
    else:
        console.print("[dim]Step 3: Skipped Hugo build[/dim]\n")

    console.print("[bold green]Build complete![/bold green]")


if __name__ == "__main__":
    main()
