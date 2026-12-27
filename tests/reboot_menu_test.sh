#!/bin/sh
# Green menu > 5. Restart the unit (greenmenu/GEM/reboot.sh): restarts only with nothing busy
# and the program there, and says so when it can't. Runs with a stand-in "on" and "pidin".
SH=${SH:-sh}
R=$(cd "$(dirname "$0")/.." && pwd)
T=${TMPDIR:-/tmp}/reboot_test.$$
mkdir -p "$T/bin" "$T/shm" "$T/usr" || exit 1
FAIL=0
sed "s|^PATH=.*|PATH=$T/bin:\$PATH|" "$R/greenmenu/GEM/reboot.sh" > "$T/reboot.sh"
echo 'echo "$@" >> '"$T/called"'; exit ${ON_RC:-0}' > "$T/bin/on"
echo 'cat '"$T/procs"' 2>/dev/null' > "$T/bin/pidin"
echo : > "$T/bin/sleep"; echo : > "$T/bin/sync"
for f in on pidin sleep sync; do { echo '#!/bin/sh'; cat "$T/bin/$f"; } > "$T/x"; cat "$T/x" > "$T/bin/$f"; chmod 755 "$T/bin/$f"; done
try() {   # name, restarted yes|no, words in the answer
    rm -f "$T/called"
    REBOOT_TEST_SHM=$T/shm REBOOT_TEST_APP=$T/usr/app $SH "$T/reboot.sh" > "$T/out" 2>&1
    got=no; if [ -f "$T/called" ]; then got=yes; fi
    if [ $got = "$2" ] && grep "$3" "$T/out" >/dev/null; then :; else echo "FAIL $1: restarted=$got: $(cat "$T/out")"; FAIL=1; fi
}
try no_program no "no restart program"
: > "$T/usr/app"
try plain yes "restarts now"
if [ "$(cat "$T/called")" != "-f rcc /usr/apps/mib2_ioc_flash reboot" ]; then echo "FAIL command: $(cat "$T/called")"; FAIL=1; fi
: > "$T/shm/flash.mib"; try mib_busy no "M.I.B. is busy (flash)"; rm -f "$T/shm/flash.mib"
echo " 123 sh /fs/sda0/ClusterMap/enable_hook.sh" > "$T/procs"; try installing no "being installed"
echo " 123 /mnt/app/eso/bin/apps/gal" > "$T/procs"; try other_programs yes "restarts now"
ON_RC=1; export ON_RC; try command_fails yes "restart command failed"
rm -f "$T"/bin/* "$T"/shm/* "$T"/usr/* "$T"/called "$T"/out "$T"/procs "$T"/x "$T"/reboot.sh
rmdir "$T/bin" "$T/shm" "$T/usr" "$T"
[ $FAIL = 0 ] && echo "reboot menu ok"
exit $FAIL
