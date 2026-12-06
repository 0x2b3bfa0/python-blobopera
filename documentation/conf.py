import datetime
import importlib.metadata
import pathlib

import tomllib

with open(pathlib.Path(__file__).parents[1] / "pyproject.toml", "rb") as file:
    pyproject_toml = tomllib.load(file)

copyright = str(datetime.date.today().year)  # noqa: A001
project = pyproject_toml["project"]["name"]
version = importlib.metadata.version(project)
names = [author["name"] for author in pyproject_toml["project"]["authors"]]
author = " & ".join([", ".join(names[:-1]), names[-1]])
master_doc = project

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.githubpages",
    "sphinx.ext.napoleon",
]

html_theme = "furo"
pygments_style = "vs"
autodoc_member_order = "groupwise"
autodoc_default_options = {"output_path": "./something"}
exclude_patterns = ["_build", "modules.rst"]
