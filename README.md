# Point Tracker

**Created by Nikhil Artworks**

A lightweight Nuke utility that enables **Translate (T)**, **Rotate (R)** and **Scale (S)** on all supported Tracker points with a single click.

Designed to work with tracking workflows involving **Nuke, Mocha and Silhouette** tracking data imported into Nuke.

---

## Features

- Enable **Translate (T)**, **Rotate (R)** and **Scale (S)** on all supported Tracker points instantly.
- One-click operation.
- Supports **Tracker3** and **Tracker4** nodes.
- Works with supported Mocha and Silhouette tracking workflows inside Nuke.
- Automatic node backup before making changes.
- Undo support.
- Improved tracking data handling.
- Error handling and status messages.
- Keyboard shortcut (**F3**) for quick access.
- Fast and lightweight.

---

## Installation

1. Copy `PointTracker.py` to your `.nuke` directory.
2. Add the provided code to your `menu.py`.
3. Restart Nuke.

---

## Usage

1. Select a supported **Tracker** node.
2. Go to:

```text
Nikhil Artworks
└── Tracking
    └── Point Tracker
```

Or simply press **F3**.

The tool will automatically attempt to enable **Translate (T)**, **Rotate (R)** and **Scale (S)** on all supported Tracker points.

An automatic backup of the selected node is created before modification.

---

## Compatibility

- Nuke 15.x
- Nuke 16.x
- Nuke 17.x
- Nuke 18.x+ (Testing required)

**Tracking Workflows:**
- Nuke Tracker
- Mocha tracking data imported into Nuke
- Silhouette tracking data imported into Nuke

---

## Version

**v2.0** – Major Update

- Added automatic node backup.
- Added Tracker3 support.
- Improved Tracker4 support.
- Improved tracking data handling.
- Added error handling.
- Added Undo support.

---

## License

This project is licensed under the terms provided in the included **LICENSE** file.

---

Built with ❤️ by **Nikhil Artworks**

*Saving artists time, one tool at a time.*
