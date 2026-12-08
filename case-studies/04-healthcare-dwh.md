# One sales DataMart for an international healthcare company

**Client:** International healthcare company (via Evrone; client confidential)  
**Sector:** Healthcare  
**My role:** Data Analytics Team Lead, data architecture owner, 2025 to now

Merged two SQL databases, CRM and ERP into one masked DataMart, retired the legacy schema and put AI on top of the dashboards management uses every day.

![Data architecture](../diagrams/healthcare-dwh.svg)

## How the data moves

1. Two SQL databases, CRM and ERP feed the integration flows, and legacy structures are migrated out.
2. Personal data is masked before it reaches the new, simpler database.
3. A unified model feeds one Sales DataMart with direct and indirect sales.
4. AI mode answers questions over the mart, and prescriptive models find the best sales routes.
5. Reporting views feed the top-5 Tableau dashboards for top management.

## Context

Sales data for an international healthcare business sat in two SQL databases, a CRM and an ERP. Direct and indirect sales were counted in different places, and the warehouse still carried legacy structures.

## Problem

Management could not see total sales in one place, the legacy schema made every change slow, and personal data had to be protected before analysts could use it. The BI layer was also moving to a new tool.

## What I built

- Brought the flows from both SQL databases, CRM and ERP into one data model, with direct and indirect sales counted in a single DataMart.
- Removed legacy structures and moved to a new database with a simplified schema.
- Masked personal data before it reaches the analytical layer.
- Led the migration to a new BI tool and built the top-5 management dashboards in Tableau with daily, weekly and monthly refresh.
- Added an AI mode to the dashboards on top of the DataMart, and prescriptive models that find the most promising sales routes.
- Set up pull requests, code review and dev-to-prod releases with the analyst and BI developer, weekly sprint acceptance, and quarterly architecture sessions with top management.

## Stack

SQL databases, CRM, ERP, Tableau, Data masking, AI mode, Git, CI/CD

## Outcome

- Top-5 management dashboards run on daily, weekly and monthly refresh without a single incident.
- Direct and indirect sales in one DataMart.
- Legacy structures retired in favour of a simpler schema.
- Architecture decisions agreed with top management every quarter.

[Back to the portfolio](../README.md)
