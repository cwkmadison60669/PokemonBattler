def attackPokemon(myPokemon, wildPokemon):
    prompt = True
    while prompt:
        move1 = myPokemon.moveSet[0].name
        move2 = myPokemon.moveSet[1].name
        response = input(f"{move1} or {move2}:")
        if response == move1:
            myMove = myPokemon.moveSet[0]
            prompt = False
        elif response == move2:
            myMove = myPokemon.moveSet[1]
            prompt = False
        else:
            print("Invalid input.")

    if myPokemon.speed >= wildPokemon.speed:
        wildPokemon.calculateDamage(myMove, myPokemon.attack, myPokemon.name)
        if wildPokemon.health > 0:
            myPokemon.calculateDamage(wildPokemon.moveSet[1], wildPokemon.attack, wildPokemon.name)
        else:
            myPokemon.calculateDamage(wildPokemon.moveSet[1], wildPokemon.attack, wildPokemon.name)
            if myPokemon.health > 0:
                wildPokemon.calculateDamage(myMove, myPokemon.attack, myPokemon.name)


        print(f"{myPokemon.name} has {myPokemon.health:.2} HP left.")
        print(f"Wild {wildPokemon.name} has {wildPokemon.health:.2f} HP left.")

        if wildPokemon.health <= 0:
            print("The wild pokemon has been defeated.")
            return False
        elif myPokemon.health == 0:
            print("Your pokemon has been defeated.")
            return False
        return True
