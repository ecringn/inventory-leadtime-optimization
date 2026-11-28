# Production & Inventory Decision Support System (Supply Chain Tracker)

An interactive Python-based decision support tool designed for **Industrial Engineering** and **Supply Chain Management** workflows. It automates safety stock monitoring, reorder point alerts, and supplier lead time efficiency analysis using **Poka-Yoke** (error-proofing) principles.

## Key Industrial Engineering Concepts Applied
* **Inventory Control & Safety Stock:** Compares real-time stock levels against predefined Reorder Points (ROP) to prevent stockouts and trigger immediate replenishment alerts.
* **Lead Time & Supplier Efficiency Analysis:** Measures order-to-delivery cycle times and flags bottlenecks when lead times exceed optimal operational thresholds (>5 days).
* **Poka-Yoke (Error-Proofing):** Implements input validation (`try-except` blocks) to prevent invalid data entry and operational calculation errors.

## Features
* **Automated Stock Status Classification:** Categorizes inventory into `CRITICAL` (reorder needed) or `STABLE` states.
* **Cycle Time Benchmarking:** Evaluates supplier responsiveness based on order and delivery dates.
* **Continuous Batch Analysis:** Supports sequential multi-product evaluations within a single interactive session.

## How to Run
Ensure Python 3.x is installed on your machine, then run:

```bash
python main.py