from pathlib import Path
from rich.tree import Tree


def limit_DFStree(
    path: Path, limit: int, ignDir: tuple[()], exclude: tuple[()], level: int = 0
) -> Tree:
    _name = path.name
    rootTree = Tree(f"{_name}", guide_style="cyan")
    ignDir = () if ignDir is None else ignDir
    exclude = () if exclude is None else exclude
    level = level + 1

    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                if obj.suffix not in exclude:
                    rootTree.add(obj.name)
            elif obj.is_dir():
                if obj.name not in ignDir:
                    if level < limit:
                        childTree = limit_DFStree(obj, limit, ignDir, exclude, level)
                        rootTree.add(childTree)
                    else:
                        rootTree.add(obj.name)

    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return rootTree


def _DFStree(path: Path, ignDir: tuple[()], exclude: tuple[()]) -> Tree:
    ignDir = () if ignDir is None else ignDir
    exclude = () if exclude is None else exclude
    _name = path.name
    rootTree = Tree(f"{_name}", guide_style="cyan")
    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                if obj.suffix not in exclude:
                    rootTree.add(obj.name)
            elif obj.is_dir():
                if obj.name not in ignDir:
                    childTree = _DFStree(obj, ignDir, exclude)
                    rootTree.add(childTree)
    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return rootTree
