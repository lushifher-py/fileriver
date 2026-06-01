import json
import os
from pathlib import Path


# loads the data securely into the gievn file
def secureLoad(obj, dst: Path) -> None:

    tmpdst = dst.with_suffix(".tmp")

    with open(tmpdst, "w") as tmpfolder:
        json.dump(obj, tmpfolder, indent=2)
    os.replace(tmpdst, dst)
