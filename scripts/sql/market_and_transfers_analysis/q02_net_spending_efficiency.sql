-- Net Spending Efficiency

WITH spending AS (
	SELECT
		transfer_season AS season,
		to_club_id AS club_id,
		to_club_name AS club_name,
		SUM(transfer_fee) AS total_spent
	FROM transfers
	WHERE transfer_fee > 0
	GROUP BY transfer_season, to_club_id, to_club_name
),

income AS (
	SELECT
		transfer_season AS season,
		from_club_id AS club_id,
		from_club_name AS club_name,
		SUM(transfer_fee) AS total_earned
	FROM transfers
	WHERE transfer_fee > 0
	GROUP BY transfer_season, from_club_id, from_club_name
),

net_spending AS (
	SELECT
		COALESCE(s.season, i.season) AS season,
		COALESCE(s.club_id, i.club_id) AS club_id,
		COALESCE(s.club_name, i.club_name) AS club_name,
		COALESCE(s.total_spent, 0) AS total_spent,
		COALESCE(i.total_earned, 0) AS total_earned,
		COALESCE(s.total_spent, 0) - COALESCE(i.total_earned, 0) AS net_spend
	FROM spending s
	FULL OUTER JOIN income i
		ON s.club_id = i.club_id AND s.season = i.season
)

SELECT
	season,
	club_name,
	ROUND(total_spent / 1000000.0, 2) AS total_spent_millions,
	ROUND(total_earned / 1000000.0, 2) AS total_earned_millions,
	ROUND(net_spend / 1000000.0, 2) AS net_spend_millions
FROM net_spending
ORDER BY net_spend DESC
LIMIT 20;