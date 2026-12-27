#!/bin/sh
# Green menu: restart the whole unit (idea and first version by getmarch1,
# #372; the same call as M.I.B.'s apps/reboot). The program is on the unit's
# radio processor: checked first, as it can't be seen in the update packages.
PATH=/proc/boot:/sbin:/bin:/usr/bin:/usr/sbin:$PATH
export PATH
SHM=${REBOOT_TEST_SHM:-/net/rcc/dev/shmem}
APP=${REBOOT_TEST_APP:-/net/rcc/usr/apps/mib2_ioc_flash}

by_hand() { echo "$1 Nothing was done. Hold the power button for about 10 seconds instead."; exit 0; }

# Never while M.I.B. is flashing or backing up, or this package is installing.
for f in flash backup rccd svm vim ambient; do
    if [ -f $SHM/$f.mib ]; then
        echo "M.I.B. is busy ($f). Not restarting: wait until it has finished."
        exit 0
    fi
done
if pidin ar 2>/dev/null | grep -v grep | grep 'able_hook\.sh' >/dev/null; then
    echo "The cluster map is being installed or removed. Not restarting: wait until it has finished."
    exit 0
fi
if [ ! -f $APP ]; then by_hand "This unit has no restart program (mib2_ioc_flash)."; fi

echo "The unit restarts now. Logs not yet saved are lost."
sync; sync; sync
sleep 3
on -f rcc /usr/apps/mib2_ioc_flash reboot || by_hand "The restart command failed."
exit 0
