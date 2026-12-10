"""Stage main and the four newest minor series per project for GitHub Pages."""

import shutil
from pathlib import Path

from make_versions import PROJECTS, published_folders


if __name__ == "__main__":
    site = Path("_html")
    site.mkdir()
    shutil.copy2("index.html", site)
    shutil.copytree("_fenics", site / "_fenics")
    for project in PROJECTS:
        for folder in published_folders(project):
            source = Path(project) / folder
            shutil.copytree(source, site / source)
