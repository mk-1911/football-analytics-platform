import pandas as pd
import sqlite3

db_file = "football.db"
chunk_size = 100000

conn = sqlite3.connect(db_file)

def drop_columns(chunk, cols_to_drop):
    cols = [c for c in cols_to_drop if c in chunk.columns]
    if cols:
        return chunk.drop(columns=cols)
    return chunk

def clean_appearances(chunk):

    for col in ["appearance_id", "game_id", "player_id",
                "player_club_id", "player_current_club_id",
                "yellow_cards", "goals", "assists"
                "red_cards", "minutes_played"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)

    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")


    return chunk

def clean_club_games(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["game_id", "club_id", "own_goals", "own_position",
                "opponent_id", "opponent_goals", "opponent_position", "is_win"]:

        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)


    chunk["own_manager_name"] = chunk["own_manager_name"].str.strip().str.title()
    chunk["opponent_manager_name"] = chunk["opponent_manager_name"].str.strip().str.title()
    chunk["hosting"] = chunk["hosting"].str.strip().str.title()
    chunk["hosting"] = chunk["hosting"].where(chunk["hosting"].isin(["Home", "Away"]), "Unknown")

    return chunk

def clean_clubs(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["club_id", "squad_size", "average_size", "foreigners_number",
                "foreigners_percentage", "national_team_players", "stadium_seats",
                "national_team_players", "last_season"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)

    chunk["name"] = chunk["name"].str.strip().str.title()
    chunk["stadium_name"] = chunk["stadium_name"].str.strip().str.title()

    return chunk

def clean_competitions(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["country_id"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)


    chunk["country_name"] = chunk["country_name"].fillna("International")
    chunk["domestic_league_code"] = chunk["domestic_league_code"].fillna("INT")
    return chunk

def clean_game_events(chunk):
    chunk = chunk.drop_duplicates()

    chunk = chunk.drop(columns=["description"])

    for col in ["game_id", "minute", "club_id", "player_id", "player_in_id", "player_assist_id"]:

        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)

    return chunk

def clean_game_lineups(chunk):
    chunk = chunk.drop_duplicates()
    chunk = chunk.drop(columns=["team_captain"])

    for col in ["game_id", "player_id", "club_id"]:

        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)


    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")

    chunk["player_name"] = chunk["player_name"].str.strip().str.title()
    chunk["position"] = chunk["position"].str.strip().str.title()
    chunk["number"] = chunk["number"].fillna(0)

    return chunk

def clean_games(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["game_id", "season", "home_club_id", "away_club_id", "home_club_goals",
                "away_club_goals", "home_club_position", "away_club_position",
                "attendance"]:

        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)


    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")

    chunk["home_club_manager_name"] = chunk["home_club_manager_name"].str.strip().str.title()
    chunk["away_club_manager_name"] = chunk["away_club_manager_name"].str.strip().str.title()
    chunk["referee"] = chunk["referee"].str.strip().str.title()
    chunk["home_club_name"] = chunk["home_club_name"].str.strip().str.title()
    chunk["away_club_name"] = chunk["away_club_name"].str.strip().str.title()

    return chunk

def clean_player_valuations(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["player_id", "market_value_in_eur", "current_club_id"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)

    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(chunk["date"], errors="coerce")


    return chunk

def clean_players(chunk):
    chunk = chunk.drop_duplicates()

    chunk = chunk.drop(columns=["contract_expiration_date", "agent_name"])

    for col in ["player_id", "last_season", "current_club_id", "height_in_cm",
                "market_value_in_eur", "highest_market_value_in_eur"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)

    chunk["current_club_name"] = chunk["current_club_name"].str.strip().str.title()
    chunk["first_name"] = chunk["first_name"].fillna("")
    chunk["full_name"] = chunk["first_name"].str.strip() + " " + chunk["last_name"].str.strip()
    chunk["foot"] = chunk["foot"].fillna("Unknown")
    chunk["city_of_birth"] = chunk["city_of_birth"].fillna("Unknown")
    chunk["country_of_birth"] = chunk["country_of_birth"].fillna("Unknown")

    return chunk

def clean_transfers(chunk):
    chunk = chunk.drop_duplicates()

    for col in ["player_id", "from_club_id", "to_club_id", "transfer_fee",
                "market_value_in_eur"]:
        if col in chunk.columns:
            chunk[col] = chunk[col].fillna(0).astype(int)


    if "date" in chunk.columns:
        chunk["transfer_date"] = pd.to_datetime(chunk["transfer_date"], errors="coerce")

    return chunk

def process_file(filename, table_name, cleaner_func):
    for chunk in pd.read_csv(filename, chunksize=chunk_size):
        clean_chunk = cleaner_func(chunk)
        clean_chunk.to_sql(table_name, conn, if_exists="append", index=False)
    print(f"Finished processing {filename}")




process_file(r".\appearances.csv", "appearances", clean_appearances)
process_file(r".\club_games.csv", "club_games", clean_club_games)
process_file(r".\clubs.csv", "clubs", clean_clubs)
process_file(r".\competitions.csv", "competitions", clean_competitions)
process_file(r".\game_events.csv", "game_events", clean_game_events)
process_file(r".\game_lineups.csv", "game_lineups", clean_game_lineups)
process_file(r".\games.csv", "games", clean_games)
process_file(r".\player_valuations.csv", "player_valuations", clean_player_valuations)
process_file(r".\players.csv", "players", clean_players)
process_file(r".\transfers.csv", "transfers", clean_transfers)

conn.close()


