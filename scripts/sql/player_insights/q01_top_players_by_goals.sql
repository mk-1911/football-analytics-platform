-- Top Performing players by Goal Contribution per 90 minutes

SELECT
	p.player_id,
	p.name,
	SUM(a.goals + a.assists) * 90 / SUM(minutes_played) AS contributions_per_90
FROM appearances a
JOIN players p
ON p.player_id = a.player_id
WHERE a.minutes_played > 0
GROUP BY p.player_id, p.full_name
ORDER BY contributions_per_90 DESC
LIMIT 10;