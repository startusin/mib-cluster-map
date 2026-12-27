#!/bin/sh
# Green menu switch for the soft keys around the knob (scripts/menu_switch.sh).
. "`dirname "$0"`/common.sh"
sh "$PKG/scripts/menu_switch.sh" CLUSTERMAP_SOFTKEY_DPAD 0 reboot "Soft keys around the knob: as Audi made them"
exit 0
