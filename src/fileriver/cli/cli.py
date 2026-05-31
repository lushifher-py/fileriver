from pathlib import Path
from pprint import pprint
import click
from fileriver.core import _DFSdirgen


@click.group()
def cli():
    pass


@cli.command(short_help="looks into the directory and prints childs")
@click.argument(
    "source",
    type=click.Path(exists=True, file_okay=False, resolve_path=True, path_type=Path),
)
def lookinto(source):
    """
    On-Looker
    """
    goodSrc = source.expanduser()
    pprint(_DFSdirgen(goodSrc), indent=2)
