#!/bin/sh
# Green menu switch for the four soft keys around the knob as arrows
# (ClusterMapSoftkeys.jar, scripts/menu_switch.sh). The jar comes with an install.
. "`dirname "$0"`/common.sh"
sh "$PKG/lsd_jar.sh" loaded ClusterMapSoftkeys.jar ||
    echo "Note: the soft keys' jar (ClusterMapSoftkeys.jar) is not loaded yet. Install (ClusterMap > 2) and reboot."
sh "$PKG/scripts/menu_switch.sh" CLUSTERMAP_SOFTKEY_DPAD 1 reboot "Soft keys around the knob: arrows in Android Auto and CarPlay"
exit 0
