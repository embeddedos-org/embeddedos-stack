/* Signed: av_grogu
 * Does a file written through eos/filesystem.h outlive a restart when the
 * caller asks for a flash-backed file system?
 * Build (from an eos checkout):
 *   cc -DEOS_ENABLE_FILESYSTEM=1 -Iinclude -Icore/include -Iservices/filesystem/include \
 *      <this file> services/filesystem/src/filesystem.c -o probe && ./probe
 */
#include <stdio.h>
#include <string.h>
#include "eos/filesystem.h"

static int read_index(uint32_t *v) {
    eos_file_t f = eos_fs_open("/index", EOS_O_READ);
    if (f < 0) return -1;
    int n = eos_fs_read(f, v, sizeof *v);
    eos_fs_close(f);
    return n == (int)sizeof *v ? 0 : -1;
}

int main(void) {
    eos_fs_type_t types[] = {EOS_FS_FAT, EOS_FS_LITTLEFS, EOS_FS_SPIFFS, EOS_FS_RAMFS};
    const char *names[] = {"FAT", "LITTLEFS", "SPIFFS", "RAMFS"};
    for (int i = 0; i < 4; i++) {
        eos_fs_config_t c = {types[i], 0, 0x08080000u, 512u * 1024u};
        uint32_t v = 123456, r = 0;
        int init = eos_fs_init(&c);
        eos_fs_stat_t st; eos_fs_stat(&st);
        eos_file_t f = eos_fs_open("/index", EOS_O_WRITE | EOS_O_CREATE);
        int w = eos_fs_write(f, &v, sizeof v), s = eos_fs_sync(f), c2 = eos_fs_close(f);
        int before = read_index(&r);
        eos_fs_deinit();
        int again = eos_fs_init(&c);
        int after = read_index(&r);
        printf("%-8s init=%d write=%d sync=%d close=%d total=%u (asked %u) read-before=%d | re-init=%d read-after=%d exists=%d\n",
               names[i], init, w, s, c2, (unsigned)st.total_bytes, (unsigned)c.size, before, again, after, eos_fs_exists("/index"));
    }
    eos_fs_config_t bad = {(eos_fs_type_t)99, 77, 0xFFFFFFFFu, 0};
    printf("type 99, size 0: init=%d; NULL config: init=%d\n", eos_fs_init(&bad), eos_fs_init(NULL));
    return 0;
}
