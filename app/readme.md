# 📦 Ollama Queue API Server

간단한 LLM API 서버로, 여러 클라이언트의 요청을 **큐에 저장하고 순차적으로 처리**하기 위한 목적의 프로젝트입니다.  
동시에 많은 요청이 들어오는 환경에서 **안정적으로 작업을 처리**하는 데 초점을 둡니다.

---

## 🚀 Getting Started

### 1. 환경 설정

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn httpx pydantic
```

---

### 2. Ollama 실행

```bash
ollama serve
```

> 사용 모델은 코드 내 설정값을 따릅니다.

---

### 3. 서버 실행

```bash
uvicorn app.main:app --host 0.0.0.0 --port 58000
```

---

## 📡 Usage

### Endpoint

```txt
POST /ask
```

### Request

```json
{
  "prompt": "안녕"
}
```

---

### Example (Windows CMD)

```bash
curl -N -X POST "http://<SERVER_IP>:58000/ask" ^
  -H "Content-Type: application/json" ^
  -d "{\"prompt\":\"안녕\"}"
```

---

### Example (Python)

```python
import requests

res = requests.post(
    "http://<SERVER_IP>:58000/ask",
    json={"prompt": "안녕"},
    stream=True
)

for line in res.iter_lines():
    if line:
        print(line.decode())
```

---

## 🧠 How it works

- 클라이언트 요청은 내부 큐에 저장됩니다.
- 워커(worker)가 요청을 하나씩 꺼내 처리합니다.
- 처리 결과는 클라이언트에 반환됩니다.

---

## ⚠️ Notes

- Ollama 서버가 실행 중이어야 합니다.
- 요청은 순차 처리되므로, 동시에 여러 요청 시 대기 시간이 발생할 수 있습니다.

---

## 📌 Summary

이 프로젝트는  
**LLM 요청을 안정적으로 처리하기 위한 간단한 큐 기반 API 서버**입니다.