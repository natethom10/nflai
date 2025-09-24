import nfl_data_py as nfl
import pandas as pd

"""
    WHAT TO DO
    1. get schedule and pbp data from 2024 up to week 10
    2. use that data to predict the games which take place after week 10
    3. keep moving the week number back to see how early I can predict games for this season
    4. figure out a scale for last season data and this season data
"""

df = nfl.import_pbp_data([2024, 2025])
schedule = nfl.import_schedules([2024, 2025])
games = {}

week_checked = 3

def check_week(row):
    # Adds week checked to what can be printed so that predictions can be made
    if ((row.week == week_checked) & (row.season == 2025)):
        return True
    return False
    

# Gets the result of all games from the selected seasons
for row in schedule.itertuples(index=False):
    if (check_week(row=row)):
        games[row.game_id] = [row.result, 0, 0]
    if row.result > 0:
        moneyline = row.home_moneyline
    elif row.result < 0:
        moneyline = row.away_moneyline
    else:
        continue
    
    if moneyline > 0:
        odds = (moneyline / 100) + 1
    elif moneyline < 0:
        odds = (100 / -moneyline) + 1
    else:
        odds = 2.0
    
    games[row.game_id] = [row.result, row.spread_line, moneyline, round(odds, 2)]
    
df = df.assign(
    year = df["game_id"].str.split("_").str[0].astype(int),
    week = df["game_id"].str.split("_").str[1].astype(int)
)

data = df[["week", "year", "game_id", "play_type", "posteam", "defteam", "epa", "success"]]
data_old = data[(data["year"] == 2024)]
# data_old = data[(data["year"] == 2023)]
data_new = data[(data["year"] == 2025) & (data["week"] < week_checked)]
# data_new = data[(data["year"] == 2024) & (data["week"] < week_checked)]

# Scrimmage only (pass + run)
offense_df_old = data_old[data_old["play_type"].isin(["pass", "run"])]
offense_epa_team_old = (
    offense_df_old.groupby(["posteam", "game_id"])["epa"].sum()
    .groupby("posteam").mean()
)
defense_epa_team_old = (
    offense_df_old.groupby(["defteam", "game_id"])["epa"].sum()
    .groupby("defteam").mean()
)
# opass_epa_old = (
#     offense_df_old[offense_df_old["play_type"].isin(["pass"])]
#     .groupby(["posteam", "game_id"])["epa"].sum().groupby('posteam').mean()
# )
# dpass_epa_old = (
#     offense_df_old[offense_df_old["play_type"].isin(["pass"])]
#     .groupby(["defteam", "game_id"])["epa"].sum().groupby('defteam').mean()
# )
# orun_epa_old = (
#     offense_df_old[offense_df_old["play_type"].isin(["run"])]
#     .groupby(["posteam", "game_id"])["epa"].sum().groupby('posteam').mean()
# )
# drun_epa_old = (
#     offense_df_old[offense_df_old["play_type"].isin(["run"])]
#     .groupby(["defteam", "game_id"])["epa"].sum().groupby('defteam').mean()
# )


# All other plays
special_df_old = data_old[~data_old["play_type"].isin(["pass", "run"])]
special_off_epa_old = (
    special_df_old.groupby(["posteam", "game_id"])["epa"].sum()
    .groupby("posteam").mean()
)
special_def_epa_old = (
    special_df_old.groupby(["defteam", "game_id"])["epa"].sum()
    .groupby("defteam").mean()
)

# off_success_counts_old = data_old.groupby(["posteam", "game_id"])["success"].sum()
# off_play_counts_old = data_old.groupby(["posteam", "game_id"])["success"].count()
# def_success_counts_old = data_old.groupby(["defteam", "game_id"])["success"].sum()
# def_play_counts_old = data_old.groupby(["defteam", "game_id"])["success"].count()

