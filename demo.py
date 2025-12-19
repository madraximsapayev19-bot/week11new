def  redeem_prize(players_db, prize_catalog, player_id, item_name, quantity):
    if player_id not in players_db:
        raise KeyError('Player not found')
    if item_name not in prize_catalog:
        raise KeyError('Prize not available')
    if type(quantity) != int or quantity < 1:
        raise ValueError('Quantity must be positive integer')
    total = quantity * prize_catalog[item_name]['cost']
    if quantity >= 3 and total > 0:
        total -= 100
    if players_db[player_id]['tickets'] < total:
        raise ValueError('Not enough tickets')
    players_db[player_id]['tickets'] -= total
    return int(total)

def process_redemptions(players_db, prize_catalog, queue):
    dictionary = {}
    dictionary['tickets_spent'] = 0
    dictionary['failed_redemptions'] = 0
    for player_id, item_name, quantity in queue:
        try:
            r_prize = redeem_prize(players_db,prize_catalog,player_id, item_name,quantity)
            dictionary['tickets_spent'] += r_prize
        except (KeyError,ValueError) as e:
            print(f'Redemption Error for {player_id}: {e}')
            dictionary['failed_redemptions'] += 1
    return dictionary


prizes = {
    "Bear": {"cost": 500},
    "Candy": {"cost": 50}
}


players = {
    "P1": {"tickets": 1000},
    "P2": {"tickets": 100}
}

queue = [
    ("P1", "Candy", 4),     # Valid. Cost: (200 - 100) = 100. Rem: 900.
    ("P2", "Bear", 1),      # Error: Cost 500 > 100.
    ("P9", "Toy", 1),       # Error: Player not found.
    ("P1", "PS5", 1),       # Error: Prize not available.
    ("P1", "Bear", 0)       # Error: Quantity must be positive integer.
]
print(process_redemptions(players,prizes,queue))
