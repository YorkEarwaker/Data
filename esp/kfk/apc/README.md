# Apicurio Registry apc

Schema registry for AGW project

## Notes

Objectives
* Manage database schema and api complexity for AGW project
* 100% FOSS for AGW project

## Status
TODO
* <todo: consider, k8s instance for Apicurio Registry, >
* <todo: consider, PostgreSQL as backend for Apicurio Registy, >

DONE
* <done: consider, intent to commit>
* <done: consider, apc/ sits in kafka orbit, will not be moving /apc into a /rgs registry directory imediatly below /data, as apicurio is not an rdb but schema + api registry, it is no longer below /rdb only as it will likely get a PostgreSQL backend, rejected: /rgs may not be optimal name /mng for management systems, no! apc/ under kafka orbit >

## Libs

* Apicurio Registry, [WS](https://www.apicur.io/)

## References

* Schema registry, WP
