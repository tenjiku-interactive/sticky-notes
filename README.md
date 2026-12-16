# Sticky Notes for Ubuntu

A lightweight, clean, and modern sticky notes desktop application built specifically for Ubuntu using GTK 3. Keep quick notes on your desktop without needing `sudo` permissions or heavy background services.

---

## Features

* **Rich Text Formatting:** Customize your notes with different system fonts, font sizes (8pt–72pt), **bold**, *italics*, and interactive bulleted lists.
* **Color Coding:** Choose from 5 pastel themes (Yellow, Pink, Green, Blue, Purple) to organize your thoughts visually.
* **Auto-Save & Session Restore:** Notes automatically save as `.note` files in `~/Documents/Sticky Notes` and reopen right where you left off.
* **Safe Deletion:** Deleting a note safely moves it to your system Trash rather than permanently wiping it immediately.
* **Zero Root Access Required:** Installs locally into your user directory (`~/.local/`) with full Ubuntu Application Menu integration.

---

## Download & Installation

You do not need Python or any coding tools installed to run this app.

### 1. Download the App
1. Go to the **[Releases](../../releases)** page on the right side of this repository.
2. Under **Assets** in the latest release, download the **latest** binary.
3. Download the **`stickynotes`** executable file.


### 2. Make it Executable
Open your terminal in the folder where you downloaded the file (usually `Downloads`) and run:
```bash
chmod +x stickynotes
```

### 3. Run or Add to Ubuntu Applications Menu
* **Run immediately:**
  ```bash
  ./stickynotes
  ```
* **Install to your Ubuntu App Launcher (Recommended):**
  ```bash
  ./stickynotes --install
  ```
  *(Optional: You can pass a custom icon image using `./stickynotes --install /path/icon.png`)*

Once installed, press the **Super (Windows) key**, search for **Sticky Notes**, and click to launch!

### 4. Uninstall (Optional)
To remove the application and its launcher icon from your system (your saved notes in `~/Documents/Sticky Notes` will remain intact):
```bash
stickynotes --uninstall
```
*(Or run `./stickynotes --uninstall` from the folder where you downloaded


---
## Keyboard Shortcuts
---

| Shortcut | Action |
| :--- | :--- |
| **`Ctrl + N`** | Create a new sticky note |
| **`Ctrl + O`** | Open existing `.note` files |
| **`Ctrl + S`** | Force save current note |
| **`Ctrl + W`** | Close the active note |
| **`Ctrl + Q`** or **`Alt + F4`** | Save all notes and quit the application |
| **`Ctrl + B`** | Toggle **Bold** text |
| **`Ctrl + I`** | Toggle *Italic* text |
| **`Ctrl + +`** / **`Ctrl + -`** | Increase or decrease font size |
| **`Shift + +`** / **`Shift + -`** | Resize only highlighted/selected text |

---

## Where are my notes stored?

* **Saved Notes:** `~/Documents/Sticky Notes/*.note`
* **Session & App Icon Data:** `~/.local/share/stickynotes/`

---

## License & Third-Party Notices

This application is licensed under the MIT License — see the LICENSE file for details.

### Third-Party Libraries

This project uses GTK and PyGObject, which are licensed under the GNU Lesser General Public License (LGPL) v2.1+.
• Pre-built releases bundle unmodified GTK runtime libraries.
• You can view the LGPL license terms at https://www.gnu.org/licenses/old-licenses/lgpl-2.1.html and obtain the GTK source code at https://www.gtk.org/.
