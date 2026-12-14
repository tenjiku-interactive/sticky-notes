# Sticky Notes (Ubuntu)

A lightweight sticky notes app for Ubuntu desktop. No sudo needed.

## Get it
    git clone <your-repo-url>
    cd <repo-folder>

Or download `stickynotes-portable.py` from your Git website or Jupyter file browser.

## Run
    python3 stickynotes-portable.py

## Add to the app menu
    python3 stickynotes-portable.py --install

## Notes and limits
- Needs a graphical desktop with Python GTK (standard on Ubuntu desktop).
- Check with `python3 -c "import gi"`.
- Notes are saved in `~/.local/share/stickynotes` on each machine and do not sync.
- Text, color and size are remembered, not screen position. No undo.
