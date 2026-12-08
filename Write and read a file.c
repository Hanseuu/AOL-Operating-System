#include <stdio.h>
#include <stdlib.h>
int main(void) {
    FILE *fp = fopen("scores.txt", "w");
    if (fp == NULL) { perror("fopen"); exit(1); }
    fprintf(fp, "DemoA 71\nDemoB 84\nDemoC 96\n");
    fclose(fp);
    char name[20]; int score;
    fp = fopen("scores.txt", "r");
    if (fp == NULL) { perror("fopen"); exit(1); }
    while (fscanf(fp, "%19s %d", name, &score) == 2)
        printf("%-5s -> %d\n", name, score);
    fclose(fp);
    return 0;
}