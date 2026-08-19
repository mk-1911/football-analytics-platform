-- Impact on Close Matches

WITH tight_games AS (
	SELECT
		game_id
	FROM games
	WHERE ABS(home_club_goals - away_club_goals) <= 1
),

player_impact AS (
	SELECT
		a.player_id,
		SUM(a.goals + a.assists) AS tight_contrib,
		SUM(a.minutes_played) AS tight_minutes
	FROM appearances a
	JOIN tight_games g
	ON a.game_id = g.game_id
	GROUP BY a.player_id
)

SELECT
	p.name,
	tight_contrib,
	tight_minutes,
	ROUND(tight_contrib * 90.0 / NULLIF(tight_minutes,0),2) AS contrib_per_90
FROM player_impact pi
JOIN players p
ON p.player_id = pi.player_id
ORDER BY contrib_per_90 DESC
LIMIT 20;