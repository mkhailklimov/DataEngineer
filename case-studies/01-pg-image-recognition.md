# Shelf image recognition and a marketing data hub for Eastern Europe

**Client:** Global FMCG manufacturer (Procter & Gamble)  
**Sector:** Consumer goods, marketing and retail execution  
**My role:** Senior Marketing Manager / BI Developer, in-house, 2018 to 2023

One data lake and one set of dashboards for in-store execution, market panels and e-commerce across 4 countries and 30,000 stores.

![Data architecture](../diagrams/pg-image-recognition.svg)

## How the data moves

1. Shelf photos from the image recognition service, ACNielsen and GfK panels, Google Analytics, ERP and internal reports come in from outside the platform.
2. Power Query merges the image recognition feed with internal data, standard-deviation checks drop unreliable values, and Azure Data Factory loads everything into the data lake.
3. The Eastern Europe data lake on Microsoft Fabric feeds the European Data Hub on MS SQL in Azure.
4. Marts for 30,000 stores add DAX measures for share of shelf and price indexes.
5. Power BI dashboards serve marketing and e-commerce teams in 4 countries.

## Context

Marketing and sales teams in four Eastern European countries tracked how products looked on the shelf, how they were priced and how the market moved. The data came from a third-party image recognition service that turned store photos into shelf data, from ACNielsen and GfK panels, from Google Analytics, and from internal ERP, sales reports and fund management systems.

## Problem

Each source lived in its own tool, so there was no single view of a store, a brand or a country. The image recognition feed contained unreliable values that distorted shelf metrics, and all of it had to land in the company's European Data Hub on a predictable schedule.

## What I built

- Connected the image recognition provider's feed and merged it with internal storage in Power Query.
- Added statistical validation, including standard-deviation checks, to find and exclude unreliable values before they reached reports.
- Orchestrated layered ETL in Azure Data Factory for internal sources and external panels.
- Set up a Data Lake for Eastern Europe on Microsoft Fabric and loaded the results into the European Data Hub on MS SQL in Azure.
- Built data marts for 30,000 stores with millions of rows, with DAX measures for share of shelf and price indexes.
- Built and maintained Power BI dashboards for marketing and e-commerce.

## Stack

Azure Data Factory, Microsoft Fabric, MS SQL on Azure, Power Query, DAX, Power BI, ACNielsen, GfK, Google Analytics

## Outcome

- 99.95% data availability on the Azure DWH.
- 95% accuracy in the image recognition projects.
- 4.9 out of 5 in business users' reviews of the dashboards.
- One data lake covering 4 countries and 30,000 stores.

[Back to the portfolio](../README.md)
