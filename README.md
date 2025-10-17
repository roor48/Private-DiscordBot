# Private-DiscordBot

discord.py의 Cog 기능을 이용한 현대적인 Discord 봇입니다.

## 주요 기능

- 🎵 음악 재생 (YouTube 지원)
- ⚔️ 내전 관리
- 🎮 다양한 커맨드

## 기술 스택

- Python 3.10+
- discord.py 2.4+
- UV (패키지 관리)
- Docker (배포)

## 설치 및 실행

### 로컬 개발 환경

1. UV 설치
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. 가상환경 생성 및 의존성 설치
```bash
uv venv
source .venv/bin/activate  # Linux/Mac
# 또는
.venv\Scripts\activate  # Windows
uv sync
```

3. 환경 변수 설정
```bash
cp .env.example .env
# .env 파일에 BOT_KEY 등 필요한 값 입력
```

4. 봇 실행
```bash
python src/main.py
```

### Docker로 실행

1. 이미지 빌드
```bash
docker build -t discord-bot .
```

2. 컨테이너 실행
```bash
docker run -d --env-file .env discord-bot
```

또는 `run.sh` 스크립트 사용:
```bash
./run.sh
```

## 프로젝트 구조

```
Private-DiscordBot/
├── src/
│   ├── main.py           # 봇 메인 파일
│   └── cogs/             # Cog 확장 모듈
│       ├── __init__.py
│       ├── CivilWarCog.py
│       ├── MusicCog.py
│       └── SimpleCommandsCog.py
├── Dockerfile            # Docker 이미지 정의
├── pyproject.toml        # 프로젝트 설정 및 의존성
├── uv.lock              # 의존성 잠금 파일
└── README.md
```

## 개발

새로운 Cog 추가:
1. `src/cogs/` 디렉토리에 새 파일 생성
2. `discord.ext.commands.Cog`를 상속받는 클래스 작성
3. `src/main.py`에서 Cog 로드
