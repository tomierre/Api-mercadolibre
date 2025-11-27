# 🎧 Monitor de Precios E-commerce (End-to-End)

Bienvenido a la documentación técnica del proyecto **MELI Price Monitor**. 

Este proyecto es un pipeline de datos automatizado que extrae información de la API pública de Mercado Libre, la procesa utilizando Python/Pandas y la almacena en un Data Warehouse (BigQuery) para su visualización en tiempo real.

## 🚀 Arquitectura del Proyecto

```mermaid
graph LR
A[API Mercado Libre] -->|Requests + Cloudscraper| B(Python ETL Script)
B -->|Pandas Transformation| C{Google BigQuery}
C -->|SQL Connector| D[Streamlit Dashboard]