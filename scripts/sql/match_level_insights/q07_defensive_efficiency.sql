-- Defensive Efficiency = Minutes per Goal Conceded

WITH conceded AS (
    SELECT
        g.game_id,
        g.home_club_id,
        g.away_club_id,
        CASE WHEN ge.club_id = g.away_club_id THEN g.home_club_id END AS home_team,
        CASE WHEN ge.club_id = g.home_club_id THEN g.away_club_id END AS away_team,
        ge.minute
    FROM games g
    LEFT JOIN game_events ge
        ON ge.game_id = g.game_id
    WHERE ge.type = 'Goals'

),

team_conceded AS (
    SELECT
        game_id,
        home_team AS team_id,
        AVG(minute) AS avg_conceded_minute,
        COUNT(*) AS goals_conceded
    FROM conceded
    WHERE home_team IS NOT NULL
    GROUP BY game_id, home_team

    UNION ALL

    SELECT
        game_id,
        away_team AS team_id,
        AVG(minute) AS avg_conceded_minute,
        COUNT(*) AS goals_conceded
    FROM conceded
    WHERE away_team IS NOT NULL
    GROUP BY game_id, away_team

)

SELECT
    c.name AS team_name,
    SUM(tc.goals_conceded) AS total_goals_conceded,
    ROUND(AVG(tc.avg_conceded_minute) / 90.0, 3) AS defensive_efficiency
FROM team_conceded tc
JOIN clubs c
    ON c.club_id = tc.team_id
GROUP BY c.name
ORDER BY defensive_efficiency DESC
LIMIT 20;