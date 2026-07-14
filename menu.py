import nuke
import PointTracker

naMenu = nuke.menu("Nuke").addMenu("Nikhil Artworks")
naMenu.addCommand("Tracking/Point Tracker", "PointTracker.enableTRS()", "F3")
