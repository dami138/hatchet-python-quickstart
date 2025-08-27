# src/workflows/call_crawler.py
from typing import Any, Dict, Optional
import requests
from pydantic import BaseModel, HttpUrl, Field
from hatchet_sdk import Context
from src.hatchet_client import hatchet


class CrawlInput(BaseModel):
    # 호출할 함수 URL (기본값은 네가 준 Cloud Functions 엔드포인트)
    endpoint: HttpUrl = HttpUrl(
        "https://asia-northeast3-koami-ai.cloudfunctions.net/customs-crawler",
    )
    # payload에 들어갈 페이지 URL
    url: HttpUrl = Field(
        ...,
        description="Target page to crawl (will be sent as JSON: { 'url': <...> })",
    )
    # (선택) 추가 헤더
    headers: Optional[Dict[str, str]] = None
    # (선택) 타임아웃(초)
    timeout: float = 30.0


@hatchet.task(name="CallCustomsCrawler", input_validator=CrawlInput)
def call_customs_crawler(input: CrawlInput, ctx: Context) -> Dict[str, Any]:
    """
    Cloud Functions 엔드포인트에 POST로 { "url": ... }를 전송하고
    응답(JSON/텍스트)을 Hatchet 결과로 반환한다.
    """
    headers = {"Content-Type": "application/json"}
    if input.headers:
        headers.update(input.headers)

    payload = {"url": str(input.url)}

    try:
        resp = requests.post(
            str(input.endpoint),
            json=payload,
            headers=headers,
            timeout=input.timeout,
        )
        content_type = resp.headers.get("Content-Type", "")

        # JSON이면 파싱, 아니면 텍스트 그대로
        if "application/json" in content_type.lower():
            body: Any = resp.json()
        else:
            body = resp.text

        return {
            "ok": resp.ok,
            "status": resp.status_code,
            "headers": dict(resp.headers),
            "body": body,
        }
    except requests.Timeout:
        # Hatchet에선 예외를 던지면 실패로 기록되고 재시도 설정이 있다면 재시도됨
        raise RuntimeError(f"Timeout after {input.timeout}s calling {input.endpoint}")
    except requests.RequestException as e:
        raise RuntimeError(f"Request failed: {e}")
