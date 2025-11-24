#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[])
{
    // Preveri, ali je podan natanko en argument
    if (argc != 2)
    {
        printf("Usage: ./recover FILE\n");
        return 1;
    }

    // Odpri forenzično sliko
    FILE *card = fopen(argv[1], "r");
    if (card == NULL)
    {
        printf("Could not open file.\n");
        return 1;
    }

    uint8_t buffer[512]; // buffer za 512-bajtne bloke
    FILE *img = NULL;    // kazalec na trenutno JPEG datoteko
    char filename[8];    // ime JPEG datoteke: "###.jpg"
    int fileCount = 0;   // števec JPEG datotek

    // Beri bloki po 512 bajtov
    while (fread(buffer, 1, 512, card) == 512)
    {
        // Preveri, ali blok predstavlja začetek JPEG-a
        if (buffer[0] == 0xff && buffer[1] == 0xd8 && buffer[2] == 0xff &&
            (buffer[3] & 0xf0) == 0xe0)
        {
            // Če je JPEG že odprt, ga zapri
            if (img != NULL)
            {
                fclose(img);
            }

            // Ustvari novo ime datoteke
            sprintf(filename, "%03d.jpg", fileCount);
            fileCount++;

            // Odpri novo JPEG datoteko za pisanje
            img = fopen(filename, "w");
            if (img == NULL)
            {
                printf("Could not create output file.\n");
                fclose(card);
                return 1;
            }
        }

        // Če je JPEG odprt, zapiši blok
        if (img != NULL)
        {
            fwrite(buffer, 1, 512, img);
        }
    }

    // Zapri odprte datoteke
    if (img != NULL)
        fclose(img);

    fclose(card);

    return 0;
}
