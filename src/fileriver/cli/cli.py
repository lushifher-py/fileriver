from pathlib import Path
import click
import rich
from rich.console import Console
from .group import RiverGroup
from fileriver.core import _DFStree, limit_DFStree, jsonFileProduce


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


# --------------------------copyfrom-----------------------------------
@cli.command(short_help="copy the directory tree into json files")
@click.argument(
    "source",
    type=click.Path(exists=True, file_okay=False, resolve_path=True, path_type=Path),
)
@click.argument(
    "dst",
    type=click.Path(exists=True, file_okay=False, resolve_path=True, path_type=Path),
)
@click.option(
    "--until",
    "-u",
    type=click.IntRange(min=1),
    help="determines the recurssion level",
)
@click.option("--ignore", "-i", multiple=True, help="ignores the given directories")
@click.option("--exclude", "-e", multiple=True, help="ignores the given file-paterns")
def copyfrom(source, dst, until, ignore, exclude):
    """
    parses the given directory(source) as a treelike structure in
    a recursive manner until the given level is reachedand then generates a
    json file in the given location(dst). If level is undefined parses the tree
    until every child object is exhausted.\n
    Ignores the directory and excludes the file given in ignore and exclude function.
    """

    console = Console()
    with console.status("[yellow]producing the json file", spinner="bouncingBall"):
        location = jsonFileProduce(source, dst, until, ignore, exclude)
    console.print(f"[green]created a .json file at [blue u]{location}")
