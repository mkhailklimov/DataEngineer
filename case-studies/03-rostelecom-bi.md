# A BI platform on a 50-billion-row Greenplum warehouse

**Client:** National telecom operator (Rostelecom)  
**Sector:** Telecommunications, B2C  
**My role:** BI Director, head of the BI department, 2024 to 2025

Led the analytical layer of the warehouse, an in-house Superset BI product and executive Power BI reporting, plus churn and pricing models that changed decisions.

![Data architecture](../diagrams/rostelecom-bi.svg)

## How the data moves

1. Subscriber, tariff, building and customer review data come from operational systems.
2. Python pipelines load and move datasets of 10M+ rows, and sources migrate into target schemas in Greenplum.
3. Facts and dimensions for subscribers, sales and churn refresh automatically, and a reporting layer computes measures in SQL.
4. Reporting marts and ML models for churn, tariffs, clustering and building types run on the core data.
5. The Superset BI product and the top-20 Power BI dashboards serve B2C leadership.

## Context

The B2C department needed one trusted picture of the subscriber base, sales and churn by city, at the scale of about 50 billion rows in a Greenplum MPP warehouse.

## Problem

Source data had to move into target schemas, heavy queries were slow, and reporting needed a governed layer with measures defined once. Leadership also wanted its own BI product and models for churn and tariff policy.

## What I built

- Led the build of the analytical layer on Greenplum: a fact and dimension model for subscribers, sales and churn, with automated refresh of facts and reference data.
- Created a reporting layer with measures calculated in SQL, so every dashboard uses the same definitions.
- Ran dev and prod contours, optimised heavy queries from execution plans, and managed roles and access.
- Built Python pipelines that load, process and move datasets of 10M+ rows between systems, and migrated sources into target schemas.
- Owned an in-house BI product on Apache Superset with 10+ custom widgets, including backlog and budget, and the top-20 Power BI dashboards for B2C leadership.
- Delivered churn forecasting, tariff analysis, clustering of subscribers and customer reviews, and a classifier of building types.
- Ran the team on Git flow with pull requests, code review and CI/CD.

## Stack

Greenplum, SQL, Python, Apache Superset, Power BI, Git, CI/CD, ML models

## Outcome

- Churn fell by 5 percentage points after the churn forecast was introduced.
- 500+ tariff plans analysed; some were adjusted and some withdrawn.
- Top-20 executive dashboards in Power BI and 10+ custom widgets in the Superset product.
- One governed analytical layer over about 50 billion rows.

[Back to the portfolio](../README.md)
