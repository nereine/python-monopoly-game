import random

class Property:
    def __init__(self, name, price, rent):
        self.name = name
        self.price = price
        self.rent = rent
        self.owner = None

class Player:
    def __init__(self, name):
        self.name = name
        self.money = 1500
        self.position = 0
        self.properties = []
    
    def roll_dice(self):
        return random.randint(1, 6) + random.randint(1,6)
    
    def move(self,steps, board_size):
        old_position = self.position
        self.position = (self.position + steps) % board_size

        if self.position < old_position:
            self.money += 200
            print(f"{self.name} passed GO and recieved $200.")

class MonopolyGame:
    def __init__(self, player_name):
        self.board = [
            "GO",
            Property("Mediterranean Avenue", 60, 2),
            "Community Chest",
            Property("Baltic Avenue", 60, 4),
            "Income Tax",
            Property("Reading Railroad", 200, 25),
            Property("Oriental Avenue", 100, 6),
            "Chance",
            Property("Vermont Avenue", 100, 6),
            Property("Connecticut Avenue", 120, 8),
            "Jail"
        ]

        self.players = [Player(name) for name in player_name]
        self.current_player_index = 0

    def current_player(self):
        return self.players[self.current_player_index]

    def handle_property(self, player, property_space):
        print(
            f"{property_space.name}: "
            f"price ${property_space.price}, rent ${property_space.rent}"
        )

        if property_space.owner is None:
            answer = input("Would you like to buy it? (yes/no): ").lower()

            if answer == "yes" and player.money >= property_space.price:
                player.money -= property_space.price
                player.properties.append(property_space)
                property_space.owner = player

                print(f"{player.name} bought {property_space.name}.")
            
            elif player.money < property_space.price:
                print("You do not have enough money.")
            
            else:
                print(f"{player.name} did not buy the property.")
        
        elif property_space.owner == player:
            print("You already own this property.")
        
        else:
            owner = property_space.owner
            rent = min(property_space.rent, player.money)

            player.money -= rent
            owner.money += rent

            print(f"{player.name} paid ${rent} rent to {owner.name}.")
    
    def handle_special_space(self, player, space):
        if space == "GO":
            print("You landed on GO.")

        elif space == "Community Chest":
            reward = random.choice([50, 100, 200])
            player.money += reward
            print(f"Community Chest: Recieve ${reward}.")
        
        elif space == "Chance":
            change = random.choice([-100, -50, 50, 100])
            player.money += change

            if change >= 0:
                print(f"Chance: Recieve ${change}.")
            else:
                print(f"Chance: Pay ${abs(change)}.")
        elif space == "Income Tax":
            tax = min(200, player.money)
            player.money -= tax
            print(f"{player.name} paid ${tax} in tax.")
        
        elif space == "Jail":
            print("Just visiting Jail.")
    
    def take_turn(self):
        player = self.current_player()

        print(f"\n--- {player.name}'s turn ---")
        print(f"Money: ${player.money}")

        input("Press Enter to roll the dices...")

        dice_total = player.roll_dice()
        player.move(dice_total, len(self.board))

        space = self.board[player.position]

        if isinstance(space, Property):
            space_name = space.name
        else:
            space_name = space
        
        print(f"{player.name} rolled {dice_total}.")
        print(f"{player.name} landed on {space_name}.")

        if isinstance(space, Property):
            self.handle_property(player, space)
        else:
            self.handle_special_space(player, space)

    def remove_bankrupt_players(self):
        for player in self.players[:]:
            if player.money <= 0:
                print(f"{player.name} is bankrupt!")
                self.players.remove(player)

        if self.current_player_index >= len(self.players):
            self.current_player_index = 0

    def play(self):
        while len(self.players) > 1:
            self.take_turn()
            self.remove_bankrupt_players()

            if len(self.players) > 1:
                self.current_player_index = (
                    self.current_player_index + 1
                ) % len(self.players)
        
        print(f"\n{self.player[0].name} wins the game!")

player_names = []

number_of_players = int(input("How many players? "))

for number in range(number_of_players):
    name = input(f"Enter player {number + 1}'s name: ")
    player_names.append(name)

game = MonopolyGame(player_names)
game.play()