# Offensive success rate - Not including specials
off_success_counts_old = data_old[data_old["play_type"].isin(["pass", "run"])].groupby(["posteam", "game_id"])["success"].sum()
off_play_counts_old = data_old[data_old["play_type"].isin(["pass", "run"])].groupby(["posteam", "game_id"])["success"].count()
off_success_rate_old = (off_success_counts_old / off_play_counts_old).groupby("posteam").mean()
# Defensive success rate - Not including specials
def_success_counts_old = data_old[data_old["play_type"].isin(["pass", "run"])].groupby(["defteam", "game_id"])["success"].sum()
def_play_counts_old = data_old[data_old["play_type"].isin(["pass", "run"])].groupby(["defteam", "game_id"])["success"].count()
def_success_rate_old = 1 - (def_success_counts_old / def_play_counts_old).groupby("defteam").mean()

# off_pass_success_counts_old = data_old[data_old["play_type"].isin(["pass"])].groupby(["posteam", "game_id"])["success"].sum()
# off_pass_counts_old = data_old[data_old["play_type"].isin(["pass"])].groupby(["posteam", "game_id"])["success"].count()
# off_pass_success_rate_old = (off_pass_success_counts_old / off_pass_counts_old).groupby("posteam").mean()

# def_pass_success_counts_old = data_old[data_old["play_type"].isin(["pass"])].groupby(["defteam", "game_id"])["success"].sum()
# def_pass_counts_old = data_old[data_old["play_type"].isin(["pass"])].groupby(["defteam", "game_id"])["success"].count()
# def_pass_success_rate_old = 1 - (def_pass_success_counts_old / def_pass_counts_old).groupby("defteam").mean()

# off_run_success_counts_old = data_old[data_old["play_type"].isin(["run"])].groupby(["posteam", "game_id"])["success"].sum()
# off_run_counts_old = data_old[data_old["play_type"].isin(["run"])].groupby(["posteam", "game_id"])["success"].count()
# off_run_success_rate_old = (off_pass_success_counts_old / off_pass_counts_old).groupby("posteam").mean()

# def_run_success_counts_old = data_old[data_old["play_type"].isin(["run"])].groupby(["defteam", "game_id"])["success"].sum()
# def_run_counts_old = data_old[data_old["play_type"].isin(["run"])].groupby(["defteam", "game_id"])["success"].count()
# def_run_success_rate_old = 1 - (def_pass_success_counts_old / def_pass_counts_old).groupby("defteam").mean()

# Recent games weighted higher
offense_df_new = data_new[data_new["play_type"].isin(["pass", "run"])]
offense_epa_team_new = (
    offense_df_new.groupby(["posteam", "game_id"])["epa"].sum()
    .groupby("posteam").mean()
)
# EPA per team, defense only
defense_epa_team_new = (
    offense_df_new.groupby(["defteam", "game_id"])["epa"].sum()
    .groupby("defteam").mean()
)
# opass_epa_new = (
#     offense_df_new[offense_df_new["play_type"].isin(["pass"])]
#     .groupby(["posteam", "game_id"])["epa"].sum().groupby('posteam').mean()
# )
# dpass_epa_new = (
#     offense_df_new[offense_df_new["play_type"].isin(["pass"])]
#     .groupby(["defteam", "game_id"])["epa"].sum().groupby('defteam').mean()
# )
# orun_epa_new = (
#     offense_df_new[offense_df_new["play_type"].isin(["run"])]
#     .groupby(["posteam", "game_id"])["epa"].sum().groupby('posteam').mean()
# )
# drun_epa_new = (
#     offense_df_new[offense_df_new["play_type"].isin(["run"])]
#     .groupby(["defteam", "game_id"])["epa"].sum().groupby('defteam').mean()
# )

# All other plays
special_df_old = data_old[~data_old["play_type"].isin(["pass", "run"])]
special_off_epa_old = (
    special_df_old.groupby(["posteam", "game_id"])["epa"].sum()
    .groupby("posteam").mean()
)
special_def_epa_old = (
    special_df_old.groupby(["defteam", "game_id"])["epa"].sum()
    .groupby("defteam").mean()
)

# off_success_counts_new = data_new.groupby(["posteam", "game_id"])["success"].sum()
# off_play_counts_new = data_new.groupby(["posteam", "game_id"])["success"].count()
# def_success_counts_new = data_new.groupby(["defteam", "game_id"])["success"].sum()
# def_play_counts_new = data_new.groupby(["defteam", "game_id"])["success"].count()

