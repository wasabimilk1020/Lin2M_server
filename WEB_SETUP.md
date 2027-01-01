# 웹 관리 화면 사용법

React/PWA 저장소: https://github.com/wasabimilk1020/lin2m-web

서버는 게임 Socket.IO와 웹 관리 화면을 기본으로 시작한다. PyQt와 GUI TCP 포트(5001)는 제거되었다.

## 설치 및 실행

프런트엔드 저장소에서 최초 설치 또는 코드 갱신 시 `npm ci`, `npm run build`를 실행한다. 기존 빌드가 있다면 다시 빌드할 필요는 없다.

서버 저장소 폴더에서 실행한다.

```powershell
python -m pip install -r requirements.txt
python server.py --web-dir "C:\Users\eunsu\Documents\node_js\lin2m-web\dist"
```

- 게임: 0.0.0.0:5000 / 웹: 127.0.0.1:5002 (기본값)
- 기존 `--web` 옵션은 계속 사용할 수 있다. 빌드 경로 생략 시 서버 기준 `web_dist`를 제공한다.
- 웹 접근 키: `Get-Content "$HOME\.lin2m-web.token"` (로컬 파일, 비공개)
- 개발: Vite 서버에서 5002 로컬 프록시 사용
- 배포: Python 서버가 빌드 결과를 직접 제공한다. 별도 Node 서비스 불필요.
- 외부 접속: 동일한 Tailscale tailnet에서 `tailscale serve --bg 5002` (HTTPS, Funnel 미사용). 기존 직접 접속 설정에서 필요한 경우 `--web-host 0.0.0.0` 옵션을 유지한다.
- 웹 서버 시작 실패 시 게임 서버는 계속 실행된다.
- 클라이언트 통신 형식, 운영 DB 및 JSON 설정은 변경되지 않는다.
- 스케줄과 Status Check는 기존과 동일하게 서버 재시작 후 웹 화면에서 활성화한다. 웹 접속 해제만으로는 예약이 중지되지 않는다.
- 웹 JSON Editor에서 버튼·좌표·묶음·분해 조건을 편집한다.
- 스크린샷과 DB를 공개 파일로 제공하지 않는다. 웹 키로 인증된 요청만 자료 조회 및 명령 실행 가능하다.
- 웹 연결은 Socket.IO HTTP long-polling을 사용한다.
- 기존 Windows 토스트 설정을 유지한다. 웹의 PC 알림과 모바일 알림은 별도로 설정한다.

## 모바일 푸시 알림

1. 서버 저장소에서 `python -m pip install -r requirements.txt`를 실행한 후 서버를 재시작한다.
2. 웹 UI의 최신 빌드를 제공하고 Tailscale Serve HTTPS 주소로 접속한다. 스마트폰에서 기존 PWA 또는 브라우저의 웹 UI를 새로고침한다.
3. 서버 제어 → **모바일 알림** → 일반 또는 무음을 선택한 후 알림 권한을 허용한다. OFF는 이 기기의 구독을 해제한다.
4. 테스트 알림 버튼으로 실제 기기 수신을 확인한다.

- Windows 토스트와 같은 신규 오류 기준(PC/캐릭터에 미해결 오류가 없던 경우)을 사용한다. 기존 오류, 반복 보고, 성공, 초기 접속·재접속에는 푸시가 발생하지 않는다.
- 모바일 모드는 기기별로 서버에 저장되며 서버 재시작 및 웹 앱 종료 후에도 유지된다. 알림을 중지하려면 OFF를 선택한다. 단순 연결 종료는 푸시를 끄지 않는다.
- 일반 모드는 스마트폰 설정을 따르고 무음 모드는 소리/진동 없이 표시하도록 요청한다. 실제 동작은 OS/브라우저 정책에 따른다.
- 서버는 Google 등 브라우저 푸시 서비스로 HTTPS 송신해야 한다. Tailscale Funnel이나 외부 포트 개방은 필요 없다. 전송 시간 제한 및 5분 TTL을 적용하며, 만료된 구독(404/410)을 정리한다. 실패 시 재전송하지 않고 로그를 남긴다.
- `web_push.json`은 서버 폴더에 자동 생성되는 비공개 VAPID 키/구독 파일이다. Git에 올리지 말고 백업한다. 분실 기기의 구독을 일괄 해제하려면 서버를 중지하고 이 파일을 삭제한 다음 재시작하고 사용할 기기에서 다시 등록한다. 기존 웹 접속 키와 운영 DB는 별개다.

## 검증

```powershell
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

PyQt5는 설치하지 않아도 된다.
