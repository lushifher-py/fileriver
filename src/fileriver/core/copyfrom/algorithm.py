from pathlib import Path


def limit_DFSdirgen(
    path: Path, limit: int, ignore: tuple, exclude: tuple, level: int = 0
) -> dict:
    _name = path.name
    dirmap = {_name: {}}
    ignore = () if ignore is None else ignore
    exclude = () if exclude is None else exclude
    level = level + 1

    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                if obj.suffix not in exclude:
                    dirmap[_name][obj.name] = None
            elif obj.is_dir():
                if obj.name not in ignore:
                    if level < limit:
                        newMap = limit_DFSdirgen(obj, limit, ignore, exclude, level)
                        dirmap[_name][obj.name] = next(iter(newMap.values()))
                    else:
                        dirmap[_name][obj.name] = {}
    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return dirmap


def _DFSdirgen(path: Path, ignore: tuple, exclude: tuple) -> dict:
    _name = path.name
    dirmap = {_name: {}}
    ignore = () if ignore is None else ignore
    exclude = () if exclude is None else exclude

    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                if obj.suffix not in exclude:
                    dirmap[_name][obj.name] = None
            elif obj.is_dir():
                if obj.name not in ignore:
                    newMap = _DFSdirgen(obj, ignore, exclude)
                    dirmap[_name][obj.name] = next(iter(newMap.values()))
    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return dirmap
