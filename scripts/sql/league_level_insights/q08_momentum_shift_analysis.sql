-- Momentum Shifts Analysis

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