-- Comeback Matches

WITH goal_sequence AS (
    SELECT
        g.game_id,
        ge.minute,
        ge.club_id,
        g.home_club_id,
        g.away_club_id,
        CASE WHEN ge.club_id = g.home_club_id THEN 1 ELSE 0 END AS home_goal,
        CASE WHEN ge.club_id = g.away_club_id THEN 1 ELSE 0 END AS away_goal
    FROM game_events ge
    JOIN games g
        ON ge.game_id = g.game_id
    WHERE ge.type = 'Goals'
),

running_score AS (
    SELECT
        gs.game_id,
        gs.minute,
        SUM(gs.home_goal) OVER (PARTITION BY gs.game_id ORDER BY gs.minute) AS home_score,
        SUM(gs.away_goal) OVER (PARTITION BY gs.game_id ORDER BY gs.minute) AS away_score,
        gs.home_club_id,
        gs.away_club_id
    FROM goal_sequence gs
    GROUP BY gs.game_id, gs.minute, gs.home_club_id, gs.away_club_id
),

final_scores AS (
    SELECT
        rs.game_id,
        MAX(rs.home_score) AS final_home_goals,
        MAX(rs.away_score) AS final_away_goals,
        rs.home_club_id,
        rs.away_club_id,
        MAX(CASE WHEN rs.home_score < rs.away_score THEN 1 ELSE 0 END) AS home_trailed,
        MAX(CASE WHEN rs.away_score < rs.home_score THEN 1 ELSE 0 END) AS away_trailed
    FROM running_score rs
    GROUP BY rs.game_id, rs.home_club_id, rs.away_club_id
)

SELECT
    f.game_id,
    ht.name AS home_team,
    at.name AS away_team,
    f.final_home_goals,
    f.final_away_goals,
    CASE
        WHEN f.final_home_goals > f.final_away_goals AND f.home_trailed = 1 THEN 'Home Comeback'
        WHEN f.final_home_goals < f.final_away_goals AND f.away_trailed = 1 THEN 'Away Comeback'
    END AS comeback_type
FROM final_scores f
JOIN clubs ht
    ON ht.club_id = f.home_club_id
JOIN clubs at
    ON at.club_id = f.away_club_id
WHERE (f.final_home_goals > f.final_away_goals AND f.home_trailed = 1)
    OR (f.final_away_goals > f.final_home_goals AND f.away_trailed = 1)
ORDER BY f.game_id;