# Offensive success rate
off_success_counts_new = data_new[data_new["play_type"].isin(["pass", "run"])].groupby(["posteam", "game_id"])["success"].sum()
off_play_counts_new = data_new[data_new["play_type"].isin(["pass", "run"])].groupby(["posteam", "game_id"])["success"].count()
off_success_rate_new = (off_success_counts_new / off_play_counts_new).groupby("posteam").mean()

# Defensive success rate
def_success_counts_new = data_new[data_new["play_type"].isin(["pass", "run"])].groupby(["defteam", "game_id"])["success"].sum()
def_play_counts_new = data_new[data_new["play_type"].isin(["pass", "run"])].groupby(["defteam", "game_id"])["success"].count()
def_success_rate_new = 1 - (def_success_counts_new / def_play_counts_new).groupby("defteam").mean()

# All other plays
special_df_new = data_new[~data_new["play_type"].isin(["pass", "run"])]
special_off_epa_new = (
    special_df_new.groupby(["posteam", "game_id"])["epa"].sum()
    .groupby("posteam").mean()
)
special_def_epa_new = (
    special_df_new.groupby(["defteam", "game_id"])["epa"].sum()
    .groupby("defteam").mean()
)

# off_pass_success_counts_new = data_new[data_new["play_type"].isin(["pass"])].groupby(["posteam", "game_id"])["success"].sum()
# off_pass_counts_new = data_new[data_new["play_type"].isin(["pass"])].groupby(["posteam", "game_id"])["success"].count()
# off_pass_success_rate_new = (off_pass_success_counts_new / off_pass_counts_new).groupby("posteam").mean()

# def_pass_success_counts_new = data_old[data_old["play_type"].isin(["pass"])].groupby(["defteam", "game_id"])["success"].sum()
# def_pass_counts_new = data_old[data_old["play_type"].isin(["pass"])].groupby(["defteam", "game_id"])["success"].count()
# def_pass_success_rate_new = 1 - (def_pass_success_counts_new / def_pass_counts_new).groupby("defteam").mean()

# off_run_success_counts_new = data_old[data_old["play_type"].isin(["run"])].groupby(["posteam", "game_id"])["success"].sum()
# off_run_counts_new = data_old[data_old["play_type"].isin(["run"])].groupby(["posteam", "game_id"])["success"].count()
# off_run_success_rate_new = (off_pass_success_counts_new / off_pass_counts_new).groupby("posteam").mean()

# def_run_success_counts_new = data_old[data_old["play_type"].isin(["run"])].groupby(["defteam", "game_id"])["success"].sum()
# def_run_counts_new = data_old[data_old["play_type"].isin(["run"])].groupby(["defteam", "game_id"])["success"].count()
# def_run_success_rate_new = 1 - (def_pass_success_counts_new / def_pass_counts_new).groupby("defteam").mean()


weight_old = 0.67

def blend(old_s, new_s, w_old):
    # weighted sum with index alignment but treating missing values as 0
    return old_s.mul(w_old).add(new_s.mul(1 - w_old), fill_value=0)

comparison = pd.DataFrame({
    "Off_EPA_per_game": blend(offense_epa_team_old, offense_epa_team_new, weight_old),
    "Off_Success_rate": blend(off_success_rate_old, off_success_rate_new, weight_old),
    # "OFF_PASS": blend(opass_epa_old, opass_epa_new, weight_old),
    # "OFF_PASS_SR": blend(off_pass_success_rate_old, off_pass_success_rate_new, weight_old),
    # "OFF_RUN": blend(orun_epa_old, orun_epa_new, weight_old),
    # "OFF_RUN_SR": blend(off_run_success_rate_old, off_run_success_rate_new, weight_old),
    "Def_EPA_per_game": blend(defense_epa_team_old, defense_epa_team_new, weight_old),
    "Def_Success_rate": blend(def_success_rate_old, def_success_rate_new, weight_old),
    # "DEF_PASS": blend(dpass_epa_old, dpass_epa_new, weight_old),
    # "DEF_PASS_SR": blend(def_pass_success_rate_old, def_pass_success_rate_new, weight_old),
    # "DEF_RUN": blend(drun_epa_old, drun_epa_new, weight_old),
    # "DEF_RUN_SR": blend(def_run_success_rate_old, def_run_success_rate_new, weight_old),
    "ST_Off_EPA_per_game": blend(special_off_epa_old, special_off_epa_new, weight_old),
    "ST_Def_EPA_per_game": blend(special_def_epa_old, special_def_epa_new, weight_old),
})

