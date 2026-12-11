# HealCI Test Repo — Warehouse Inventory Service

A lightweight Python repository designed to test **HealCI** in **Live GitHub Repo URL** mode.

## Included Failure
- **4 passing tests** covering stock valuation, SKU lookup, and low-stock alerts.
- **1 intentional bug** in `src/inventory/analytics.py` (`calculate_restock_cost` accesses `item.cost` instead of `item.unit_cost` defined in `src/inventory/models.py`).

## Quick Test with HealCI
1. Push this folder to a new public GitHub repository (e.g., `https://github.com/<your-username>/healci-test-repo`).
2. Open **HealCI** -> select **Live GitHub Repo URL**.
3. Paste your repo URL, set **Base Branch** to `main`, and leave **Subfolder** and **CI Stack Trace** blank.
4. Click **Run Autonomous Triage** — HealCI will clone the repo, run `pytest`, detect the cross-file `AttributeError`, patch `src/inventory/analytics.py`, and verify all 5 tests pass.
