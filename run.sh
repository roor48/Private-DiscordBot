#!/bin/bash

# Discord Bot Runner Script

IMAGE_NAME="discord-bot:latest"

# 이미지가 없거나 강제 리빌드 옵션이 있으면 빌드
if [ "$1" = "--rebuild" ] || ! docker image inspect "$IMAGE_NAME" > /dev/null 2>&1; then
	echo "🔨 $IMAGE_NAME 이미지를 빌드합니다..."
	docker build -t "$IMAGE_NAME" .
	
	if [ $? -ne 0 ]; then
		echo "❌ 빌드 실패!"
		exit 1
	fi
	echo "✅ 빌드 완료!"
fi

# 컨테이너 실행
echo "🚀 봇을 실행합니다..."
docker run -t --rm \
	--env-file .env \
	"$IMAGE_NAME"