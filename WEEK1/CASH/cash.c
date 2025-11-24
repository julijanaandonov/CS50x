#include <cs50.h>
#include <stdio.h>

int calculate_quarters(int coins);
int calculate_dimes(int coins);
int calculate_nickles(int coins);
int calculate_pennies(int coins);

int main(void)
{
    int coins;
    do
    {
        coins = get_int("Change owed: ");
    }
    while (coins < 0);

    int quarters = calculate_quarters(coins);
    coins = coins - (quarters * 25);

    int dimes = calculate_dimes(coins);
    coins = coins - (dimes * 10);

    int nickles = calculate_nickles(coins);
    coins = coins - (nickles * 5);

    int pennies = calculate_pennies(coins);
    coins = coins - (pennies * 1);

    int number = (quarters + dimes + nickles + pennies);
    printf("%i\n", number);
}

int calculate_quarters(int coins)
{
    int quarters = 0;
    while (coins >= 25)
    {
        quarters++;
        coins = coins - 25;
    }
    return quarters;
}

int calculate_dimes(int coins)
{
    int dimes = 0;
    while (coins >= 10)
    {
        dimes++;
        coins = coins - 10;
    }
    return dimes;
}

int calculate_nickles(int coins)
{
    int nickles = 0;
    while (coins >= 5)
    {
        nickles++;
        coins = coins - 5;
    }
    return nickles;
}

int calculate_pennies(int coins)
{
    int pennies = 0;
    while (coins >= 1)
    {
        pennies++;
        coins = coins - 1;
    }
    return pennies;
}
