import random
import time

def start_game():
    print("=" * 45)
    print("   DARK DUNGEON: THE QUEST (TEXT RPG)   ")
    print("=" * 45)
    
    player_name = input("Enter your hero's name: ")
    if not player_name.strip():
        player_name = "Unknown Warrior"
        
    hp = 100
    max_hp = 100
    attack_power = 15
    gold = 20
    inventory = ["Small Health Potion"]

    print(f"\nWelcome {player_name}! You have entered the dungeon. Your goal is to survive and grow stronger!\n")

    # Monster List
    monsters = [
        {"name": "Mud Golem", "hp": 30, "damage": 8, "reward": 12},
        {"name": "Goblin Raider", "hp": 45, "damage": 12, "reward": 20},
        {"name": "Skeleton Warrior", "hp": 60, "damage": 16, "reward": 30},
        {"name": "Cave Bear", "hp": 85, "damage": 22, "reward": 45},
        {"name": "Dark Dragon", "hp": 150, "damage": 32, "reward": 100}
    ]

    while hp > 0:
        print("\n" + "=" * 40)
        print(f"❤️ HP: {hp}/{max_hp} | ⚔️ ATTACK: {attack_power} | 💰 GOLD: {gold} | 🧪 POTIONS: {inventory.count('Small Health Potion')}")
        print("=" * 40)
        print("1 - Explore the Dungeon")
        print("2 - Drink Potion")
        print("3 - Visit Merchant (Shop)")
        print("4 - Exit Game")
        
        choice = input("\nWhat would you like to do? (1-4): ")

        if choice == "1":
            print("\nYou wander deeper into the dark corridors...")
            time.sleep(1)
            
            event = random.randint(1, 100)
            
            # 55% Monster, 25% Treasure, 20% Trap
            if event <= 55:
                # Monster Encounter (Dragon is rare)
                if random.randint(1, 10) == 10:
                    monster_data = monsters[-1] # Dragon
                else:
                    monster_data = random.choice(monsters[:-1])
                    
                m_name = monster_data["name"]
                m_hp = monster_data["hp"]
                m_damage = monster_data["damage"]
                m_reward = monster_data["reward"]

                print(f"\n⚠️ RATTLE! You encountered a **{m_name}**! (HP: {m_hp} | Damage: {m_damage})")
                
                # COMBAT LOOP
                while m_hp > 0 and hp > 0:
                    print(f"\n--- [ COMBAT ] ---")
                    print(f"Your HP: {hp} | {m_name} HP: {m_hp}")
                    print("1 - Attack with Sword")
                    print("2 - Drink Potion")
                    print("3 - Try to Flee")
                    
                    combat_choice = input("Your move: ")
                    
                    if combat_choice == "1":
                        # Player Attacks
                        damage_dealt = random.randint(attack_power - 3, attack_power + 5)
                        m_hp -= damage_dealt
                        print(f"\n⚔️ You hit {m_name}! [{damage_dealt} Damage]")
                        
                        if m_hp <= 0:
                            print(f"🎉 CONGRATULATIONS! {m_name} was defeated!")
                            print(f"💰 You found {m_reward} Gold!")
                            gold += m_reward
                            break
                            
                        # Monster Counterattacks
                        damage_taken = random.randint(m_damage - 2, m_damage + 3)
                        hp -= damage_taken
                        print(f"💥 {m_name} attacked you! [Lost {damage_taken} HP]")
                        
                    elif combat_choice == "2":
                        if "Small Health Potion" in inventory:
                            inventory.remove("Small Health Potion")
                            hp = min(max_hp, hp + 35)
                            print(f"\n🧪 You drank a potion! Restored HP: {hp}/{max_hp}")
                        else:
                            print("\n❌ You have no potions left!")
                            
                    elif combat_choice == "3":
                        if random.randint(1, 2) == 1:
                            print("\n🏃‍♂️ You escaped successfully from the monster!")
                            break
                        else:
                            print("\n❌ You failed to escape! The monster caught you from behind.")
                            damage_taken = random.randint(m_damage - 2, m_damage + 3)
                            hp -= damage_taken
                            print(f"💥 {m_name} struck your back! [Lost {damage_taken} HP]")
                    else:
                        print("\nInvalid move! Turn wasted.")

            elif event <= 80:
                # Treasure
                found_gold = random.randint(15, 35)
                gold += found_gold
                print(f"\n✨ You found an old chest on the floor! Inside was **{found_gold} Gold**!")
                if random.randint(1, 3) == 1:
                    inventory.append("Small Health Potion")
                    print("🧪 Lucky you! The chest also contained a **Small Health Potion**!")
                    
            else:
                # Trap
                trap_damage = random.randint(10, 20)
                hp -= trap_damage
                print(f"\n💥 OUCH! You stepped on a hidden trap! [Lost {trap_damage} HP]")

        elif choice == "2":
            if "Small Health Potion" in inventory:
                inventory.remove("Small Health Potion")
                hp = min(max_hp, hp + 35)
                print(f"\n🧪 Drank a Health Potion. Current HP: {hp}/{max_hp}")
            else:
                print("\n🎒 You have no potions in your bag!")

        elif choice == "3":
            print("\n--- 🛒 DUNGEON MERCHANT ---")
            print(f"Your Gold: {gold}")
            print("1 - Buy Health Potion (+35 HP) -> 15 Gold")
            print("2 - Sharpen Sword (Attack Power +5) -> 30 Gold")
            print("3 - Increase Max HP (+20 Max HP) -> 40 Gold")
            print("4 - Exit Shop")
            
            shop_choice = input("\nYour choice: ")
            if shop_choice == "1":
                if gold >= 15:
                    gold -= 15
                    inventory.append("Small Health Potion")
                    print("\n✅ Purchased a Health Potion!")
                else:
                    print("\n❌ Not enough gold!")
            elif shop_choice == "2":
                if gold >= 30:
                    gold -= 30
                    attack_power += 5
                    print(f"\n⚔️ Sharpened your sword! New Attack Power: {attack_power}")
                else:
                    print("\n❌ Not enough gold!")
            elif shop_choice == "3":
                if gold >= 40:
                    gold -= 40
                    max_hp += 20
                    hp += 20
                    print(f"\n🛡️ Increased endurance! New Max HP: {max_hp}")
                else:
                    print("\n❌ Not enough gold!")

        elif choice == "4":
            print("\nYou fled the dungeon and returned to the village. You are safe for now!")
            break
        else:
            print("\nInvalid choice! Please enter a number between 1 and 4.")

    if hp <= 0:
        print("\n" + "💀" * 15)
        print("GAME OVER! You ran out of HP and perished in the depths of the dungeon...")
        print("💀" * 15)

# Start Game
if __name__ == "__main__":
    start_game()