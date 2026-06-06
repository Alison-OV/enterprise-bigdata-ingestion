# Enterprise Bigdata Lakehouse Pipeline: XML Ingestion & Dimensional Modeling

An end-to-end local Data Lakehouse pipeline implementing a multi-tier **Medallion Architecture (Bronze, Silver, Gold)** and **Ralph Kimball dimensional modeling** practices. The runtime is fully containerized via **Docker** and **VS Code Dev Containers**, enforcing a polglot execution layer (**Python 3.11** / **Java 17 OpenJDK**) isolated entirely from the host operating system.

This repository serves as a blueprint for production ingestion systems where hierarchical, unstable data models (REST API XML responses) are systematically acquired, structured, validated, and transformed into an enterprise-ready analytical star schema.


## Technical Architecture

The internal data lineage, execution boundaries, and storage layer structures are organized as API_Endpoint -->|Cursor-Driven Pagination| B_Ingest
    B_Ingest -->|Write Stream| DB_Raw
    DB_Raw -->|Extract & Flatten| S_Transform
    S_Transform -->|Enforce Data Contracts| DS_Clean
    DS_Clean -->|Isolate Entities & Hash SKs| G_Model
    G_Model -->|Materialize Dimensions & Facts| DG_Warehouse

    Orchestrator -.->|Trigger & Handle Errors| B_Ingest
    Orchestrator -.->|Trigger & Enforce Sequence| S_Transform
    Orchestrator -.->|Trigger & Validate Output| G_Model