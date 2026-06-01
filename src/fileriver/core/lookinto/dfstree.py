from pathlib import Path
from rich.tree import Tree


def limit_DFStree(path: Path, limit: int, level: int = 0) -> Tree:
    _name = path.name
    rootTree = Tree(f"{_name}", guide_style="cyan")
    level = level + 1

    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                rootTree.add(obj.name)
            elif obj.is_dir():
                if level < limit:
                    childTree = limit_DFStree(obj, limit, level)
                    rootTree.add(childTree)
                else:
                    rootTree.add(obj.name)

    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return rootTree


def _DFStree(path: Path) -> Tree:
    _name = path.name
    rootTree = Tree(f"{_name}", guide_style="cyan")
    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                rootTree.add(obj.name)
            elif obj.is_dir():
                childTree = _DFStree(obj)
                rootTree.add(childTree)
    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return rootTree
