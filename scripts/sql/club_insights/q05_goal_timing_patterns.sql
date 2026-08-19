-- Goal Timing Patterns

WITH clutch_goals AS (
	SELECT
		c.club_id,
		c.name AS club_name,
		g.season,
		COUNT(*) AS clutch_goals,
		ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT cg.game_id), 2) AS clutch_goals_per_match,
		SUM(CASE WHEN ge.minute BETWEEN 75 AND 80 THEN 1 ELSE 0 END) AS goals_75_80,
		SUM(CASE WHEN ge.minute BETWEEN 81 AND 85 THEN 1 ELSE 0 END) AS goals_81_85,
		SUM(CASE WHEN ge.minute >= 86 THEN 1 ELSE 0 END) AS goals_86_plus,
		COUNT(*) AS total_clutch_goals
	FROM clubs c
	JOIN club_games cg
	ON c.club_id = cg.club_id
	JOIN game_events ge
	ON ge.game_id = cg.game_id
	JOIN games g
	ON g.game_id = ge.game_id
	WHERE ge.type = 'Goals'
	AND ge.minute >= 75
	GROUP BY c.club_id, c.name, g.season
),

club_avg AS (
	SELECT
		club_id,
		club_name,
		ROUND(AVG(clutch_goals_per_match), 3) AS avg_clutch_goals_per_match,
		SUM(clutch_goals) AS total_clutch_goals,
		SUM(goals_75_80) AS goals_75_80,
		SUM(goals_81_85) AS goals_81_85,
		SUM(goals_86_plus) AS goals_86_plus
	FROM clutch_goals
	GROUP BY club_id, club_name
),

ranked AS (
	SELECT
		club_name,
		total_clutch_goals
		avg_clutch_goals_per_match,
		goals_75_80,
		goals_81_85,
		goals_86_plus,
		RANK() OVER (ORDER BY avg_clutch_goals_per_match DESC) AS rank
	FROM club_avg
)

SELECT *
FROM ranked
WHERE rank <= 10
ORDER BY rank;
