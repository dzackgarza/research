# vendor

Drop point for third-party code you want importable from Sage notebooks.
This is the *external* tier; see the table in `AGENTS.md` under "Repository layout"
for the other three (published external, spike, graduated `src/`).
Nothing you author belongs here — code you write starts in a spike.

Clone or copy anything here:

    git clone https://github.com/foo/bar computations/vendor/bar
    cp somescript.py computations/vendor/

Notebook startup (`preamble/init.sage`) owns the import paths, so every Jupyter /
IPython Sage session sees these with no restart and no per-package step:

    vendor/           ->  loose scripts: vendor/foo.py       imports as `foo`
    vendor/*          ->  flat clones:   vendor/bar/bar/     imports as `bar`
    vendor/*/src      ->  src layouts:   vendor/bar/src/bar/ imports as `bar`
    vendor/*/src/sage ->  loose Sage modules, e.g. vinal.py imports as `vinal`

The startup file scans `computations/vendor` for directories that directly expose
loose `.py` modules or package directories, then appends those import roots to
`sys.path` once. It skips hidden directories and `__pycache__`.

Non-interactive callers (`sage -c`, `sage -python`, pytest) do **not** get this
automatically, because Sage only reads its startup file for interactive sessions.
They either load the preamble startup sequence themselves or add the same import roots
before importing vendored code. This is deliberately narrower than the `.pth` file that
used to live in Sage's venv: that covered every process, but it was untracked,
unreviewable, and destroyed by any Sage rebuild.

Contents are gitignored: these are other people's repos. **A consequence worth
knowing: local edits to vendored code are invisible to git and lost on re-clone.**
If a vendored dependency needs fixing, fix it upstream or record the defect in an
issue — do not quietly patch the working copy.

Third-party *dependencies* still need installing —
`sage -pip install <dep>` — path magic only finds code, not its deps.
Anything with a `pyproject.toml` you intend to hack on is better handled by
`sage -pip install -e <path>` instead of dropping it here.

Check the mechanism:

    sage -c 'import os; os.environ["SAGE_STARTUP_FILE"] = "src/dzack_research/preamble/init.sage"; load(os.environ["SAGE_STARTUP_FILE"]); import _vendor_selfcheck, _srclayout, vinal; print(_vendor_selfcheck.ok, _srclayout.ok, vinal.__name__)'

(`_vendor_selfcheck.py` and `_fakeclone/` here exist only for that check.)

## Current clones

- **`vinal`** — [aperep/vinberg-algorithm](https://github.com/aperep/vinberg-algorithm),
  the Vinberg root-enumeration algorithm; the clone the old `~/.sage/init.sage`
  loaded from `~/gitclones/vinal`, which no longer existed.
  **Does not currently run against this Sage.** `VinAl.__init__`
  (`src/sage/vinal.py:61`) calls `M.adjoint()`, removed from Sage in favour of
  `adjugate()`:

      sage -c 'from dzack_research.preamble import catalogue;
               catalogue.Lattices.U.direct_sum(catalogue.Lattices.E8).vinberg_algorithm()'
      # AttributeError: 'Matrix_integer_dense' object has no attribute 'adjoint'

  Unfixed on purpose: patching the working copy would be invisible to git and lost
  on re-clone.
