def prizeMoneyWonByCarlsen(amount: int, string: str) -> str:
    chef_points = 0
    carlsen_points = 0
    
    for char in string:
        if char == "C":
            carlsen_points += 2
        elif char == "D":
            carlsen_points += 1
            chef_points += 1
        else:
            chef_points += 2
    
    if chef_points > carlsen_points:
        return 40 * amount
    elif carlsen_points > chef_points:
        return 60 * amount
    else:
        return 55 * amount