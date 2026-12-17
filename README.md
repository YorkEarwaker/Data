# Data

Data things 

stub.

## Notes

Objectives
* Data usage for the AGW project 
* The classification of data. 
* The classification of data constructs (products). 

Use Cases
* Analysis, 
* Representation,
* Transformation,
* Pipelines,
* Storage,
* Governance, 

## Status
TODO
* <todo: consider, relaitonal db oltp, prioritise relational for architecture slice front to back, >
* <todo: consider, data warehouse db olap rolap, 3rd >
* <todo: consider, event streaming platform esp, 2nd >
* <todo: consider, all ReadMe.txt or ReadMe.md to README.md in metadata and transforms >
* <todo: consider, k8s for deployment in local kinds instance, and docker containers?, >
* <todo: consider, Gitea for local host cicd pipeline transferable to GitHub, k8s compatible runner,  >
* <todo: consider, evaluate GitHub for cicd pipeline >
* <todo: consider, ceph for object store, sqlmesh for transformations, airflow for orchestration, >

DONE
* <done: consider, intent to commit>

## Output

Context diagram - AGW data platform
* Core AGW data platform capabilities
* End to end data flow
* Ingress and egress elided, not shown below
```
        RDB            CDC        ESP        SAR         DWH
     PostgreSQL --> Debezium --> Kafka --> Apicurio --> Doris
```

Context diagram 
* Ceph object store nwp data, extreme weather attribution 
* SQLMesh transformations, 
* Airflow orchestration scheduling, 
* <todo: consider, secondary order of priority after core data platform ecosystem end to end established, >
```
     TBD
```

## References

Terms
* Relational database, rdb,
* Change data capture, cdc,
* Event streaming platform, esp, 
* Schema & api registry, sar,
* Data warehouse, dwh, 

Use Cases?
* Data, WP
* Epistemology WP, 
* Ontology WP, 
* Onomastics [WP](https://en.wikipedia.org/wiki/Onomastics)
* ...


