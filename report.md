# Procure-to-Pay Process Review
*Simulated data for a fictional company. Purchase orders dated 2025.*

## Business question
Why are suppliers paid late, and where could money be lost?

## Scope and method
5,000 purchase orders, 5,109 invoice entries and 5,109 payments, analysed with SQL and Excel.
A duplicate means the same vendor, invoice number and amount. A late payment is one made after the due date (duplicate copies excluded). A mismatch is an invoice amount that differs from the PO.

## Findings
| Area | Result |
|---|---|
| Duplicate invoice entries | 109, worth INR 1.10 crore, each with a payment |
| Invoices not matching the PO | 213, net INR 23.9 lakh above PO value |
| Late payment rate overall | 13.6% |
| Operations: approval time / late rate | 9.7 days / 27.0% |
| Other departments: approval time / late rate | about 3 days / 9.6% to 12.0% |

Operations has both the slowest approvals and the most late payments. This is an association; it does not by itself prove that slow approval causes lateness.

## Recommendations
1. **Block duplicates at entry.** Check vendor, invoice number and amount before saving. Review the 109 flagged cases and seek recovery where confirmed. Measure: duplicate entries per month, target zero.
2. **Match each invoice to its PO before payment.** Hold differences for review; the business should set any tolerance. Measure: unresolved mismatches.
3. **Set a 3-day approval limit in Operations,** with a backup approver and reminders. Pilot for one month. Measure: approval days and late rate.

## Risks and next steps
Extra checks can add delay, so automate them and review only exceptions. Before acting on a real company's data: confirm the process with the teams, check goods receipts (three-way match), and check whether flagged duplicates were already reversed.
