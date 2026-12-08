#include <stdio.h>
#include <dirent.h>
#include <sys/stat.h>
int main(void) {
    DIR *dir = opendir(".");
    if (dir == NULL) { perror("opendir"); return 1; }
    struct dirent *e; struct stat st;
    while ((e = readdir(dir)) != NULL)
        if (stat(e->d_name, &st) == 0)
            printf("%7lu %6lld B %s\n", (unsigned long)st.st_ino,
                   (long long)st.st_size, e->d_name);
    closedir(dir);
    return 0;
}