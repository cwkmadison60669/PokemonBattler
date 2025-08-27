import random
from pokemon import Bulbasaur, Charmander, Squirtle
from battle import attackPokemon

def generatePokemon():
    r = random.randint(1, 3)
    if r == 1:
        return Bulbasaur("Bulbasaur")
    elif r == 2:
        return Charmander("Charmander")
    else:
        return Squirtle("Squirtle")

def main():
    play = True
    while play:
        myTeam = [Bulbasaur("Bulby"), Charmander("CharChar"), Squirtle("Bubbles")]
        wildPokemon = generatePokemon()
        print(f"A wild {wildPokemon.species} has appeared!")

        while True:
            response = input("Choose your Pokemon [Bulbasaur / Charmander / Squirtle]: ")
            if response.lower() == "bulbasaur":
                myPokemon = myTeam[0]
                break
            elif response.lower() == "charmander":
                myPokemon = myTeam[1]
                break
            elif response.lower() == "squirtle":
                myPokemon = myTeam[2]
                break
            else:
                print("Invalid choice")
            
        print(f"{myPokemon.name} has {myPokemon.health} HP.")
        print(f"Wild {wildPokemon.name} has {wildPokemon.health} HP.")

        while attackPokemon(myPokemon, wildPokemon):
            pass               

        again = input("Do you want to battle again (yes/no): ")
        if again.lower() != "yes":
            play = False

    if __name__ == "__main__":
        main()