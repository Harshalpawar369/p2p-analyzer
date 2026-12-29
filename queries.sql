-- name: duplicate_invoices
SELECT vendor_id, invoice_no, amount, COUNT(*) AS times_entered,
       ROUND((COUNT(*) - 1) * amount, 2) AS extra_value
FROM invoices GROUP BY vendor_id, invoice_no, amount
HAVING COUNT(*) > 1 ORDER BY extra_value DESC;

-- name: amount_mismatches
SELECT DISTINCT i.invoice_no, i.vendor_id, p.po_id, p.amount AS po_amount,
       i.amount AS invoice_amount, ROUND(i.amount - p.amount, 2) AS difference
FROM invoices i JOIN purchase_orders p ON p.po_id = i.po_id
WHERE ABS(i.amount - p.amount) > 0.01 ORDER BY difference DESC;

-- name: department_summary
WITH one AS (SELECT po_id, MIN(invoice_id) AS invoice_id FROM invoices GROUP BY po_id)
SELECT p.department, COUNT(*) AS orders,
       ROUND(AVG(julianday(p.approved_date) - julianday(p.created_date)), 1) AS avg_approval_days,
       ROUND(100.0 * AVG(pay.paid_date > i.due_date), 1) AS late_payment_pct
FROM purchase_orders p
JOIN one ON one.po_id = p.po_id
JOIN invoices i ON i.invoice_id = one.invoice_id
JOIN payments pay ON pay.invoice_id = i.invoice_id
GROUP BY p.department ORDER BY avg_approval_days DESC;
