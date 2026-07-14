# -------------------------------------------------------
# Point Tracker v1.0
# Enable T, R and S on all Tracker points
# Created by Nikhil Artworks
# Compatible: Nuke 15, 16, 17
# -------------------------------------------------------

import nuke
import re

def enableTRS():
    try:
        node = nuke.selectedNode()
    except:
        nuke.message("Tracker not selected!")
        return

    if node.Class() != "Tracker4":
        nuke.message("Tracker not selected!")
        return

    tracks = node["tracks"]
    data = tracks.toScript()

    pattern = r'(\{curve K x\d+\s0\}\s+\{curve K x\d+\s0\}\s+)([01])\s+([01])\s+([01])(\s+\{curve x\d+.*?\})'

    new_data = re.sub(pattern, r'\g<1>1 1 1\g<5>', data)

    if data == new_data:
        nuke.message("No tracks matched.")
        return

    tracks.fromScript(new_data)

    nuke.message("Done!")