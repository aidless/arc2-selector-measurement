# Notebook cell 02 (exported): preserve the baseline environment workaround.
#
# The notebook form of this cell was a single shell line:
#   !pip uninstall -y tensorflow
# Kept here as the equivalent subprocess call so the file is valid Python in
# the repository (compileall must pass). Running this module performs the
# same uninstall; importing it does not.
import subprocess
import sys


def main() -> None:
    subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "tensorflow"],
                   check=False)


if __name__ == "__main__":
    main()
