# UV 기반 멀티 스테이지 빌드
FROM python:3.10.12-slim AS builder

# UV 설치
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# 의존성 파일 복사 (레이어 캐싱 최적화)
COPY pyproject.toml uv.lock README.md ./

# 의존성 설치
RUN uv sync --frozen --no-dev

# 실행 스테이지
FROM python:3.10.12-slim

# ffmpeg 설치
RUN apt-get update && \
    apt-get install -y ffmpeg && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# 빌드 스테이지에서 가상환경 복사
COPY --from=builder /app/.venv /app/.venv

# 소스 코드 복사
COPY src/ ./src/

# 가상환경 활성화 및 실행
ENV PATH="/app/.venv/bin:$PATH"
CMD ["python", "-B", "/app/src/main.py"]
