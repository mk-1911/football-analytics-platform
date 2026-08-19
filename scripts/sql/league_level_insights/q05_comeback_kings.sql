-- Comeback Kings

WITH goals AS (
    SELECT
        g.game_id,
        g.home_club_id,
        g.away_club_id,
        ge.minute,
        CASE WHEN ge.club_id = g.home_club_id THEN 1 ELSE 0 END AS home_goal,
        CASE WHEN ge.club_id = g.away_club_id THEN 1 ELSE 0 END AS away_goal
    FROM games g
    JOIN game_events ge
        ON g.game_id = ge.game_id
    WHERE ge.type = 'Goals'
),

score_progress AS (
    SELECT
        game_id,
        home_club_id,
        away_club_id,
        SUM(home_goal) OVER (PARTITION BY game_id ORDER BY minute
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS home_score,
        SUM(away_goal) OVER (PARTITION BY game_id ORDER BY minute
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS away_score,
        minute
    FROM goals
),

final_scores AS (
    SELECT
        game_id,
        home_club_id,
        away_club_id,
        MAX(home_score) AS final_home_goals,
        MAX(away_score) AS final_away_goals
    FROM score_progress
    GROUP BY game_id, home_club_id, away_club_id
),

comebacks AS (
    SELECT
        fs.game_id,
        CASE
            WHEN fs.final_home_goals > fs.final_away_goals
            AND EXISTS (
                SELECT 1
                FROM score_progress sp
                WHERE sp.game_id = fs.game_id
                  AND sp.away_score > sp.home_score
            )
            THEN fs.home_club_id

            WHEN fs.final_home_goals < fs.final_away_goals
            AND EXISTS (
                SELECT 1
                FROM score_progress sp
                WHERE sp.game_id = fs.game_id
                  AND sp.away_score < sp.home_score
            )
            THEN fs.away_club_id
        END AS comeback_team
    FROM final_scores fs
)

SELECT
    c.name AS team_name,
    COUNT(*) AS total_comebacks
FROM comebacks cb
JOIN clubs c
    ON cb.comeback_team = c.club_id
WHERE cb.comeback_team IS NOT NULL
GROUP BY c.name
ORDER BY total_comebacks DESC
LIMIT 10;