# SAP CAP and HANA Cloud Deployment

## Overview

SAP Cloud Application Programming Model (CAP) applications can use SAP HANA Cloud as their database when deployed to SAP Business Technology Platform (BTP).

A CAP project commonly uses an HDI container to provide the database schema and database artifacts required by the application.

## HDI Container

An HDI container is a managed database container used by applications running on SAP BTP.

The CAP application needs access to the HDI container through the appropriate service binding.

If the application cannot access the database, checking the HDI service binding and application configuration is an important troubleshooting step.

## Database Deployment

CAP database artifacts defined in CDS models are deployed to the database through the CAP deployment process.

If database deployment fails, the application may encounter database-related errors when accessing entities exposed through an OData service.

Deployment logs should be inspected when diagnosing database deployment problems.

## Troubleshooting HTTP 500 Errors

An HTTP 500 response indicates that the server encountered an error while processing a request.

For a CAP application using HANA Cloud, possible areas to investigate include:

1. Application logs.
2. HDI container service binding.
3. Database deployment status.
4. Database connectivity.
5. CDS model or database artifact deployment errors.

The exact cause should be determined from the application and deployment logs rather than assumed from the HTTP status code alone.