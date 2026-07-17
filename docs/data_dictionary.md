# Data Dictionary

Generated date: 2026-07-17

Source: Fjelstul World Cup Database CSV tables and upstream codebook.

Data types include the upstream codebook type and the pandas-inferred dtype from the downloaded CSV files. Missing-value percentages are calculated from the raw CSVs without cleaning or transformation.

## award_winners.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| award_id | text | object | The unique ID number for the award. References {award_id} in the {awards} dataset. | 0.00% | A-4, A-5, A-6 |
| award_name | enum | object | The name of the award. The possible values are: {Golden Ball}, {Silver Ball}, {Bronze Ball}, {Golden Boot}, {Silver Boot}, {Bronze Boot}, {Golden Glove}, {Best Young Player}.  | 0.00% | Golden Boot, Silver Boot, Bronze Boot |
| shared | boolean | int64 | Whether the award was shared between multiple players. Coded {1} if the award was shared and {0} otherwise. | 0.00% | 0, 1 |
| player_id | text | object | The unique ID number for the player who won the award. References {player_id} in the {players} dataset. | 0.00% | P-56486, P-18628, P-71973 |
| family_name | text | object | The family name of the player who won the award. | 0.00% | Stábile, Cea, Patenaude |
| given_name | text | object | The given name of the player who won the award. | 0.00% | Guillermo, Pedro, Bert |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-03, T-84, T-83 |
| team_name | text | object | The name of the team of the player who won the award. | 0.00% | Argentina, Uruguay, United States |
| team_code | text | object | The 3-letter code for the team of the player who won the award. | 0.00% | ARG, URY, USA |

## awards.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| award_id | text | object | The unique ID number for the award. Has the format {A-#}, where the number is a counter. | 0.00% | A-1, A-2, A-3 |
| award_name | enum | object | The name of the award. The possible values are: {Golden Ball}, {Silver Ball}, {Bronze Ball}, {Golden Boot}, {Silver Boot}, {Bronze Boot}, {Golden Glove}, {Best Young Player}.  | 0.00% | Golden Ball, Silver Ball, Bronze Ball |
| award_description | text | object | A description of the award. | 0.00% | best player, second best player, third best player |
| year_introduced | integer | int64 | The year the award was first introduced. | 0.00% | 1978, 1930, 1994 |

