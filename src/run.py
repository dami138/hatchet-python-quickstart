# src/run.py
from src.workflows.call_crawler import call_customs_crawler, CrawlInput

def main():
    # 워커가 실행 중이어야 큐에 들어간 작업이 바로 처리됩니다.
    res = call_customs_crawler.run(
        CrawlInput(
            url="https://www.cbp.gov/trade/rulings/bulletin-decisions",
            # endpoint는 기본값 사용(필요시 오버라이드 가능)
            # headers={"Authorization": "Bearer eyJhbGciOiJFUzI1NiIsICJraWQiOiIxdFFRdGcifQ.eyJhdWQiOiJodHRwOi8vbG9jYWxob3N0OjgwODAiLCAiZXhwIjo0OTA5Nzg5NDA1LCAiZ3JwY19icm9hZGNhc3RfYWRkcmVzcyI6ImxvY2FsaG9zdDo3MDc3IiwgImlhdCI6MTc1NjE4OTQwNSwgImlzcyI6Imh0dHA6Ly9sb2NhbGhvc3Q6ODA4MCIsICJzZXJ2ZXJfdXJsIjoiaHR0cDovL2xvY2FsaG9zdDo4MDgwIiwgInN1YiI6IjcwN2QwODU1LTgwYWItNGUxZi1hMTU2LWYxYzQ1NDZjYmY1MiIsICJ0b2tlbl9pZCI6ImY2NWJiNTliLTliNTUtNDFiMi05OWJiLTM3MDE2NWU1ZjEyYSJ9.Z0TUuEyIM-vBlQBE9vIhmL31fjhiURL_5EnPC9zUQWO5QBJxPhQVqegXGD6QhG13ledelcoQcUE1hLVW1NTNsQ"},  # 필요하면 추가
            timeout=60.0,
        )
    )
    print("=== RESULT ===")
    print(res)

if __name__ == "__main__":
    main()