correct, wrong = 0, 0
profit = 0
unit = 10
wrong_games = []

# print(comparison)

for game in list(games.keys()):
    items = game.split("_")
    if (int(items[0]) == 2024 or ((int(items[0]) == 2025) and (int(items[1]) != week_checked))):
        continue
    # if (int(items[0]) != 2024 or ((int(items[0]) == 2024) and (int(items[1]) != week_checked))):
    #     continue
    home = items[-1]
    away = items[-2]
    
    home_off_sr = comparison.loc[home, "Off_Success_rate"]
    # home_off_pass_sr = comparison.loc[home, "OFF_PASS_SR"]
    # home_off_run_sr = comparison.loc[home, "OFF_RUN_SR"]
    home_def_sr = comparison.loc[home, "Def_Success_rate"]
    # home_def_pass_sr = comparison.loc[home, "DEF_PASS_SR"]
    # home_def_run_sr = comparison.loc[home, "DEF_RUN_SR"]
    home_off_epa = comparison.loc[home, "Off_EPA_per_game"]
    # home_off_pass_epa = comparison.loc[home, "OFF_PASS"]
    # home_off_run_epa = comparison.loc[home, "OFF_RUN"]
    home_def_epa = comparison.loc[home, "Def_EPA_per_game"]
    # home_def_pass_epa = comparison.loc[home, "DEF_PASS"]
    # home_def_run_epa = comparison.loc[home, "DEF_RUN"]
    
    home_st_off   = comparison.loc[home, "ST_Off_EPA_per_game"]
    home_st_def   = comparison.loc[home, "ST_Def_EPA_per_game"]

    away_off_sr = comparison.loc[away, "Off_Success_rate"]
    # away_off_pass_sr = comparison.loc[away, "OFF_PASS_SR"]
    # away_off_run_sr = comparison.loc[away, "OFF_RUN_SR"]
    away_def_sr = comparison.loc[away, "Def_Success_rate"]
    # away_def_pass_sr = comparison.loc[away, "DEF_PASS_SR"]
    # away_def_run_sr = comparison.loc[away, "DEF_RUN_SR"]
    away_off_epa = comparison.loc[away, "Off_EPA_per_game"]
    # away_off_pass_epa = comparison.loc[away, "OFF_PASS"]
    # away_off_run_epa = comparison.loc[away, "OFF_PASS"]
    away_def_epa = comparison.loc[away, "Def_EPA_per_game"]
    # away_def_pass_epa = comparison.loc[away, "DEF_PASS"]
    # away_def_run_epa = comparison.loc[away, "DEF_RUN"]
    
    away_st_off   = comparison.loc[away, "ST_Off_EPA_per_game"]
    away_st_def   = comparison.loc[away, "ST_Def_EPA_per_game"]
    
    home_sr = 0.6 * home_off_sr + 0.4 * away_def_sr
    away_sr = 0.6 * away_off_sr + 0.4 * home_def_sr
    
    # home_pass = home_off_pass_sr * home_off_pass_epa + away_def_pass_sr * away_def_pass_epa
    # away_pass = away_off_pass_sr * away_off_pass_epa + home_def_pass_sr * home_def_pass_epa
    
    # home_run = home_off_run_sr * home_off_run_epa + away_def_run_sr * away_def_run_epa
    # away_run = away_off_run_sr * away_off_run_epa + home_def_run_sr * home_def_run_epa
    
    home_st_match = 0.5 * (home_st_off + away_st_def)
    away_st_match = 0.5 * (away_st_off + home_st_def)

    beta = 0.2
    home_score = home_sr * (home_off_epa + away_def_epa) + beta * home_st_match
    away_score = away_sr * (away_off_epa + home_def_epa) + beta * away_st_match
    
    # home_score = home_pass + home_run + beta * home_st_match
    # away_score = away_pass + away_run + beta * away_st_match
    
    winner = home if home_score > away_score else away
    
    games[game].append(round(max(home_score, away_score) - min(home_score, away_score), 3))
    
    if home_score > away_score:
        if games[game][0] > 0:
            correct += 1
            profit += (games[game][3] - 1) * unit
            print("\033[92mCorrect! ", winner, game, round(away_score, 2), away, home, round(home_score, 2), games[game], round(profit, 2), "\033[0m")
        else:
            wrong += 1
            profit -= unit
            print("\033[91mWrong!   ", winner, game, round(away_score, 2), away, home, round(home_score, 2), games[game], round(profit, 2), "\033[0m")
            
            wrong_games.append(game)
    elif away_score > home_score:
        if games[game][0] < 0:
            correct += 1
            profit += (games[game][3] - 1) * unit
            print("\033[92mCorrect! ", winner, game, round(away_score, 2), away, home, round(home_score, 2), games[game], round(profit, 2), "\033[0m")
        else:
            wrong += 1
            profit -= unit
            print("\033[91mWrong!   ", winner, game, round(away_score, 2), away, home, round(home_score, 2), games[game], round(profit, 2), "\033[0m")
            
            wrong_games.append(game)


