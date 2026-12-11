WITH transitions AS (
    SELECT ticket, status,
           lag(status) OVER (PARTITION BY ticket ORDER BY seq) AS previous,
           row_number() OVER (PARTITION BY ticket ORDER BY seq DESC) AS latest
    FROM events
)
SELECT ticket,
       sum(CASE WHEN status = 'closed' AND previous IS NOT 'closed' THEN 1 ELSE 0 END) AS closures,
       sum(CASE WHEN status = 'open' AND previous = 'closed' THEN 1 ELSE 0 END) AS reopens,
       max(CASE WHEN latest = 1 THEN status END) AS current_status
FROM transitions
GROUP BY ticket
ORDER BY reopens DESC, ticket
