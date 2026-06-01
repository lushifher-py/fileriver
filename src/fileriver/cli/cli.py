from pathlib import Path
import click
import rich
from rich.console import Console
from .group import RiverGroup
from fileriver.core import _DFStree, limit_DFStree


@click.group(cls=RiverGroup)
def cli() -> None:
    pass


# --------------------------new-feature--------------------------------
@cli.command("new-feature", short_help="describes the newly added features")
def newFeatures() -> None:
    pass


# --------------------------lookinto-----------------------------------
@cli.command(short_help="looks into the directory and prints childs")
@click.argument(
    "source",
    type=click.Path(exists=True, file_okay=False, resolve_path=True, path_type=Path),
)
@click.option(
    "--until",
    "-u",
    type=click.IntRange(min=1),
    help="determines the recurssion level",
)
@click.option("--igndir", "-i", multiple=True, help="ignores the given directories")
@click.option("--exclude", "-e", multiple=True, help="ignores the given file-paterns")
def lookinto(source, until, igndir, exclude) -> None:
    """
    recursively looks into the given directory (SOURCE), until the given level of recursion
    is reached, if no level is given it recursively looks into the directory until
    all child objects are exhausted.\n
    If igndir/i is enabled it ignores the directories.
    * SOURCE must be a Path
    * --until/-u must be greater than 0
    """
    console = Console()
    goodSrc = source.expanduser()

    if until is None:
        with console.status("[yellow]Looking into the directory", spinner="line"):
            data = _DFStree(goodSrc, igndir, exclude)
        with console.pager(styles=True):
            console.print(data)
    else:
        with console.status("[yellow]Looking into the directory", spinner="line"):
            data = limit_DFStree(goodSrc, until, igndir, exclude)
        with console.pager(styles=True):
            console.print(data)
