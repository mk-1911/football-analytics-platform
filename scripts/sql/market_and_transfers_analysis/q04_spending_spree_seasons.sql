-- Top Spending Spree Seasons

WITH club_spending AS (
	SELECT
		to_club_name AS club_name,
		transfer_season AS season,
		ROUND(SUM(COALESCE(transfer_fee,0)) / 1000000.0,2) AS total_spent_in_millions
	FROM transfers
	WHERE transfer_fee IS NOT NULL AND transfer_fee > 0
	GROUP BY to_club_name, transfer_season
)

SELECT
	club_name,
	season,
	total_spent_in_millions
FROM club_spending
WHERE total_spent_in_millions > 0
ORDER BY season DESC, total_spent_in_millions DESC
LIMIT 20;