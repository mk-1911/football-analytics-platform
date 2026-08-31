-- =====================================================
-- MATCH-LEVEL ANALYSIS
-- =====================================================

-- 1. Most Intense Matches


WITH match_goals AS (
    SELECT
        game_id,
        COUNT(*) AS total_goals
    FROM game_events
    WHERE type = 'Goals'
    GROUP BY game_id
)
SELECT
    mg.game_id,
    g.date,
    ht.name || " vs " || at.name AS home_away_team,
    mg.total_goals
FROM match_goals mg
JOIN games g
    ON mg.game_id = g.game_id
JOIN clubs ht
    ON g.home_club_id = ht.club_id
JOIN clubs at
    ON g.away_club_id = at.club_id
ORDER BY mg.total_goals DESC
LIMIT 10;


-- 2. Close Match Impact



WITH close_matches AS (
    SELECT
        g.game_id
    FROM games g
    JOIN club_games cg_home
        ON g.game_id = cg_home.game_id AND cg_home.hosting = 'Home'
    JOIN club_games cg_away
        ON g.game_id = cg_away.game_id AND cg_away.hosting = 'Away'
    WHERE ABS(cg_home.own_goals - cg_away.own_goals) = 1
)

SELECT
    p.name,
    SUM(a.goals + a.assists) AS contrib_in_close
FROM appearances a
JOIN players p
    ON a.player_id = p.player_id
JOIN close_matches cm
    ON cm.game_id = a.game_id
GROUP BY p.name
ORDER BY contrib_in_close DESC
LIMIT 10;


-- 3. Goal Timing Patterns



SELECT
    cg.club_id,
    c.name AS club_name,
    SUM(CASE WHEN ge.minute BETWEEN 0 AND 15 THEN 1 ELSE 0 END) AS goals_0_15,
    SUM(CASE WHEN ge.minute BETWEEN 16 AND 30 THEN 1 ELSE 0 END) AS goals_16_30,
    SUM(CASE WHEN ge.minute BETWEEN 31 AND 45 THEN 1 ELSE 0 END) AS goals_31_45,
    SUM(CASE WHEN ge.minute BETWEEN 46 AND 60 THEN 1 ELSE 0 END) AS goals_46_60,
    SUM(CASE WHEN ge.minute BETWEEN 61 AND 75 THEN 1 ELSE 0 END) AS goals_61_75,
    SUM(CASE WHEN ge.minute >= 76 THEN 1 ELSE 0 END) AS goals_76_plus
FROM game_events ge
JOIN club_games cg
    ON ge.club_id = cg.club_id
    AND ge.game_id = cg.game_id
JOIN clubs c
    ON cg.club_id = c.club_id
WHERE ge.type = 'Goals'
GROUP BY cg.club_id
LIMIT 10;


-- 4. Home Away Performance



WITH match_results AS (
    SELECT
        g.game_id,
        g.date,
        ht.name AS home_team,
        at.name AS away_team,
        g.home_club_goals,
        g.away_club_goals,
        CASE
            WHEN g.home_club_goals > g.away_club_goals THEN 3
            WHEN g.home_club_goals = g.away_club_goals THEN 1
            ELSE 0
        END AS home_points,
        CASE
            WHEN g.away_club_goals > g.home_club_goals THEN 3
            WHEN g.away_club_goals = g.home_club_goals THEN 1
            ELSE 0
        END AS away_points
    FROM games g
    JOIN clubs ht
        ON g.home_club_id = ht.club_id
    JOIN clubs at
        ON g.away_club_id = at.club_id
),

home_agg AS (
    SELECT
        home_team AS club,
        COUNT(*) AS matches_home,
        ROUND(AVG(home_points), 2) AS avg_points_home,
        ROUND(AVG(home_club_goals), 2) AS avg_scored_home,
        ROUND(AVG(away_club_goals), 2) AS avg_conceded_home
    FROM match_results
    GROUP BY home_team
),

away_agg AS (
    SELECT
        away_team AS club,
        COUNT(*) AS matches_away,
        ROUND(AVG(away_points), 2) AS avg_points_away,
        ROUND(AVG(away_club_goals), 2) AS avg_scored_away,
        ROUND(AVG(home_club_goals), 2) AS avg_conceded_away
    FROM match_results
    GROUP BY away_team
)

SELECT
    h.club,
    h.avg_points_home,
    a.avg_points_away,
    ROUND((h.avg_points_home - a.avg_points_away) /
          NULLIF(h.avg_points_home + a.avg_points_away, 0), 2) AS HAPI,
    h.avg_scored_home,
    h.avg_conceded_home,
    a.avg_scored_away,
    a.avg_conceded_away
FROM home_agg h
JOIN away_agg a
    ON h.club = a.club
ORDER BY HAPI DESC
LIMIT 20;


-- 5. Comeback Matches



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


-- 6. Defensive Efficiency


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