-- =====================================================
-- LEAGUE-LEVEL ANALYSIS
-- =====================================================

-- 1. League Standings Overview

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


-- 2. Dominant Teams by Season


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
),

ranked_teams AS (
    SELECT
        season,
        club_name,
        ROUND((wins * 100.0) / matches_played, 2) AS win_percentage,
        RANK() OVER (
            PARTITION BY season
            ORDER BY (wins * 100.0) / matches_played DESC
        ) AS win_rank
    FROM team_results
)

SELECT
    season,
    club_name,
    win_percentage
FROM ranked_teams
WHERE win_rank = 1
ORDER BY season;


-- 3. Best Offensive Teams



SELECT
    g.season,
    c.name AS club_name,
    ROUND(SUM(cg.own_goals) * 1.0 / COUNT(DISTINCT g.game_id), 2) AS goals_per_match
FROM games g
JOIN club_games cg
    ON g.game_id = cg.game_id
JOIN clubs c
    ON c.club_id = cg.club_id
GROUP BY g.season, c.name
ORDER BY goals_per_match DESC
LIMIT 10;


-- 4. Competitive Balance Index

WITH season_points AS (
    SELECT
        g.season,
        c.name AS club_name,
        SUM(CASE WHEN (cg.own_goals > cg.opponent_goals) THEN 3
                WHEN (cg.own_goals = cg.opponent_goals) THEN 1
                ELSE 0
        END) AS points
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
    JOIN clubs c
        ON c.club_id = cg.club_id
    GROUP BY g.season, c.name
)

SELECT
    season,
    ROUND(STDEV(points), 2) AS points_stddev
FROM season_points
GROUP BY season
ORDER BY points_stddev
LIMIT 20;



-- 5. Comeback Kings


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


-- 6. Home Away League Performance


WITH home_away_stats AS (
    SELECT
        g.season,
        cg.hosting,
        c.name AS club_name,
        COUNT(*) AS matches_played,
        SUM(CASE WHEN cg.own_goals > cg.opponent_goals THEN 1 ELSE 0 END) AS wins
    FROM games g
    JOIN club_games cg
        ON g.game_id = cg.game_id
    JOIN clubs c
        ON c.club_id = cg.club_id
    GROUP BY g.season, cg.hosting, c.name
)

SELECT
    season,
    club_name,
    hosting,
    ROUND((wins * 100.0) / matches_played, 2) AS win_percentage
FROM home_away_stats
ORDER BY season, club_name, hosting;


-- 7. Toughest League Season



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



-- 8. Momentum Shift Analysis


WITH goals AS (
    SELECT
        g.game_id,
        g.season,
        g.home_club_id,
        g.away_club_id,
        ge.club_id,
        ge.minute,
        ROW_NUMBER() OVER (PARTITION BY g.game_id ORDER BY ge.minute, ge.game_event_id) AS goal_order
    FROM games g
    JOIN game_events ge
        ON g.game_id = ge.game_id
    WHERE ge.type = 'Goals'
),

first_goal AS (
    SELECT
        game_id,
        club_id AS scoring_team,
        CASE
            WHEN club_id = home_club_id THEN away_club_id
            ELSE home_club_id
        END AS conceding_team,
        minute AS first_goal_minute
    FROM goals
    WHERE goal_order = 1
),

responses AS (
    SELECT
        fg.game_id,
        fg.scoring_team,
        fg.conceding_team,
        fg.first_goal_minute,
        MIN(g.minute) AS equalizer_minute
    FROM first_goal fg
    JOIN goals g
        ON g.game_id = fg.game_id
        AND g.club_id = fg.conceding_team
        AND g.minute > fg.first_goal_minute
    GROUP BY fg.game_id, fg.scoring_team, fg.conceding_team, fg.first_goal_minute
),

match_outcomes AS (
    SELECT
        g.game_id,
        g.home_club_id,
        g.away_club_id,
        CASE
            WHEN g.home_club_goals > g.away_club_goals THEN g.home_club_id
            WHEN g.away_club_goals > g.home_club_goals THEN g.away_club_id
        END AS winner
    FROM games g
),

team_resilience AS (
    SELECT
        c.club_id,
        c.name AS club_name,
        COUNT(DISTINCT fg.game_id) AS times_conceded_first,
        COUNT(DISTINCT r.game_id) AS times_equalized,
        ROUND(AVG(r.equalizer_minute - r.first_goal_minute), 2) AS avg_response_time,
        SUM(CASE WHEN mo.winner = fg.conceding_team THEN 1 ELSE 0 END) AS wins_after_conceding
    FROM first_goal fg
    JOIN clubs c
        ON fg.conceding_team = c.club_id
    LEFT JOIN responses r
        ON fg.game_id = r.game_id
    LEFT JOIN match_outcomes mo
        ON fg.game_id = mo.game_id
    GROUP BY c.club_id, c.name
)

SELECT
    club_name,
    times_conceded_first,
    times_equalized,
    ROUND(times_equalized * 100.0 / NULLIF(times_conceded_first, 0), 2) AS comeback_rate,
    avg_response_time,
    wins_after_conceding
FROM team_resilience
ORDER BY comeback_rate DESC, wins_after_conceding DESC
LIMIT 20;



