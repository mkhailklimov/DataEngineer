# From sandbox tables to scheduled marts for sales, discounts and payments

**Client:** Commercial business with primary, secondary and online sales (via Ventra IT)  
**Sector:** Sales and distribution  
**My role:** BI Developer, 2023 to 2024

Moved management reporting from hand-run sandbox tables to Airflow-scheduled marts, with dashboards that also watch the pipelines and payments.

![Data architecture](../diagrams/ventra-etl.svg)

## How the data moves

1. Sales, e-commerce, discount and payment data come in from the operational systems.
2. Ideas are tested as sandbox tables. Proven ones move to Airflow DAGs that load facts and dimensions on schedule and log every run.
3. Business views shape the model for each business unit.
4. Marts for sales and discounts, e-commerce, payments and ETL health sit on top of the views and the run log.
5. Power BI dashboards and the promo model serve management.

## Context

Top management needed regular reporting on primary and secondary sales, e-commerce and the discounts the company gave. Analysts built tables by hand in a sandbox to test ideas.

## Problem

Reports depended on tables someone had to refresh by hand, so numbers could be stale without anyone noticing. There was no view of whether loads had run, and payments needed their own control alongside sales.

## What I built

- Ran in-depth interviews with business units and turned them into functional requirements and technical specifications for marts and dashboards.
- Designed the analytical layer: fact and dimension tables, plus views for each business unit.
- Tested hypotheses in the sandbox, then moved the proven tables to scheduled refresh in Airflow.
- Separated dev and prod environments and tuned their configuration and performance.
- Built three core Power BI dashboards: sales and discounts, ETL monitoring, and payment tracking.
- Built correlation models between sales and discount depth to pick the most effective promo strategy.

## Stack

Apache Airflow, SQL, Fact and dimension model, Power BI, DAX

## Outcome

- Three core dashboards in production: sales and discounts, ETL monitoring, payment tracking.
- Marts refreshed on a schedule in Airflow instead of by hand.
- Pipeline health visible to the team through the ETL monitoring dashboard.
- Promo strategy chosen on evidence from the sales and discount-depth models.

[Back to the portfolio](../README.md)
