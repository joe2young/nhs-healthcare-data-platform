# Business Requirements — Healthcare Data Platform

**Project:** NHS Patient Flow & Clinical Data Platform  
**Status:** Planning  
**Business context:** Fictional NHS Trust using synthetic healthcare data

## Business Problem

The hospital stores patient information across different systems. Admission records, appointments, clinical observations and discharge information are not always available in one place, making it difficult for analysts to work with the data.

There are also potential data quality issues. Some records may be duplicated, dates may be missing or information may be recorded differently across systems.

We need a reliable way to bring this information together, clean it and make it available for reporting without having to repeat the same manual processes every time new data arrives.

## What We're Building

A data platform that collects healthcare records from different sources and processes them into tables that analysts can use.

The platform will:

- Ingest patient, encounter and appointment records from CSV and FHIR JSON sources.
- Store the original records so they can be traced and reprocessed.
- Check for missing values, duplicate records and invalid dates.
- Standardise data formats and link related records.
- Create clean tables for reporting and analysis.
- Process new or updated records automatically.
- Record pipeline failures and data quality issues.

We'll use Databricks, PySpark, SQL and Delta Lake to build the pipelines.

## Business Requirements

| ID | Requirement | Priority |
|---|---|---|
| BR-01 | Report daily and monthly patient admissions. | High |
| BR-02 | Calculate average length of stay for completed admissions. | High |
| BR-03 | Track patient discharges by date and department. | High |
| BR-04 | Compare admission volumes across departments. | High |
| BR-05 | Report missed, attended and cancelled appointments. | Medium |
| BR-06 | Provide consistent and validated data for analysts. | High |
| BR-07 | Keep analytical tables updated as new records arrive. | High |

## Data Sources

We'll start with synthetic healthcare data, using Synthea as the proposed source.

| Dataset | Information |
|---|---|
| Patients | Patient identifiers and demographics |
| Encounters | Hospital visits, admissions and discharges |
| Appointments | Appointment dates and attendance |
| Observations | Clinical measurements |
| Conditions | Recorded diagnoses |
| Organisations | Hospital and department information |

We'll check what data is actually available before finalising the tables and reporting requirements. Where information is missing, we'll document the limitation rather than assume it exists.

## How the Data Will Be Processed

We'll use three layers to organise the data.

**Bronze:** Store incoming records in their original format, along with information about when and where they were collected.

**Silver:** Clean and validate the records, remove unwanted duplicates and standardise fields.

**Gold:** Create structured tables that support the hospital's reporting requirements.

The pipelines will be developed using Python, PySpark and SQL, with Delta Lake used for storage.

## Data Quality and Reliability

The platform needs to produce consistent results, even when source data contains errors.

We'll implement checks for missing identifiers, duplicate records, invalid dates and inconsistent data types.

Records that fail important checks will be separated for investigation rather than silently discarded.

Running the same pipeline multiple times should not create unintended duplicates.

We'll also record pipeline execution details, including the number of records processed, rejected records, execution time and failures.

## Security

Only synthetic or appropriately licensed public healthcare data will be used.

The platform will demonstrate how access to patient-related information can be restricted and how unnecessary identifiers can be excluded from analytical tables.

No real patient records will be uploaded to the public GitHub repository.

## How We'll Know It Works

The project will be considered complete when we can demonstrate that:

- Data from the selected sources can be ingested successfully.
- Bronze, Silver and Gold tables contain the expected records.
- Data quality checks identify incorrect or incomplete records.
- Reprocessing data does not create unintended duplicates.
- SQL queries return verified admission, discharge and length-of-stay metrics.
- Pipelines can run automatically, with failures recorded.
- Another engineer can follow the documentation to understand and reproduce the project.

We'll keep test results and execution logs as evidence rather than simply marking features as completed.

## Scope

This is an independent portfolio project using synthetic data. It will simulate healthcare data processing but will not connect to live NHS systems or be presented as an NHS production deployment.

## Next Step

Review the available synthetic healthcare datasets and confirm which records and fields can support the business requirements. Once the data has been assessed, we'll finalise the pipeline architecture and begin ingestion.

**Current status:** Requirements drafted. No pipelines implemented yet.
