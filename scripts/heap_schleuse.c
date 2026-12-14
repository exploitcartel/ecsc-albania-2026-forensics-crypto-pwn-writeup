/* Sample binary like the Heap Schleuse notes (NOT the challenge binary). Cage struct: name 0x20, note 0x18, function pointer at +0x38. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
typedef struct cage { char name[0x20]; char note[0x18]; void (*fn)(struct cage *); } cage_t;
static cage_t *cages[8]; static int ncages;
void print_cage_status(cage_t *c) { printf("Cage '%s' status: OK, note: %.24s\n", c->name, c->note); }
void supervisor_panel(cage_t *c) { (void)c; puts("== SUPERVISOR PANEL =="); fflush(stdout); system("/bin/sh"); }
static void menu(void) { puts("1) Register cage\n2) View cage\n3) List cages\n4) Remove cage\n5) Help\n6) System diagnostics\n0) Exit"); printf("> "); fflush(stdout); }
int main(void) {
    char line[32], name[0x40], buf[0x80]; setvbuf(stdout, NULL, _IONBF, 0);
    puts("Schleuse cage management v2.1");
    for (;;) {
        menu(); if (!fgets(line, sizeof line, stdin)) return 0; int o = atoi(line);
        if (o == 1) {
            if (ncages >= 8) { puts("Full."); continue; }
            cage_t *c = calloc(1, sizeof(cage_t)); printf("Enter cage name: "); fflush(stdout);
            if (!fgets(name, sizeof name, stdin)) return 0; name[strcspn(name, "\n")] = 0; strncpy(c->name, name, 0x1f);
            c->fn = print_cage_status; printf("Enter quick note: "); fflush(stdout);
            memset(buf, 0, sizeof buf); ssize_t n = read(0, buf, 0x7f); (void)n;
            buf[strcspn(buf, "\n")] = 0; memcpy(c->note, buf, strlen(buf));    /* BUG: copies strlen(input) bytes into 0x18 bytes */
            cages[ncages++] = c; printf("Cage %d registered.\n", ncages - 1);
        } else if (o == 2) {
            printf("Cage index: "); fflush(stdout); if (!fgets(line, sizeof line, stdin)) return 0; int i = atoi(line);
            if (i < 0 || i >= ncages) { puts("No such cage."); continue; } cages[i]->fn(cages[i]);
        } else if (o == 3) { for (int i = 0; i < ncages; i++) printf("%d: %s\n", i, cages[i]->name); }
        else if (o == 6) { printf("Status Handler @ %p\n", (void *)print_cage_status); }
        else if (o == 0) return 0; else puts("?");
    }
}
