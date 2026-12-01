# OpenSeesPy Documentation

[OpenSeesPy](https://github.com/zhuminjie/OpenSeesPy) is
a [Python 3](https://www.python.org/) interpreter
of [OpenSees](https://github.com/OpenSees/OpenSees).

The documentation records all `Python` commands and some
examples for how to use `OpenSeesPy`, and can be 
viewed at [here](https://openseespydoc.readthedocs.io/en/latest/).

Any modeling issues and bugs in
should be reported on
the [OpenSeesPy Forum](https://opensees.berkeley.edu/community/viewforum.php?f=12).


## Publishing this documentation from a fork

The documentation is built with Sphinx (`conf.py` in the repository root) and can be published in two ways.
Both are configured in this repository.

### GitHub Pages (workflow `.github/workflows/docs.yml`)

1. On GitHub open **Settings -> Pages -> Build and deployment** and set **Source** to **GitHub Actions** (once).
2. Push to the `master` branch. The workflow builds the HTML and deploys it; the address is
   `https://<user>.github.io/<repository>/` (for the fork `mgrubisic/OpenSeesPyDoc`:
   <https://mgrubisic.github.io/OpenSeesPyDoc/>).
3. Pull requests are only built, not deployed. Sphinx warnings are shown in the job summary of the run.

### Read the Docs (`.readthedocs.yaml`)

1. Sign in to <https://app.readthedocs.org/> with the GitHub account and choose **Add project** -> the fork.
2. Read the Docs reads `.readthedocs.yaml` (Python 3.12, `requirements.txt`, `conf.py`) and builds on every push.
   Enable **Build pull requests** in the project's **Settings -> Advanced** to get a preview for each pull request.

### Local preview

```
pip install -r requirements.txt sphinx-autobuild
sphinx-autobuild . _build/html
```
