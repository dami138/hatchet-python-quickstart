# src/worker.py
from src.hatchet_client import hatchet
from src.workflows.call_crawler import call_customs_crawler  # ← 새 태스크 임포트

def main() -> None:
    worker = hatchet.worker(
        "local-worker",
        workflows=[call_customs_crawler],   # 필요 시 여러 개 나열
        # slots=50,  # 동시 처리 개수 조절 가능
    )
    worker.start()

if __name__ == "__main__":
    main()
