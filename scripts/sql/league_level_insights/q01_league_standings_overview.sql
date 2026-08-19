-- League Standings Overview

SELECT
    g.season,
    c.name AS club_name,
    COUNT(DISTINCT g.game_id) AS matches_played,
    SUM(CASE
            WHEN (cg.own_goals > cg.opponent_goals AND cg.hosting = 'Home')
        OR (cg.own_goals > cg.opponent_goals AND cg.hosting = 'Away') THEN 3
            WHEN cg.own_goals  = cg.opponent_goals THEN 1
            ELSE 0 END) AS points,
    SUM(cg.own_goals) AS goals_scored,
    SUM(cg.opponent_goals) AS goals_conceded,
    SUM(cg.own_goals) - SUM(cg.opponent_goals) AS goal_difference
FROM games g
JOIN club_games cg
    ON g.game_id = cg.game_id
JOIN clubs c
    ON cg.club_id = c.club_id
GROUP BY g.season, c.name
ORDER BY g.season, points DESC, goal_difference DESC;
