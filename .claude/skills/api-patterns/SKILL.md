---
name: api-patterns
description: FastAPI バックエンドの設計パターン。エンドポイント設計、非同期処理、外部API呼び出しで適用。
allowed-tools: Read, Grep, Glob
---

# API Patterns

## エンドポイント設計

### URL命名規則
- リソース名は複数形: `/api/ideas`, `/api/teams`
- ネスト2階層まで: `/api/teams/{id}/members`
- アクションは動詞: `/api/ideas/generate`, `/api/discussion/start`

### リクエスト/レスポンス
```python
class CreateIdeaRequest(BaseModel):
    theme: str = Field(..., description="テーマ", min_length=1)
    num_ideas: int = Field(default=5, ge=1, le=20)

class ApiResponse(BaseModel):
    status: str
    data: dict | None = None
    error: str | None = None
```

### エラーハンドリングパターン
```python
@app.post("/api/resource")
async def create_resource(request: ResourceRequest):
    try:
        result = await process(request)
        return {"status": "success", "data": result}
    except ValueError as e:
        return JSONResponse(status_code=400, content={"error": str(e)})
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return JSONResponse(status_code=500, content={"error": "Internal server error"})
```

## 非同期処理

### 並列実行
```python
results = await asyncio.gather(
    task1(), task2(), task3(),
    return_exceptions=True
)
```

### タイムアウト制御
```python
try:
    result = await asyncio.wait_for(long_task(), timeout=180.0)
except asyncio.TimeoutError:
    logger.warning("Task timed out")
```

## 外部API呼び出し

### httpx (非同期, SSL検証あり)
```python
async with httpx.AsyncClient(timeout=30.0, verify=ssl_context) as client:
    response = await client.post(url, json=payload, headers=headers)
    response.raise_for_status()
```

### リトライ (tenacity)
```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, max=10))
async def call_external_api():
    ...
```
