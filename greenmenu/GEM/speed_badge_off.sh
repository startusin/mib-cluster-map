#!/bin/sh
# Green menu switch for the speed badge (scripts/menu_switch.sh). Puts the
# hardware decoder back to drawing straight to the cockpit only when 1
# or 2 changed it (an Audi TT keeps its GAL_PLAYER_NVSS_DIRECT=0).
. "`dirname "$0"`/common.sh"
MARK=/mnt/app/eso/lib/gal_dualscreen/speed_badge_direct.mark
sh "$PKG/scripts/menu_switch.sh" CLUSTERMAP_SPEED_BADGE 0 now "Speed badge: OFF"
if [ -f "$MARK" ]; then
    sh "$PKG/scripts/menu_switch.sh" GAL_PLAYER_NVSS_DIRECT 1 phone "Hardware decoder: draws straight to the cockpit again"
    case $? in
        0|3)
            mount -uw /mnt/app 2>/dev/null
            rm -f "$MARK"
            mount -ur /mnt/app 2>/dev/null ;;
    esac
fi
exit 0
