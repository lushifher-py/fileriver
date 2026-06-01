from pathlib import Path
from fileriver.utils import secureLoad
from .algorithm import _DFSdirgen, limit_DFSdirgen


def jsonFileProduce(
    src: Path, dst: Path, limit: int, ignore: tuple, exclude: tuple
) -> Path:
    dstName = src.stem
    goodDst = (dst.expanduser() / dstName).with_suffix(".json")

    if limit is None:
        jsonData = _DFSdirgen(src, ignore, exclude)
        secureLoad(jsonData, goodDst)
    elif limit is not None:
        jsonData = limit_DFSdirgen(src, limit, ignore, exclude)
        secureLoad(jsonData, goodDst)
    return goodDst
