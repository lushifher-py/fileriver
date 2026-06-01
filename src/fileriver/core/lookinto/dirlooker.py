from pathlib import Path


def _DFSdirgen(path: Path) -> dict:
    _name = path.name
    dirmap = {_name: {}}

    try:
        for obj in path.iterdir():
            if obj.is_symlink():
                continue
            if obj.is_file():
                dirmap[_name][obj.name] = None
            elif obj.is_dir():
                newMap = _DFSdirgen(obj)
                dirmap[_name][obj.name] = next(iter(newMap.values()))
    except (PermissionError, FileNotFoundError, NotADirectoryError):
        pass

    return dirmap
