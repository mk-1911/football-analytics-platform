-- Most Dominant Team by Season

WITH team_results AS (
    SELECT
        g.season,
        c.name AS club_name,
        COUNT(*) AS matches_played,
        SUM(CASE WHEN (cg.own_goals > cg.opponent_goals) THEN 1 ELSE 0 END) AS wins
    FROM games g
    JOIN club_games cg
        ON cg.game_id = g.game_id
    JOIN clubs c
        ON c.club_id = cg.club_id
    GROUP BY g.season, c.name
)

SELECT
    season,
    club_name,
    ROUND((wins * 100.0) / matches_played, 2) AS win_percentage
FROM team_results
ORDER BY season, win_percentage DESC;