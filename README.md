# Retail Sales Data Quality Pipeline on Azure

A portfolio project that turns messy retail sales and product CSVs into a report of revenue by product category. The report shows how much revenue can be assigned to a category and how much still needs a reliable product match.

## Where I am now

**Status:** Planning complete. First local run pending.

**Next session:** Create the two sample CSVs and write a Python script that reproduces the revenue totals below. Then use the verified totals to build the browser table. Update this section with what worked and the next action before ending each session.

## Siemens internship priorities

Use this project to practice building and debugging a small web feature. The first deliverable is a browser page where someone can see the category totals and filter the results. Use HTML, CSS, and JavaScript to keep the first version small.

- **Build the page.** Render the verified Python results in a readable table and add a category filter. Check it at desktop and narrow viewport widths.
- **Connect the data.** Once the table works, export the Python results as JSON and load them through a local web server. Use the browser Network and Console panels to trace the request. Check what the page shows with an empty result and with a failed request.
- **Practice the handoff.** Commit each working change in Git and keep the setup steps in this README so someone else can run it.

HTML, JavaScript, HTTP, and browser debugging are the starting priorities. If Siemens gives me a specific preparation topic or tool, put it in **Where I am now** and make it the next priority. If it does not fit this feature, practice it in a short separate exercise. Move on to SQL, Azure, and Power BI after I can demonstrate and explain the local web feature.

## Milestones

| Milestone | Done when |
| --- | --- |
| 1. Local baseline | Python and pandas join the sample files and return the expected totals below. |
| 2. Local web feature | The page loads category totals from the Python-generated JSON, filters them, and handles empty results and failed requests. |
| 3. Data quality rules | The pipeline handles duplicate sales, invalid quantities, and ambiguous product matches. A flagged-record CSV gives a reason for each issue. |
| 4. SQL reporting | The reporting model stores validated sales, unambiguous products, and run history. Results can be queried by run. |
| 5. Azure deployment | An Azure Function processes a batch when both files are in private Azure Blob Storage. It uses managed identity to access storage and Azure SQL. Reprocessing the same batch leaves the totals unchanged. |
| 6. Power BI and portfolio demo | A single report page shows revenue by category, uncategorized revenue, and flags by reason. A run selector supports the before-and-after demo. Add a screenshot and the result to this README. |

## First build session

- [ ] Create `sales.csv`, `products.csv`, and `pipeline.py` beside this README.
- [ ] Install pandas in the Python environment for this project.
- [ ] Read both files and normalize product IDs by trimming whitespace and converting to uppercase.
- [ ] Calculate each sale's revenue as quantity × unit price.
- [ ] Left join sales to products on `product_id` so every sale stays in the result.
- [ ] Fill missing categories with `Uncategorized` and sum revenue by category.
- [ ] Run `py pipeline.py` on Windows and check the totals below.

### Baseline sample data

`sales.csv`

```csv
sale_id,sale_date,product_id,quantity,unit_price
S001,2026-11-01,P101,2,12.50
S002,2026-11-01, p102 ,1,18.00
S003,2026-11-02,P103,3,4.00
S004,2026-11-02,P999,1,9.00
S005,2026-11-03,P101,1,12.50
```

`products.csv`

```csv
product_id,product_name,category
P101,Hand Soap,Personal Care
P102,Laundry Detergent,Household
P103,Dish Sponge,Household
```

| Category | Expected revenue |
| --- | ---: |
| Household | $30.00 |
| Personal Care | $37.50 |
| Uncategorized | $9.00 |
| **Total** | **$76.50** |

If the total is $67.50, check whether the join dropped the sale for `P999`. If Uncategorized is $27.00, check whether the script cleaned ` p102 ` before joining.

## Version 1 data quality rules

- Normalize IDs before comparing records.
- Keep one copy of an exact duplicate. Flag conflicting rows with the same sale ID and exclude those sales from revenue.
- Flag and exclude sales with missing, nonnumeric, or nonpositive quantities.
- Keep valid sales with unmatched or ambiguous product IDs in **Uncategorized** and flag the match issue. Each validated sale should appear once in the reporting data.

For each run, verify that **categorized revenue + uncategorized revenue = total validated sales revenue**. For the demo, run the same sales against a corrected product catalog. Confirm that revenue moves from Uncategorized to the correct category and total validated revenue stays the same.

Version 1 uses a private CSV for reviewing flagged records. A review interface and forecasting can come later.

## Progress log

After each session, log the date, the internship skill you practiced, what you verified, anything that blocked you, and the next task. Before starting a new task, name the skill it builds or the earlier milestone it unblocks.
