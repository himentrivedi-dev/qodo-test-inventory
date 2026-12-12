# Inventory Service

Reserves product stock for Orders.

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --port 8003
```

Called by `qodo-test-orders`. Demo stock is in-memory and resets when the process restarts.

See [CONTRACT.md](CONTRACT.md).
