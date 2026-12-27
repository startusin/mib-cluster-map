/*
 * The cockpit picture's brightness for the touchpad cursor's automatic look
 * (player/picture.h), on a host: the mean of its grid, light from 130 and
 * dark again from 100 (in between it stays), measured every 2 s for as long
 * as pictures come, and the file the cursor reads, "<1 light, 0 dark> <mean>",
 * written each time; nothing from a picture too small, and nothing at all
 * with the cursor off.
 *
 * It writes /tmp/clustermap-picture.theme (the path the cursor reads) and
 * removes it.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

#define LOG(...) (printf("      log: " __VA_ARGS__), printf("\n"))
#include "../player/picture.h"

static int fails;
static void check(const char* what, long got, long want) {
    if (got == want) {
        printf("ok    %s\n", what);
    } else {
        printf("FAIL  %s: got %ld, want %ld\n", what, got, want);
        fails++;
    }
}

static unsigned char g_y[800 * 480];
static uint64_t g_now = 1000000000ULL;

/* One picture of one brightness, a measuring step later. */
static void frame(int luma) {
    memset(g_y, luma, sizeof(g_y));
    g_now += PICTURE_EVERY_US;
    picture_note(g_y, 800, 480, g_now);
}

/* The file as the cursor reads it: 1 light, 0 dark, -1 none; the mean in *mean. */
static int file(int* mean) {
    FILE* f = fopen(PICTURE_FILE, "r");
    int light = -1;
    *mean = -1;
    if (f) {
        if (fscanf(f, "%d %d", &light, mean) != 2) light = -2;
        fclose(f);
    }
    return light;
}

int main() {
    int mean;
    unlink(PICTURE_FILE);
    frame(200);
    frame(20);
    check("the cursor off (as shipped): nothing written", file(&mean), -1);
    check("and nothing measured", g_pictureAtUs == 0 && g_pictureLight == -1, 1);

    g_pictureOn = true;
    picture_note(g_y, 16, 8, g_now);
    check("a picture smaller than the grid: nothing", file(&mean), -1);

    frame(200);
    check("a light picture: light", file(&mean), 1);
    check("its mean", mean, 200);
    frame(115);
    check("115: stays light (no flip between 100 and 130)", file(&mean), 1);
    frame(100);
    check("100: dark again", file(&mean), 0);
    frame(129);
    check("129: stays dark", file(&mean), 0);
    frame(130);
    check("130: light", file(&mean), 1);

    /* At most every 2 s: a picture right after is not measured. */
    memset(g_y, 10, sizeof(g_y));
    picture_note(g_y, 800, 480, g_now + PICTURE_EVERY_US / 2);
    check("a picture 1 s later is not measured", file(&mean), 1);

    /* Unchanged, the file is written again so the cursor sees it fresh. */
    unlink(PICTURE_FILE);
    frame(200);
    check("unchanged after 2 s: written again", file(&mean), 1);

    /* A long drive into the evening: still followed. */
    for (int i = 0; i < 5000; i++) frame(200);
    frame(40);
    check("night after hours of day: dark", file(&mean), 0);
    frame(200);
    check("and day again: light", file(&mean), 1);

    /* The mean is of the grid's points, spread over the picture. */
    g_now += PICTURE_EVERY_US;
    for (int r = 0; r < 480; r++)
        memset(g_y + r * 800, r < 240 ? 255 : 0, 800);
    picture_note(g_y, 800, 480, g_now);
    file(&mean);
    check("half white, half black: mean 127", mean, 127);

    unlink(PICTURE_FILE);
    if (fails) {
        printf("%d failed\n", fails);
        return 1;
    }
    printf("CURSOR_PICTURE_TEST_OK\n");
    return 0;
}