## bookings.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| booking_id | text | object | The unique ID number for the booking. Has the format {B-####}, where the number is a counter that is assigned with the data sorted by the match ID, then the minute of the booking. | 0.00% | B-0001, B-0002, B-0003 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1970, WC-1974, WC-1978 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1970 FIFA Men's World Cup, 1974 FIFA Men's World Cup, 1978 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match in which the booking occurred. References {match_id} in the {matches} dataset. | 0.00% | M-1970-01, M-1970-06, M-1970-07 |
| match_name | text | object | The name of the match in which the booking occurred. | 0.00% | Mexico vs Soviet Union, Italy vs Sweden, Brazil vs Czechoslovakia |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1970-05-31, 1970-06-03, 1970-06-06 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, quarter-finals, semi-finals |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 2, Group 3 |
| team_id | text | object | The unique ID number for the team of the player who was booked. References {team_id} in the {teams} dataset. | 0.00% | T-72, T-46, T-74 |
| team_name | text | object | The name of the team of the player who was booked. | 0.00% | Soviet Union, Mexico, Sweden |
| team_code | text | object | The 3-letter code for the team of the player who was booked. | 0.00% | SUN, MEX, SWE |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 0, 1 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 1, 0 |
| player_id | text | object | The unique ID number for the player who was booked. References {player_id} in the {players} dataset. | 0.00% | P-33189, P-43733, P-52906 |
| family_name | text | object | The family name of the player who was booked. | 0.00% | Asatiani, Nodia, Lovchev |
| given_name | text | object | The given name of the player who was booked. | 0.00% | Kakhi, Givi, Evgeny |
| shirt_number | integer | int64 | The shirt number of the player who was booked. | 0.00% | 11, 19, 6 |
| minute_label | text | object | The minute of the match in which the booking occurred in the format {#'} or {#'+#'}. | 0.00% | 30', 31', 34' |
| minute_regulation | integer | int64 | The minute of regulation time in which the booking occurred. | 0.00% | 30, 31, 34 |
| minute_stoppage | integer | int64 | The minute of stoppage time in which the booking occurred. Coded {0} if the substitution did not occur during stoppage time. | 0.00% | 0, 2, 1 |
| match_period | enum | object | The period of the match in which the booking occurred. The possible values are: {first half}, {first half, stoppage time}, {second half}, {second half, stoppage time}, {extra time, first half}, {extra time, first half, stoppage time}, {extra time, second half}, {extra time, second half, stoppage time}, {after extra time}. | 0.00% | first half, second half, extra time, second half |
| yellow_card | boolean | int64 | Whether the booking was a yellow card. Coded {1} if the card is a yellow card and {0} otherwise. | 0.00% | 1, 0 |
| red_card | boolean | int64 | Whether the booking was a red card. Coded {1} if the card is a red card and {0} otherwise. | 0.00% | 0, 1 |
| second_yellow_card | boolean | int64 | Whether the booking was a second yellow card. Coded {1} if the booking is a second yellow and {0} otherwise. | 0.00% | 0, 1 |
| sending_off | boolean | int64 | Whether the booking resulted in the player being sent off. Coded {1} if the player was sent off and {0} otherwise. | 0.00% | 0, 1 |

## confederations.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| confederation_id | text | object | The unique ID number for the confederation. Has the format {CF-#}, where the number is a counter that is assigned with the confederations sorted in alphabetical order. | 0.00% | CF-1, CF-2, CF-3 |
| confederation_name | text | object | The name of the confederation. | 0.00% | Asian Football Confederation, Confederation of African Football, Confederation of North, Central American and Caribbean Association Football |
| confederation_code | text | object | The abbreviation for the confederation. | 0.00% | AFC, CAF, CONCACAF |
| confederation_wikipedia_link | text | object | The Wikipedia link for the confederation. | 0.00% | https://en.wikipedia.org/wiki/Asian_Football_Confederation, https://en.wikipedia.org/wiki/Confederation_of_African_Football, https://en.wikipedia.org/wiki/CONCACAF |

## goals.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| goal_id | text | object | The unique ID number for the goal. Has the format {G-####}, where the number is a counter that is assigned with the data sorted by the match ID, then the minute of the goal. | 0.00% | G-0001, G-0002, G-0003 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match in which the goal occurred. References {match_id} in the {matches} dataset. | 0.00% | M-1930-01, M-1930-02, M-1930-03 |
| match_name | text | object | The name of the match in which the goal occurred. | 0.00% | France vs Mexico, United States vs Belgium, Yugoslavia vs Brazil |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-14, 1930-07-15 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 4, Group 2 |
| team_id | text | object | The unique ID number for the team that scored the goal. References {team_id} in the {teams} dataset. For own goals, this is the team that is awarded the goal, not the team of the player who scored the own goal. | 0.00% | T-30, T-46, T-83 |
| team_name | text | object | The name of the team of the player who scored the goal. | 0.00% | France, Mexico, United States |
| team_code | text | object | The 3-letter code for the team of the player who scored the goal. | 0.00% | FRA, MEX, USA |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 1, 0 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 0, 1 |
| player_id | text | object | The unique ID number for the player who scored the goal. References {player_id} in the {players} dataset. | 0.00% | P-05470, P-99087, P-60620 |
| family_name | text | object | The family name of the player who scored the goal. | 0.00% | Laurent, Langiller, Maschinot |
| given_name | text | object | The given name of the player who scored the goal. | 0.00% | Lucien, Marcel, André |
| shirt_number | integer | int64 | The shirt number of the player who scored the goal. | 0.00% | 0, 9, 8 |
| player_team_id | text | object | The unique ID number for the team of the player who scored the goal. References {team_id} in the {teams} dataset. For own goals, this is the team of the player who scored the own goal, not the team that is awarded the goal. | 0.00% | T-30, T-46, T-83 |
| player_team_name | text | object | The name of the team of the player who scored the goal. | 0.00% | France, Mexico, United States |
| player_team_code | text | object | The 3-letter code for the team of the player who scored the goal. | 0.00% | FRA, MEX, USA |
| minute_label | text | object | The minute of the match in which the goal occurred in the format {#'} or {#'+#'}. | 0.00% | 19', 40', 43' |
| minute_regulation | integer | int64 | The minute of regulation time in which the substitution occurred. | 0.00% | 19, 40, 43 |
| minute_stoppage | integer | int64 | The minute of stoppage time in which the goal occurred. Coded {0} if the substitution did not occur during stoppage time. | 0.00% | 0, 3, 1 |
| match_period | enum | object | The period of the match in which the goal occurred. The possible values are: {first half}, {first half, stoppage time}, {second half}, {second half, stoppage time}, {extra time, first half}, {extra time, first half, stoppage time}, {extra time, second half}, {extra time, second half, stoppage time}, {after extra time}. | 0.00% | first half, second half, extra time, first half |
| own_goal | boolean | int64 | Whether the goal was an own goal. Coded {1} if the goal was an own goal and {0} otherwise. | 0.00% | 0, 1 |
| penalty | boolean | int64 | Whether the goal was a penalty that occurred during the game, as opposed to during a penalty shootout. Coded {1} if the goal was a penalty that occurred during the game and {0} otherwise. | 0.00% | 0, 1 |

## group_standings.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1950, WC-1954 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1950 FIFA Men's World Cup, 1954 FIFA Men's World Cup |
| stage_number | integer | int64 | The number of the stage. | 0.00% | 1, 2 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, first round, final round |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 2, Group 3 |
| position | integer | int64 | The team's final position in the group. | 0.00% | 1, 2, 3 |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-03, T-13, T-30 |
| team_name | text | object | The name of the team. | 0.00% | Argentina, Chile, France |
| team_code | text | object | The 3-letter code for the team. | 0.00% | ARG, CHL, FRA |
| played | integer | int64 | The number of matches that the team played in the group. | 0.00% | 3, 2, 1 |
| wins | integer | int64 | The number of matches that the team won in the group stage. | 0.00% | 3, 2, 1 |
| draws | integer | int64 | The number of matches that the team drew in the group stage. | 0.00% | 0, 1, 2 |
| losses | integer | int64 | The number of matches that the team lost in the group stage. | 0.00% | 0, 1, 2 |
| goals_for | integer | int64 | The number of goals scored by the team in the group stage. | 0.00% | 10, 5, 4 |
| goals_against | integer | int64 | The number of goals scored against the team in the group stage. | 0.00% | 4, 3, 13 |
| goal_difference | integer | int64 | The team's goal difference in the group stage. | 0.00% | 6, 2, 1 |
| points | integer | int64 | The number of points that the team earned in the group. | 0.00% | 6, 4, 2 |
| advanced | boolean | int64 | Whether the team advanced out of the group. Coded {1} if the team advanced and {0} otherwise. | 0.00% | 1, 0 |

## groups.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1950, WC-1954 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1950 FIFA Men's World Cup, 1954 FIFA Men's World Cup |
| stage_number | integer | int64 | The number of the stage. | 0.00% | 1, 2 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, first round, final round |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 2, Group 3 |
| count_teams | integer | int64 | The number of teams in the group. | 0.00% | 4, 3, 2 |

## host_countries.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-84, T-41, T-30 |
| team_name | text | object | The name of the team. | 0.00% | Uruguay, Italy, France |
| team_code | text | object | The 3-letter code for the team. | 0.00% | URY, ITA, FRA |
| performance | text | object | The furthest stage of the tournament reached by the host country's team. | 0.00% | champions, quater-finals, runners-up |

## manager_appearances.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match. References {match_id} in the {matches} dataset. | 0.00% | M-1930-01, M-1930-02, M-1930-03 |
| match_name | text | object | The name of the match.  | 0.00% | France vs Mexico, United States vs Belgium, Yugoslavia vs Brazil |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-14, 1930-07-15 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 4, Group 2 |
| team_id | text | object | The unique ID number for the team of the manager. References {team_id} in the {teams} dataset. | 0.00% | T-30, T-46, T-83 |
| team_name | text | object | The name of the team of the manager. | 0.00% | France, Mexico, United States |
| team_code | text | object | The 3-letter code for the team of the manager. | 0.00% | FRA, MEX, USA |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 1, 0 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 0, 1 |
| manager_id | text | object | The unique ID number for the manager. References {manager_id} in the {managers} dataset. | 0.00% | M-075, M-235, M-265 |
| family_name | text | object | The family name of the manager. | 0.00% | Caudron, Luque de Serrallonga, Millar |
| given_name | text | object | The given name of the manager. | 0.00% | Raoul, Juan, Robert |
| country_name | text | object | The name of the manager's home country. | 0.00% | France, Mexico, Scotland |

## manager_appointments.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-56, T-30, T-09 |
| team_name | text | object | The name of the team of the manager. | 0.00% | Peru, France, Brazil |
| team_code | text | object | The 3-letter code for the team. | 0.00% | PER, FRA, BRA |
| manager_id | text | object | The unique ID number for the manager. References {manager_id} in the {managers} dataset. | 0.00% | M-061, M-075, M-091 |
| family_name | text | object | The family name of the manager. | 0.00% | Bru, Caudron, de Carvalho Rodrigues |
| given_name | text | object | The given name of the manager. | 0.00% | Francisco, Raoul, Píndaro |
| country_name | text | object | The name of the manager's home country. | 0.00% | Spain, France, Brazil |

## managers.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| manager_id | text | object | The unique ID number for the manager. Has the format {M-####}, where the number is a counter that is assigned with the data sorted by the year of the manager's first appearance, then by the manager's family name, and then by the manager's given name. | 0.00% | M-001, M-002, M-003 |
| family_name | text | object | The family name of the manager. | 0.00% | Acosta, Addo, Adshead |
| given_name | text | object | The given name of the manager. | 0.00% | Nelson, Otto, John |
| female | boolean | int64 | Whether the manager is female. Coded {1} if the manager is female and {0} if the manager is male. | 0.00% | 0, 1 |
| country_name | text | object | The name of the manager's home country. | 0.00% | Uruguay, Ghana, England |
| manager_wikipedia_link | text | object | The Wikipedia link for the manager. | 0.00% | https://en.wikipedia.org/wiki/Nelson_Acosta, https://en.wikipedia.org/wiki/Otto_Addo, https://en.wikipedia.org/wiki/John_Adshead |

## matches.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match. Has the format {M-####-##}, where the first number is the year of the tournament and the second number is a within-tournament counter that is assigned with the data sorted by the date of the match, then by the time of the match, then by the name of the group, and then by name of the home team. | 0.00% | M-1930-01, M-1930-02, M-1930-03 |
| match_name | text | object | The name of the match.  | 0.00% | France vs Mexico, United States vs Belgium, Yugoslavia vs Brazil |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 4, Group 2 |
| group_stage | boolean | int64 | Whether the match is a group stage match. Coded {1} if the match is a group stage match and {0} otherwise. | 0.00% | 1, 0 |
| knockout_stage | boolean | int64 | Whether the match is a knockout stage match. Coded {1} if the match is a knockout stage match and {0} otherwise. | 0.00% | 0, 1 |
| replayed | boolean | int64 | Whether the match was replayed. Coded {1} if the match was replayed and {0} otherwise. | 0.00% | 0, 1 |
| replay | boolean | int64 | Whether the match was a replay. Coded {1} if the match was a replay and {0} otherwise. | 0.00% | 0, 1 |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-14, 1930-07-15 |
| match_time | integer | object | The time of the match in the format {HH:MM}. | 0.00% | 15:00, 12:45, 14:50 |
| stadium_id | text | object | The unique ID number for the stadium. References {stadium_id} in the {stadiums} dataset. | 0.00% | S-240, S-239, S-238 |
| stadium_name | text | object | The name of the stadium. | 0.00% | Estadio Pocitos, Estadio Gran Parque Central, Estadio Centenario |
| city_name | text | object | The city in which the match was played. | 0.00% | Montevideo, Turin, Trieste |
| country_name | text | object | The name of the country in which the match was played. | 0.00% | Uruguay, Italy, France |
| home_team_id | text | object | The unique ID number for the home team. References {team_id} in the {teams} dataset. | 0.00% | T-30, T-83, T-87 |
| home_team_name | text | object | The name of the home team. See the {teams} dataset. | 0.00% | France, United States, Yugoslavia |
| home_team_code | text | object | The 3-letter code for the home team. | 0.00% | FRA, USA, YUG |
| away_team_id | text | object | The unique ID number for the away team. References {team_id} in the {teams} dataset. | 0.00% | T-46, T-06, T-09 |
| away_team_name | text | object | The name of the away team. See the {teams} dataset. | 0.00% | Mexico, Belgium, Brazil |
| away_team_code | text | object | The 3-letter code for the away team. | 0.00% | MEX, BEL, BRA |
| score | text | object | The score of the match in the format {#-#}, where the first number is the score of the home team and the second number is the score of the away team. | 0.00% | 4–1, 3–0, 2–1 |
| home_team_score | integer | int64 | The score of the home team. | 0.00% | 4, 3, 2 |
| away_team_score | integer | int64 | The score of the away team. | 0.00% | 1, 0, 3 |
| home_team_score_margin | integer | int64 | The score margin for the home team. | 0.00% | 3, 1, 2 |
| away_team_score_margin | integer | int64 | The score margin for the away team. | 0.00% | -3, -1, -2 |
| extra_time | boolean | int64 | Whether the match went to extra time. Coded {1} if the match went to extra time and {0} otherwise. | 0.00% | 0, 1 |
| penalty_shootout | boolean | int64 | Whether the match ended in a penalty shootout. Coded {1} if the match ended in a penalty shootout and {0} otherwise. | 0.00% | 0, 1 |
| score_penalties | text | object | The score of the penalty shootout in the format {#-#}. Coded {0-0} if there was not a penalty shootout. | 0.00% | 0-0, 5–4, 3–4 |
| home_team_score_penalties | integer | int64 | The score of the home team in the penalty shootout. Coded {NA} if there was not a penalty shootout. | 0.00% | 0, 5, 3 |
| away_team_score_penalties | integer | int64 | The score of the away team in the penalty shootout. Coded {NA} if there was not a penalty shootout. | 0.00% | 0, 4, 1 |
| result | enum | object | The result of the match. The possible values are: {home team win}, {away team win}, {draw}, {replayed}. | 0.00% | home team win, draw, away team win |
| home_team_win | boolean | int64 | Whether the home team won the match. Coded {1} if the home team won the match and {0} otherwise. | 0.00% | 1, 0 |
| away_team_win | boolean | int64 | Whether the home team won the match. Coded {1} if the home team won the match and {0} otherwise. | 0.00% | 0, 1 |
| draw | boolean | int64 | Whether the match ended in a draw. Coded {1} of the match ended in a draw and {0} otherwise. | 0.00% | 0, 1 |

## penalty_kicks.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| penalty_kick_id | text | object | The unique ID number for the penalty kick. Has the format {PK-####}, where the number is a counter that is assigned with the data sorted by the match ID, then the minute of the penalty kick. | 0.00% | PK-001, PK-002, PK-003 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1982, WC-1986, WC-1990 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1982 FIFA Men's World Cup, 1986 FIFA Men's World Cup, 1990 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match in which the penalty kick occurred. References {match_id} in the {matches} dataset. | 0.00% | M-1982-50, M-1986-45, M-1986-46 |
| match_name | text | object | The name of match in which the penalty kick occurred. | 0.00% | West Germany vs France, Brazil vs France, West Germany vs Mexico |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1982-07-08, 1986-06-21, 1986-06-22 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | semi-finals, quarter-finals, round of 16 |
| group_name | text | object | The name of the group. | 0.00% | not applicable |
| team_id | text | object | The unique ID number for the team of the player who took the penalty kick. References {team_id} in the {teams} dataset. | 0.00% | T-86, T-30, T-09 |
| team_name | text | object | The name of the team of the player who took the penalty kick. | 0.00% | West Germany, France, Brazil |
| team_code | text | object | The 3-letter code for the team of the player who took the penalty kick. | 0.00% | DEU, FRA, BRA |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 1, 0 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 0, 1 |
| player_id | text | object | The unique ID number for the player who took the penalty kick. References {player_id} in the {players} dataset. | 0.00% | P-68969, P-48686, P-45695 |
| family_name | text | object | The family name of the player who took the penalty kick. | 0.00% | Kaltz, Breitner, Stielike |
| given_name | text | object | The given name of the player who took the penalty kick. | 0.00% | Manfred, Paul, Uli |
| shirt_number | integer | int64 | The shirt number of the player who took the penalty kick.  | 0.00% | 20, 3, 15 |
| converted | boolean | int64 | Whether the penalty kick was converted. Coded {1} if the penalty kick was converted and {0} otherwise. | 0.00% | 1, 0 |

## player_appearances.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1970, WC-1974, WC-1978 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1970 FIFA Men's World Cup, 1974 FIFA Men's World Cup, 1978 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match. References {match_id} in the {matches} dataset. | 0.00% | M-1970-01, M-1970-02, M-1970-03 |
| match_name | text | object | The name of the match. | 0.00% | Mexico vs Soviet Union, Uruguay vs Israel, England vs Romania |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1970-05-31, 1970-06-02, 1970-06-03 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, quarter-finals, semi-finals |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 2, Group 3 |
| team_id | text | object | The unique ID number for the team of the player. References {team_id} in the {teams} dataset. | 0.00% | T-46, T-72, T-84 |
| team_name | text | object | The name of the team of the player. | 0.00% | Mexico, Soviet Union, Uruguay |
| team_code | text | object | The 3-letter code for the team of the player. | 0.00% | MEX, SUN, URY |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 1, 0 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 0, 1 |
| player_id | text | object | The unique ID number for the player. References {player_id} in the {players} dataset. | 0.00% | P-66980, P-64553, P-42664 |
| family_name | text | object | The family name of the player. | 0.00% | Calderón, Peña, Pérez |
| given_name | text | object | The given name of the player. | 0.00% | Ignacio, Gustavo, Mario |
| shirt_number | integer | int64 | The shirt number of the player. | 0.00% | 1, 3, 5 |
| position_name | text | object | The name of the position of the player. | 0.00% | goal keeper, defender, midfielder |
| position_code | text | object | A 2-letter or 3-letter code that indicates the position of the player. | 0.00% | GK, DF, MF |
| starter | boolean | int64 | Whether the player started the match. Coded {1} if the player started the match and {0} otherwise. | 0.00% | 1, 0 |
| substitute | boolean | int64 | Whether the player was a substitute. Coded {1} if the player was a substitute and {0} otherwise. | 0.00% | 0, 1 |

## players.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| player_id | text | object | The unique ID number for the player. Has the format {P-#####}, where the number is a randomly drawn, uniquely identifying number. | 0.00% | P-35894, P-29915, P-03484 |
| family_name | text | object | The family name of the player. | 0.00% | A'Court, Aarønes, Aaronson |
| given_name | text | object | The given name of the player. | 0.00% | Alan, Ann Kristin, Brenden |
| birth_date | date | object | The birth date of the player in the format {YYYY-MM-DD}. | 0.01% | 1934-09-30, 1973-01-19, 2000-10-22 |
| female | boolean | int64 | Whether the player is female. Coded {1} if the player is female and {0} if the player is male. | 0.00% | 0, 1 |
| goal_keeper | boolean | int64 | Whether the player was a goal keeper. Coded {1} if the player was a goal keeper and {0} otherwise. | 0.00% | 0, 1 |
| defender | boolean | int64 | Whether the player was a defender. Coded {1} if the player was a defender and {0} otherwise. | 0.00% | 0, 1 |
| midfielder | boolean | int64 | Whether the player was a midfielder. Coded {1} if the player was a midfielder and {0} otherwise. | 0.00% | 0, 1 |
| forward | boolean | int64 | Whether the player was a forward. Coded {1} if the player was a forward and {0} otherwise. | 0.00% | 1, 0 |
| count_tournaments | integer | int64 | The number of tournaments that the player participated in. | 0.00% | 1, 2, 3 |
| list_tournaments | text | object | A list of tournaments that the player participated in, separated by a comma. | 0.00% | 1958, 1995, 1999, 2022 |
| player_wikipedia_link | text | object | The name of the team of the player. | 0.00% | https://en.wikipedia.org/wiki/Alan_A%27Court, https://en.wikipedia.org/wiki/Ann_Kristin_Aar%C3%B8nes, https://en.wikipedia.org/wiki/Brenden_Aaronson |

## qualified_teams.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-03, T-06, T-07 |
| team_name | text | object | The name of the team. | 0.00% | Argentina, Belgium, Bolivia |
| team_code | text | object | The 3-letter code for the team. | 0.00% | ARG, BEL, BOL |
| count_matches | integer | int64 | The number of matches that the team played in the tournament. | 0.00% | 5, 2, 3 |
| performance | text | object | The furthest stage of the tournament reached by the team. | 0.00% | final, group stage, semi-finals |

## referee_appearances.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match. References {match_id} in the {matches} dataset. | 0.00% | M-1930-01, M-1930-02, M-1930-03 |
| match_name | text | object | The name of the match. | 0.00% | France vs Mexico, United States vs Belgium, Yugoslavia vs Brazil |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-14, 1930-07-15 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 4, Group 2 |
| referee_id | text | object | The unique ID number for the referee. References {referee_id} in the {referees} dataset. | 0.00% | R-251, R-260, R-430 |
| family_name | text | object | The family name of the referee. | 0.00% | Lombardi, Macías, Tejada |
| given_name | text | object | The given name of the referee. | 0.00% | Domingo, José, Aníbal |
| country_name | text | object | The name of the referee's home country. | 0.00% | Uruguay, Argentina, Chile |
| confederation_id | text | object | The unique ID number for the confederation. References {confederation_id} in the {confederations} dataset. | 0.00% | CF-4, CF-6, CF-2 |
| confederation_name | text | object | The name of the confederation. | 0.00% | South American Football Confederation, Union of European Football Associations, Confederation of African Football |
| confederation_code | text | object | The abbreviation for the confederation. | 0.00% | CONMEBOL, UEFA, CAF |

## referee_appointments.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| referee_id | text | object | The unique ID number for the referee. References {referee_id} in the {referees} dataset. | 0.00% | R-039, R-091, R-116 |
| family_name | text | object | The family name of the referee. | 0.00% | Balvay, Christophe, de Almeida Rêgo |
| given_name | text | object | The given name fo the referee. | 0.00% | Thomas, Henri, Gilberto |
| country_name | text | object | The name of the referee's home country. | 0.00% | France, Belgium, Brazil |
| confederation_id | text | object | The unique ID number for the confederation. References {confederation_id} in the {confederations} dataset. | 0.00% | CF-6, CF-4, CF-2 |
| confederation_name | text | object | The name of the confederation. | 0.00% | Union of European Football Associations, South American Football Confederation, Confederation of African Football |
| confederation_code | text | object | The abbreviation for the confederation. | 0.00% | UEFA, CONMEBOL, CAF |

## referees.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| referee_id | text | object | The unique ID number for the referee. Has the format {R-####}, where the number is a counter that is assigned with the data sorted by the year of the referee's first appearance, then by the referee's family name, and then by the referee's given name. | 0.00% | R-001, R-002, R-003 |
| family_name | text | object | The family name of the referee. | 0.00% | Abdel-Fatah, Abidoye, Adair |
| given_name | text | object | The given name of the referee. | 0.00% | Essam, Bola Elizabeth, John |
| female | boolean | int64 | Whether the referee is female. Coded {1} if the referee is female and {0} if the referee is male. | 0.00% | 0, 1 |
| country_name | text | object | The name of the referee's home country. | 0.00% | Egypt, Nigeria, Northern Ireland |
| confederation_id | text | object | The unique ID number for the confederation. References {confederation_id} in the {confederations} dataset. | 0.00% | CF-2, CF-6, CF-3 |
| confederation_name | text | object | The name of the confederation. | 0.00% | Confederation of African Football, Union of European Football Associations, Confederation of North, Central American and Caribbean Association Football |
| confederation_code | text | object | The abbreviation for the confederation. | 0.00% | CAF, UEFA, CONCACAF |
| referee_wikipedia_link | text | object | The Wikipedia link for the referee. | 0.00% | https://en.wikipedia.org/wiki/Essam_Abd_El_Fatah, not available, https://en.wikipedia.org/wiki/Jana_Ad%C3%A1mkov%C3%A1 |

## squads.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-03, T-06, T-07 |
| team_name | text | object | The name of the team of the player. | 0.00% | Argentina, Belgium, Bolivia |
| team_code | text | object | The 3-letter code for the team. | 0.00% | ARG, BEL, BOL |
| player_id | text | object | The unique ID number for the player. References {player_id} in the {players} dataset. | 0.00% | P-69244, P-23160, P-99230 |
| family_name | text | object | The family name of the player. | 0.00% | Bossio, Botasso, Cherro |
| given_name | text | object | The given name of the player. | 0.00% | Ángel, Juan, Roberto |
| shirt_number | integer | int64 | The shirt number of the player. | 0.00% | 0, 1, 2 |
| position_name | enum | object | The position of the player. The possible values are: {goal keeper}, {defender}, {midfielder}, {forward}. | 0.00% | goal keeper, forward, defender |
| position_code | enum | object | The code for the position of the player. The possible values are: {GK}, {DF}, {MF}, {FW}. | 0.00% | GK, FW, DF |

## stadiums.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| stadium_id | text | object | The unique ID number for the stadium. Has the format {S-###}, where the number is a count that is assigned with the data sorted by country, then by city, then by the name of the stadium. | 0.00% | S-001, S-002, S-003 |
| stadium_name | text | object | The name of the stadium. | 0.00% | Estadio José Amalfitani, Estadio Monumental, Estadio Chateau Carreras |
| city_name | text | object | The city in which the match was played. | 0.00% | Buenos Aires, Córdoba, Mar del Plata |
| country_name | text | object | The name of the country in which the stadium is located. | 0.00% | Argentina, Brazil, Canada |
| stadium_capacity | integer | int64 | The approximate capacity of the stadium. | 0.00% | 49000, 75000, 47000 |
| stadium_wikipedia_link | text | object | The Wikipedia link for the stadium. | 0.00% | https://en.wikipedia.org/wiki/José_Amalfitani_Stadium, https://en.wikipedia.org/wiki/Estadio_Monumental_Antonio_Vespucio_Liberti, https://en.wikipedia.org/wiki/Estadio_Mario_Alberto_Kempes |
| city_wikipedia_link | text | object | The Wikipedia link for the city in which the match was played. | 0.00% | https://en.wikipedia.org/wiki/Buenos_Aires, https://en.wikipedia.org/wiki/Córdoba,_Argentina, https://en.wikipedia.org/wiki/Mar_del_Plata |

## substitutions.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| substitution_id | text | object | The unique ID number for the substitution. Has the format {S-####}, where the number is a counter that is assigned with the data sorted by the match ID, then the minute of the substitution, then whether the player is going off. | 0.00% | S-0001, S-0002, S-0003 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1970, WC-1974, WC-1978 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1970 FIFA Men's World Cup, 1974 FIFA Men's World Cup, 1978 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match in which the substitution occurred. References {match_id} in the {matches} dataset. | 0.00% | M-1970-01, M-1970-02, M-1970-03 |
| match_name | text | object | The name of the match in which the substitution occurred. | 0.00% | Mexico vs Soviet Union, Uruguay vs Israel, England vs Romania |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1970-05-31, 1970-06-02, 1970-06-03 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, quarter-finals, semi-finals |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 2, Group 3 |
| team_id | text | object | The unique ID number for the team of the player who was substituted. References {team_id} in the {teams} dataset. | 0.00% | T-72, T-46, T-84 |
| team_name | text | object | The name of the team of the player who was substituted. | 0.00% | Soviet Union, Mexico, Uruguay |
| team_code | text | object | The 3-letter code for the team of the player who was substituted. | 0.00% | SUN, MEX, URY |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 0, 1 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 1, 0 |
| player_id | text | object | The unique ID number for the player who was substituted. References {player_id} in the {players} dataset. | 0.00% | P-60181, P-59828, P-43733 |
| family_name | text | object | The family name of the player who was substituted. | 0.00% | Serebryanikov, Puzach, Nodia |
| given_name | text | object | The given name of the player who was substituted. | 0.00% | Viktor, Anatoliy, Givi |
| shirt_number | integer | int64 | The shirt number of the player who was substituted. | 0.00% | 15, 20, 19 |
| minute_label | text | object | The minute of the match in which the substitution occurred in the format {#'} or {#'+#'}. | 0.00% | 46', 66', 67' |
| minute_regulation | integer | int64 | The minute of regulation time in which the substitution occurred. | 0.00% | 46, 66, 67 |
| minute_stoppage | integer | int64 | The minute of stoppage time in which the substitution occurred. Coded {0} if the substitution did not occur during stoppage time. | 0.00% | 0, 1, 3 |
| match_period | enum | object | The period of the match in which the substitution occurred. The possible values are: {first half}, {first half, stoppage time}, {second half}, {second half, stoppage time}, {extra time, first half}, {extra time, first half, stoppage time}, {extra time, second half}, {extra time, second half, stoppage time}, {after extra time}. | 0.00% | second half, first half, extra time, first half |
| going_off | boolean | int64 | Whether the player was going off the field. Coded {1} if the player was going off and {0} otherwise. | 0.00% | 1, 0 |
| coming_on | boolean | int64 | Whether the player was coming on the field. Coded {1} if the player was coming on and {0} otherwise. | 0.00% | 0, 1 |

## team_appearances.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| match_id | text | object | The unique ID number for the match. References {match_id} in the {matches} dataset. | 0.00% | M-1930-01, M-1930-02, M-1930-03 |
| match_name | text | object | The name of the match. | 0.00% | France vs Mexico, United States vs Belgium, Yugoslavia vs Brazil |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_name | text | object | The name of the group. | 0.00% | Group 1, Group 4, Group 2 |
| group_stage | boolean | int64 | Whether the match is a group stage match. Coded {1} if the match is a group stage match and {0} otherwise. | 0.00% | 1, 0 |
| knockout_stage | boolean | int64 | Whether the match is a knockout stage match. Coded {1} if the match is a knockout stage match and {0} otherwise. | 0.00% | 0, 1 |
| replayed | boolean | int64 | Whether the match was replayed. Coded {1} if the match was replayed and {0} otherwise. | 0.00% | 0, 1 |
| replay | boolean | int64 | Whether the match was a replay. Coded {1} if the match was a replay and {0} otherwise. | 0.00% | 0, 1 |
| match_date | date | object | The date of the match in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-14, 1930-07-15 |
| match_time | integer | object | The time of the match in the format {HH:MM}. | 0.00% | 15:00, 12:45, 14:50 |
| stadium_id | text | object | The unique ID number for the stadium. References {stadium_id} in the {stadiums} dataset. | 0.00% | S-240, S-239, S-238 |
| stadium_name | text | object | The name of the stadium. | 0.00% | Estadio Pocitos, Estadio Gran Parque Central, Estadio Centenario |
| city_name | text | object | The city in which the match was played. | 0.00% | Montevideo, Turin, Trieste |
| country_name | text | object | The name of the country in which the match was played. | 0.00% | Uruguay, Italy, France |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-30, T-46, T-83 |
| team_name | text | object | The name of the team. | 0.00% | France, Mexico, United States |
| team_code | text | object | The 3-letter code for the team. | 0.00% | FRA, MEX, USA |
| opponent_id | text | object | The unique ID number for the team's opponent. References {team_id} in the {teams} dataset. | 0.00% | T-46, T-30, T-06 |
| opponent_name | text | object | The name of the team's opponent. | 0.00% | Mexico, France, Belgium |
| opponent_code | text | object | The 3-letter code for the team's opponent. | 0.00% | MEX, FRA, BEL |
| home_team | boolean | int64 | Whether the team was the home team. Coded {1} if the team was the home team and {0} otherwise. | 0.00% | 1, 0 |
| away_team | boolean | int64 | Whether the team was the away team. Coded {1} if the team was the away team and {0} otherwise. | 0.00% | 0, 1 |
| goals_for | integer | int64 | The number of goals scored by the team. | 0.00% | 4, 1, 3 |
| goals_against | integer | int64 | The number of goals scored against the team. | 0.00% | 1, 4, 0 |
| goal_differential | integer | int64 | The team's goal differential. | 0.00% | 3, -3, 1 |
| extra_time | boolean | int64 | Whether the match went to extra time. Coded {1} if the match went to extra time and {0} otherwise. | 0.00% | 0, 1 |
| penalty_shootout | boolean | int64 | Whether the match ended in a penalty shootout. Coded {1} if the match ended in a penalty shootout and {0} otherwise. | 0.00% | 0, 1 |
| penalties_for | integer | int64 | The number of penalties scored by the opponent, if the match ended in a penalty shootout. Coded {0} if there was not a shootout. | 0.00% | 0, 5, 4 |
| penalties_against | integer | int64 | The number of penalties scored by the team, if the match ended in a penalty shootout. Coded {0} if there was not a shootout. | 0.00% | 0, 4, 5 |
| result | enum | object | The result of the match. The possible values are: {home team win}, {away team win}, {draw}, {replayed}. | 0.00% | win, lose, draw |
| win | boolean | int64 | Whether the team won the match. Coded {1} if the team won the match and {0} otherwise. | 0.00% | 1, 0 |
| lose | boolean | int64 | Whether the team lost the match. Coded {1} if the team lost the match and {0} otherwise. | 0.00% | 0, 1 |
| draw | boolean | int64 | Whether the match ended in a draw. Coded {1} of the match ended in a draw and {0} otherwise. | 0.00% | 0, 1 |

## teams.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| team_id | text | object | The unique ID number for the team. Has the format {T-##}, where the number is a counter that is assigned with the data sorted by the year of the team's first tournament and then by the team's name. | 0.00% | T-01, T-02, T-03 |
| team_name | text | object | The name of the team. | 0.00% | Algeria, Angola, Argentina |
| team_code | text | object | The 3-letter code for the team. | 0.00% | DZA, AGO, ARG |
| mens_team | boolean | int64 | Whether the country's men's team has qualified for a tournament. | 0.00% | 1, 0 |
| womens_team | boolean | int64 | Whether the country's women's team has qualified for a tournament. | 0.00% | 0, 1 |
| federation_name | text | object | The name of the team's federation. | 0.00% | Algerian Football Federation, Angolan Football Federation, Argentine Football Association |
| region_name | text | object | The name of the region that the country is located in. | 0.00% | Africa, South America, Oceania |
| confederation_id | text | object | The unique ID number for the confederation. References {confederation_id} in the {confederations} dataset. | 0.00% | CF-2, CF-4, CF-1 |
| confederation_name | text | object | The name of the confederation. | 0.00% | Confederation of African Football, South American Football Confederation, Asian Football Confederation |
| confederation_code | text | object | The abbreviation for the confederation. | 0.00% | CAF, CONMEBOL, AFC |
| mens_team_wikipedia_link | text | object | The Wikipedia link for country's men's team. Coded {not applicable} if the country's men's team has not qualified for a tournament. | 0.00% | https://en.wikipedia.org/wiki/Algeria_national_football_team, https://en.wikipedia.org/wiki/Angola_national_football_team, https://en.wikipedia.org/wiki/Argentina_national_football_team |
| womens_team_wikipedia_link | text | object | The Wikipedia link for country's women's team. Coded {not applicable} if the country's women's team has not qualified for a tournament. | 0.00% | not applicable, https://en.wikipedia.org/wiki/Argentina_women's_national_football_team, https://en.wikipedia.org/wiki/Australia_women's_national_soccer_team |
| federation_wikipedia_link | text | object | The Wikipedia link of the team's federation. | 0.00% | https://en.wikipedia.org/wiki/Algerian_Football_Federation, https://en.wikipedia.org/wiki/Angolan_Football_Federation, https://en.wikipedia.org/wiki/Argentine_Football_Association |

## tournament_stages.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| stage_number | integer | int64 | The number of the stage. | 0.00% | 1, 2, 3 |
| stage_name | enum | object | The stage of the tournament in which the match occurred. The possible values are: {first round}, {second round}, {group stage}, {round of sixteen}, {quarter-finals}, {semi-finals}, {third place match}, {final}. Note that not all values are applicable to all tournaments. | 0.00% | group stage, semi-finals, final |
| group_stage | boolean | int64 | Whether the match is a group stage match. Coded {1} if the match is a group stage match and {0} otherwise. | 0.00% | 1, 0 |
| knockout_stage | boolean | int64 | Whether there was a knockout stage. Coded {1} if there was a knockout stage and {0} otherwise. | 0.00% | 0, 1 |
| unbalanced_groups | boolean | int64 | Whether there were unbalanced groups. Coded {1} if there were unbalanced groups and {0} otherwise. | 0.00% | 1, 0 |
| start_date | date | object | The start date of the stage in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1930-07-26, 1930-07-30 |
| end_date | date | object | The end date of the stage in the format {YYYY-MM-DD}. | 0.00% | 1930-07-22, 1930-07-27, 1930-07-30 |
| count_matches | integer | int64 | The number of matches in the stage. | 0.00% | 15, 2, 1 |
| count_teams | integer | int64 | The number of teams that participated in the stage. | 0.00% | 13, 4, 2 |
| count_scheduled | integer | int64 | The number of games that were scheduled in the stage. | 0.00% | 15, 2, 1 |
| count_replays | integer | int64 | The number of replays in the stage. | 0.00% | 0, 1, 2 |
| count_playoffs | integer | int64 | The number of playoff games in the stage. | 0.00% | 0, 2, 3 |
| count_walkovers | integer | int64 | The number of walkovers in the stage. | 0.00% | 0, 1 |

## tournament_standings.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. References {tournament_id} in the {tournaments} dataset. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| position | integer | int64 | The place of the team in the final standings. | 0.00% | 1, 2, 3 |
| team_id | text | object | The unique ID number for the team. References {team_id} in the {teams} dataset. | 0.00% | T-84, T-03, T-83 |
| team_name | text | object | The name of the team. | 0.00% | Uruguay, Argentina, United States |
| team_code | text | object | The 3-letter code for the team. | 0.00% | URY, ARG, USA |

## tournaments.csv

| Column name | Codebook type | Inferred dtype | Description | Missing values | Example values |
| --- | --- | --- | --- | --- | --- |
| key_id | integer | int64 | The unique ID number for the observation. | 0.00% | 1, 2, 3 |
| tournament_id | text | object | The unique ID number for the tournament. Has the format {WC-####}, where the number is the year of the tournament. | 0.00% | WC-1930, WC-1934, WC-1938 |
| tournament_name | text | object | The name of the tournament. | 0.00% | 1930 FIFA Men's World Cup, 1934 FIFA Men's World Cup, 1938 FIFA Men's World Cup |
| year | integer | int64 | The year of the tournament. | 0.00% | 1930, 1934, 1938 |
| start_date | date | object | The start date of the tournament in the format {YYYY-MM-DD}. | 0.00% | 1930-07-13, 1934-05-27, 1938-06-04 |
| end_date | date | object | The end date of the tournament in the format {YYYY-MM-DD}. | 0.00% | 1930-07-30, 1934-06-10, 1938-06-19 |
| host_country | text | object | The unique ID number for the country that hosted the tournament. References {team_id} in the {teams} dataset. | 0.00% | Uruguay, Italy, France |
| winner | text | object | The name of the team that won the tournament. | 0.00% | Uruguay, Italy, West Germany |
| host_won | boolean | int64 | Whether one of the host countries won the tournament. Coded {1} if one of the host countries won and {0} otherwise. | 0.00% | 1, 0 |
| count_teams | integer | int64 | The number of teams that participated in the tournament. | 0.00% | 13, 16, 15 |
| group_stage | boolean | int64 | Whether the match is a group stage match. Coded {1} if the match is a group stage match and {0} otherwise. | 0.00% | 1, 0 |
| second_group_stage | boolean | int64 | Whether there was a second group stage. Coded {1} if there was a second group stage and {0} otherwise. | 0.00% | 0, 1 |
| final_round | boolean | int64 | Whether there was a final round. Coded {1} if there was a final round and {0} otherwise. | 0.00% | 0, 1 |
| round_of_16 | boolean | int64 | Whether there was a round of 16 stage. Coded {1} if there was a round of 16 stage and {0} otherwise. | 0.00% | 0, 1 |
| quarter_finals | boolean | int64 | Whether there was a quarter-finals stage. Coded {1} if there was a quarter-finals stage and {0} otherwise. | 0.00% | 0, 1 |
| semi_finals | boolean | int64 | Whether there was a semi-finals stage. Coded {1} if there was a semi-finals stage and {0} otherwise. | 0.00% | 1, 0 |
| third_place_match | boolean | int64 | Whether there was a third-place match. Coded {1} if there was a third-place match and {0} otherwise. | 0.00% | 0, 1 |
| final | boolean | int64 | Whether there was a final match. Coded {1} if there was a final match and {0} otherwise. | 0.00% | 1, 0 |
