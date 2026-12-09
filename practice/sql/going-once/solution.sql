WITH ranked_tx AS (
    SELECT
        product_id,
        user_id,
        total_amount,
        COUNT(*) OVER (PARTITION BY product_id) AS bid_count,
        ROW_NUMBER() OVER (
            PARTITION BY product_id
            ORDER BY total_amount DESC, transaction_id ASC
        ) AS rn
    FROM transactions
)
SELECT
    p.product_id,
    p.product_name,
    COALESCE(r.bid_count, 0) AS bid_count,
    r.total_amount AS highest_bid,
    r.user_id AS winner
FROM products AS p
LEFT JOIN ranked_tx AS r
    ON p.product_id = r.product_id
   AND r.rn = 1
WHERE p.in_stock = TRUE
ORDER BY p.product_id ASC;
