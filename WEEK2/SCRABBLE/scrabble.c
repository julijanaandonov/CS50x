#include <cs50.h>
#include <stdio.h>
#include <ctype.h>

int points[26] = {1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 1, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10};
int calculate_points(string word);

int main(void)
{
    string player1 = get_string("Player 1: ");
    string player2 = get_string("Player 2: ");

    int points1 = calculate_points(player1);
    int points2= calculate_points(player2);

    if (points1 > points2)
    {
        printf("Player 1 wins!\n");
    }
    else if (points1 < points2)
    {
        printf("Player 2 wins!\n");
    }
    else
    {
        printf("Tie!\n");
    }
}

int calculate_points(string word)
{
    int total=0;

    for(int i=0; word[i] != '\0'; i++)
    {
        if (isalpha(word[i]))
        {
            char c = toupper(word[i]);
            int index = c - 'A';
            total += points[index];
        }
    }
    return total;
}
