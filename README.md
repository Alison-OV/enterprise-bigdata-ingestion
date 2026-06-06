# Enterprise Bigdata Lakehouse Pipeline: XML Ingestion & Dimensional Modeling

An end-to-end local Data Lakehouse pipeline implementing a multi-tier **Medallion Architecture (Bronze, Silver, Gold)** and **Ralph Kimball dimensional modeling** practices. The runtime is fully containerized via **Docker** and **VS Code Dev Containers**, enforcing a polglot execution layer (**Python 3.11** / **Java 17 OpenJDK**) isolated entirely from the host operating system.

This repository serves as a blueprint for production ingestion systems where hierarchical, unstable data models (REST API XML responses) are systematically acquired, structured, validated, and transformed into an enterprise-ready analytical star schema.


## Technical Architecture

The internal data lineage, execution boundaries, and storage layer structures are organized as follows:

```mermaid
graph TD
    classDef sourceStyle fill:#f9f2f4,stroke:#d16d81,stroke-width:2px,stroke-dasharray: 3 3;
    classDef coreEngine fill:#e6f2ff,stroke:#0066cc,stroke-width:2px;
    classDef storageLayer fill:#f0fdf4,stroke:#16a34a,stroke-width:2px;
    
    subgraph Data_Source [External Production Gateway]
        API_Endpoint[REST API Service<br>Payload: Segmented XML Payload]:::sourceStyle
    end

    subgraph Runtime_Environment [Dockerized Data Engine Container]
        Orchestrator[src/orchestrator.py<br>State & Execution Controller]:::coreEngine
        
        subgraph Compute_Engines [Medallion Processing Stages]
            B_Ingest[Bronze Layer Engine<br>src/pipeline_bronze.py]:::coreEngine
            S_Transform[Silver Normalization Engine<br>src/pipeline_silver.py]:::coreEngine
            G_Model[Gold Dimensional Modeler<br>src/pipeline_gold.py]:::coreEngine
        end
        
        subgraph Local_Lakehouse [/workspace/lakehouse/]
            DB_Raw[(/bronze/<br>Immutable XML Cursors)]:::storageLayer
            DS_Clean[(/silver/<br>Normalized Tabular State)]:::storageLayer
            DG_Warehouse[(/gold/<br>Star Schema Layout)]:::storageLayer
        end
    end

    API_Endpoint -->|Cursor-Driven Pagination| B_Ingest
    B_Ingest -->|Write Stream| DB_Raw
    DB_Raw -->|Extract & Flatten| S_Transform
    S_Transform -->|Enforce Data Contracts| DS_Clean
    DS_Clean -->|Isolate Entities & Hash SKs| G_Model
    G_Model -->|Materialize Dimensions & Facts| DG_Warehouse

    Orchestrator -.->|Trigger & Handle Errors| B_Ingest
    Orchestrator -.->|Trigger & Enforce Sequence| S_Transform
    Orchestrator -.->|Trigger & Validate Output| G_Model