from hatchet_sdk import Hatchet , ClientConfig

import os
os.environ["HATCHET_CLIENT_TLS_STRATEGY"] = "none"

cfg = ClientConfig(
    token="eyJhbGciOiJFUzI1NiIsICJraWQiOiIxdFFRdGcifQ.eyJhdWQiOiJodHRwOi8vbG9jYWxob3N0OjgwODAiLCAiZXhwIjo0OTA5Nzg5NDA1LCAiZ3JwY19icm9hZGNhc3RfYWRkcmVzcyI6ImxvY2FsaG9zdDo3MDc3IiwgImlhdCI6MTc1NjE4OTQwNSwgImlzcyI6Imh0dHA6Ly9sb2NhbGhvc3Q6ODA4MCIsICJzZXJ2ZXJfdXJsIjoiaHR0cDovL2xvY2FsaG9zdDo4MDgwIiwgInN1YiI6IjcwN2QwODU1LTgwYWItNGUxZi1hMTU2LWYxYzQ1NDZjYmY1MiIsICJ0b2tlbl9pZCI6ImY2NWJiNTliLTliNTUtNDFiMi05OWJiLTM3MDE2NWU1ZjEyYSJ9.Z0TUuEyIM-vBlQBE9vIhmL31fjhiURL_5EnPC9zUQWO5QBJxPhQVqegXGD6QhG13ledelcoQcUE1hLVW1NTNsQ",
    organization_id="local",
    environment_id="local",
    server_url="http://127.0.0.1:8080",
    grpc_broadcast_address="127.0.0.1:7077",
    insecure=True
)
hatchet = Hatchet(config=cfg, debug=True)