-- Toughest League Season

WITH results AS (
    SELECT
        g.season,
        ABS(cg.own_goals - cg.opponent_goals) AS goal_margin
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
    GROUP BY season
)

SELECT
    season,
    ROUND(AVG(goal_margin), 2) AS avg_goal_margin
FROM results
GROUP BY season
ORDER BY avg_goal_margin;