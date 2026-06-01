from pathlib import Path
import click
import rich
from rich.console import Console
from .group import RiverGroup
from fileriver.core import _DFStree, limit_DFStree


@click.group(cls=RiverGroup)
def cli() -> None:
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
    help="Look until recurssion level reaches this integer",
)
def lookinto(source, until) -> None:
    """
    This commands Looks into the given source directory
    and then generates python dictionary that replicates the given directory.\n
    Source must be a path.
    """
    console = Console()
    goodSrc = source.expanduser()

    if until is None:
        with console.status("[yellow]Looking into the directory", spinner="line"):
            data = _DFStree(goodSrc)
        with console.pager(styles=True):
            console.print(data)
    else:
        with console.status("[yellow]Looking into the directory", spinner="line"):
            data = limit_DFStree(goodSrc, until)
        with console.pager(styles=True):
            console.print(data)