percent = round(correct / (correct + wrong), 2)
if (percent > 0.65):
    print("\033[92m", round(weight_old, 2), correct, wrong, round(correct / (correct + wrong), 2), round(profit, 4), "\033[0m")
else:
    print("\033[91m", round(weight_old, 2), correct, wrong, round(correct / (correct + wrong), 2), round(profit, 4), "\033[0m")
    
# print(round(weight_old, 2), correct, wrong, round(correct / (correct + wrong), 2), round(profit, 4))

filtered = df[df["game_id"].isin(wrong_games)]
# filtered = filtered[["week", "year", "game_id", "play_type", "posteam", "defteam", "epa", "success"]]
off_epa = filtered.groupby(["game_id", "posteam"])["epa"].sum()
# print(off_epa)

expected = []

# for game in wrong_games:
#     home, away = game.split("_")[-2], game.split("_")[-1]
    
#     home_off_sr = comparison.loc[home, "Off_Success_rate"]
#     home_def_sr = comparison.loc[home, "Def_Success_rate"]
#     home_off_epa = comparison.loc[home, "Off_EPA_per_game"]
#     home_def_epa = comparison.loc[home, "Def_EPA_per_game"]
#     home_st_off   = comparison.loc[home, "ST_Off_EPA_per_game"]
#     home_st_def   = comparison.loc[home, "ST_Def_EPA_per_game"]

#     away_off_sr = comparison.loc[away, "Off_Success_rate"]
#     away_def_sr = comparison.loc[away, "Def_Success_rate"]
#     away_off_epa = comparison.loc[away, "Off_EPA_per_game"]
#     away_def_epa = comparison.loc[away, "Def_EPA_per_game"]
#     away_st_off   = comparison.loc[away, "ST_Off_EPA_per_game"]
#     away_st_def   = comparison.loc[away, "ST_Def_EPA_per_game"]
    
#     home_sr = 0.6 * home_off_sr + 0.4 * away_def_sr
#     away_sr = 0.6 * away_off_sr + 0.4 * home_def_sr
    
#     home_st_match = 0.5 * (home_st_off + away_st_def)
#     away_st_match = 0.5 * (away_st_off + home_st_def)

#     beta = 0.2
#     home_score = home_sr * (home_off_epa + away_def_epa) + beta * home_st_match
#     away_score = away_sr * (away_off_epa + home_def_epa) + beta * away_st_match
    
#     # print(home, round(home_score, 2), away, round(away_score, 2))
    
#     expected.append({home: round(home_score, 2)})
#     expected.append({away: round(away_score, 2)})

# print(expected)

"""
    To make model better:
        1. Compare offensive epa of passing/running against defensive epa of the same categories
        2. Look into other possible metrics to add
        3. Evaluate the epa and expected epa of games predicted incorrectly to find possible correlation
        4. Implement logistic regression model which predicts games at a higher clip?
"""