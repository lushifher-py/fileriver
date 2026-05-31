from pathlib import Path
from pprint import pprint
import click
from .commands import RiverCommand
from .group import RiverGroup
from fileriver.core import _DFSdirgen


@click.group(cls=RiverGroup)
def cli():
    pass


# --------------------------lookinto-----------------------------------
@cli.command(short_help="looks into the directory and prints childs")
@click.argument(
    "source",
    type=click.Path(exists=True, file_okay=False, resolve_path=True, path_type=Path),
)
def lookinto(source) -> None:
    """
    This commands Looks into the given source directory
    and then generates python dictionary that replicates the given directory.\n
    Source must be a path.
    """
    goodSrc = source.expanduser()
    pprint(_DFSdirgen(goodSrc), indent=2)
