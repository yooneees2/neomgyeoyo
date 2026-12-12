# 넘겨요 악보 인식(OMR) 서버

사진/PDF 악보를 [homr](https://github.com/liebharc/homr)로 읽어 MusicXML로 돌려줘요. Google Cloud Run에 올려 써요.

## 배포 (Google Cloud Shell에서)

```bash
git clone -b feature/omr-server https://github.com/yooneees2/neomgyeoyo.git
cd neomgyeoyo/omr-server
gcloud config set project project-a691f6a5-38dd-4dfc-86b
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
KEY=$(openssl rand -hex 16); echo "API 키: $KEY"   # 이 값을 적어 두세요
gcloud run deploy neomgyeoyo-omr --source . --region asia-northeast3 \
  --memory 4Gi --cpu 2 --timeout 300 --concurrency 1 --max-instances 1 \
  --allow-unauthenticated --set-env-vars API_KEY=$KEY
```

끝나면 `Service URL: https://...run.app` 이 나와요.

## 시험

Cloud Shell 오른쪽 위 ⋮ → 업로드로 악보 사진(score.png)을 올린 뒤:

```bash
URL=https://...run.app            # 위에서 나온 주소
time curl -s -X POST -H "X-API-Key: $KEY" --data-binary @score.png $URL/omr | head -c 400
```

`{"ok": true, "musicxml": "<?xml ...` 이 나오면 성공이에요. 첫 요청은 모델을 받느라 오래 걸릴 수 있어요.

## 설정값 (환경 변수)

| 이름 | 기본값 | 뜻 |
| --- | --- | --- |
| API_KEY | (없음) | 있으면 `X-API-Key` 헤더가 같아야 해요 |
| ALLOWED_ORIGINS | https://yooneees2.github.io | 이 주소의 웹페이지만 부를 수 있어요 (쉼표로 여러 개) |
| MAX_PAGES | 4 | PDF에서 읽을 최대 쪽수 |
| HOMR_TIMEOUT | 280 | 한 번에 기다릴 최대 초 |

## 비용 지키기

- `--max-instances 1`, `--concurrency 1`로 동시에 하나만 돌려요.
- 콘솔 → 결제 → 예산 및 알림에서 예산(예: 1만 원)을 만들어 두세요.
- 발표가 끝나면 지워요: `gcloud run services delete neomgyeoyo-omr --region asia-northeast3`
- API 키는 웹페이지 코드에 들어가면 누구나 볼 수 있어서 완전한 보안은 아니에요. 요청 제한(위 설정)이 실제 비용을 지켜줘요.

## 라이선스

homr는 AGPL-3.0(코드), CC BY-SA 4.0(모델 가중치)예요. 서비스로 공개할 때는 homr의 LICENSE_FAQ.md를 확인하세요.
