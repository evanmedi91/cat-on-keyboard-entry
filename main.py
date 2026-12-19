# Writes the cat-on-the-keyboard picture to entry.png.
# The artwork (artwork.png, shipped in this repository) is an original
# flat illustration drawn for this entry: an orange cat sprawled across
# a keyboard, one paw still planted on the keys, wide innocent eyes and
# a "who, me?" bubble, while the monitor glows with typed gibberish.
# Letters pop off the pressed keys: the crime is still in progress.
import os
import shutil


def main():
    # The grader runs this file from the repository root it mounted;
    # __file__ finds artwork.png beside it wherever that root is.
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(here, "artwork.png"), path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
