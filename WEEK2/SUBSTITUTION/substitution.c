#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <cs50.h>

int main(int argc, string argv[])
{
    if (argc != 2)
    {
        printf("Error: Need 1 key\n");
        return 1;
    }

    string key = argv[1];

    if (strlen(key) != 26)
    {
        printf("Error: Key must have 26 signs\n");
        return 1;
    }

    for (int i=0; i < 26; i++)
    {
        char sign = key[i];
        if (!isalpha(sign))
        {
            printf("Error: key needs to have 1 letter 1 time\n");
            return 1;
        }
    }

    int counts[26] = {0};
    for (int i = 0; i < 26; i++)
    {
        char upper_char = toupper(key[i]);
        int index = upper_char - 'A';

        if (counts[index] > 0)
        {
            printf("Error: Each letter must appear exactly once\n");
            return 1;
        }
        counts[index]++;
    }
    string text=get_string("plaintext: \n");
    printf("ciphertext: ");
    for (int i = 0, n = strlen(text); i < n; i++)
    {
        char current_char = text[i];

        if (isupper(current_char))
        {
            int index = current_char - 'A';
            printf("%c", toupper(key[index]));
        }
        else if (islower(current_char))
        {
            int index = current_char - 'a';
            printf("%c", tolower(key[index]));
        }
        else
        {
            printf("%c", current_char);
        }
    }
    printf("\n");

    return 0;
}
