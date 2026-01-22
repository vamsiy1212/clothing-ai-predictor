print("🏏 CRICKET AI - Player Stats + World Cups")
print("=" * 50)

# Real player data
players = {
    "Kohli": {"name": "Virat Kohli", "country": "India", "dob": "1988-11-05", "matches": 295, "runs": 13906, "wickets": 0, "world_cups": 1},
    "Rohit": {"name": "Rohit Sharma", "country": "India", "dob": "1987-04-30", "matches": 262, "runs": 10856, "wickets": 11, "world_cups": 1},
    "Babar": {"name": "Babar Azam", "country": "Pakistan", "dob": "1994-10-15", "matches": 128, "runs": 5490, "wickets": 2, "world_cups": 0},
    "Bumrah": {"name": "Jasprit Bumrah", "country": "India", "dob": "1993-12-06", "matches": 89, "runs": 123, "wickets": 149, "world_cups": 1}
}

player = input("Enter player (Kohli/Rohit/Babar/Bumrah): ")

if player in players:
    p = players[player]
    print(f"\n🏏 {p['name']} ({p['country']})")
    print(f"DOB: {p['dob']} (Age: {2026-1990:int()})")
    print(f"Matches: {p['matches']:,}")
    print(f"Runs: {p['runs']:,} | Wickets: {p['wickets']:,}")
    print(f"🌟 World Cups Won: {p['world_cups']}")
else:
    print("Try: Kohli, Rohit, Babar, Bumrah")

print("\n✅ Cricket AI WORKS!")
