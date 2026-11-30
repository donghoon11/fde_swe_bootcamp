# FDE SWE Bootcamp | 2026.11.30–2027.02.28

## 시작하기 (Windows + VS Code + Codex)

1. ZIP을 **별도 새 로컬 폴더**에 압축 해제한다. 기존 연구 저장소에 덮어쓰지 않는다.
2. VS Code에서 `File > Open Folder`로 `fde_swe_bootcamp` 폴더를 연다. (AGENTS.md가 들어 있는 폴더가 루트여야 한다.)
3. Codex에서 새 세션을 열고 다음 문장을 그대로 입력한다.

> AGENTS.md, COURSEWORK.md, PROJECT_SPEC.md, PROGRESS.md, STUDY_LOG.md를 읽어. 이 프로젝트에서 너는 SWE 튜터이자 실습 리뷰어야. 먼저 기존 학습 기록과 로컬 개발 환경을 확인하고, 아직 통과하지 못한 가장 이른 필수 학습 항목부터 시작해. Week 1의 첫 세션은 HTTP/네트워크로 진행하되, 내가 이미 설명할 수 있는 부분은 짧게 검증하고 넘어가. 오늘 학습 분량과 공식 자료 링크를 안내하고 한 단계씩 진행해. 내 대신 과제를 완성하지 말고 내가 직접 이해하고 구현하도록 도와줘. 세션 종료 시 실제 근거에 따라 기록을 업데이트해.

4. 매일 공부를 시작할 때: `오늘 학습 시작. 기록을 읽고 다음 세션을 진행해.`
5. 종료할 때: `오늘 학습 종료. 테스트 결과와 내 설명을 바탕으로 STUDY_LOG.md, PROGRESS.md를 업데이트해.`
6. 주말: `이번 주 게이트 평가. 답을 먼저 보여주지 말고 문제를 내고, 내 답과 코드로 채점해.`

Codex의 프로젝트 지침 파일에 대한 [공식 문서](https://developers.openai.com/codex/guides/agents-md). 자동 인식되지 않는 환경에서는 위 프롬프트에 적힌 파일을 명시적으로 읽도록 요청한다. 파일 변경·터미널 실행·네트워크 접근은 사용 중인 Codex의 권한 설정에 따르며, 학습은 사용자가 세션을 시작할 때 진행된다. 예약 실행이나 백그라운드 학습 기능은 포함하지 않았다.

## 파일 구성

| 파일 | 역할 |
|---|---|
| AGENTS.md | Codex의 튜터링, 평가, 기록 규칙 |
| COURSEWORK.md | 13주 강의 링크, 세션별 과제, 주간 통과 기준 |
| PROJECT_SPEC.md | 누적 실습용 프로젝트, API·데이터 모델·최종 산출물 |
| PROGRESS.md | 주별 현황, 정량 점수, 검증 근거, 다음 할 일 |
| STUDY_LOG.md | 날짜별 학습 기록과 회고 (append-only) |
| .gitignore | 학습 중 생성되는 비밀값 및 빌드 파일 제외 |

학습하면서 Codex가 사용자와 협의하여 `app/`, `labs/`, `notes/`, `evidence/` 등을 생성한다. 초기 상태에는 강의 및 실습 지침만 있고 구현 완료된 앱은 없다.

정제 학습 노트는 날짜 대신 주제 키워드로 관리한다: `notes/shell_paths.md`, `notes/git_basics.md`, `notes/python_venv.md`, `notes/python_collections.md`. 실제 날짜별 이력은 `STUDY_LOG.md`, 테스트 근거는 `evidence/`에서 확인한다.

날짜별 `dev/YYYY-MM-DD` 브랜치는 깨끗한 `main`에서 생성하고, 당일 학습 종료 때 커밋·push하여 독립 보관한다. `main`에는 자동 병합하지 않는다. 다른 날짜의 기록 조회를 위한 브랜치 전환이나 충돌 검사·병합은 사용자 요청으로 진행한다. 새 장비 및 브랜치 전환 시 비공개 파일 제외 규칙을 확인한다.

## 로컬 설정과 공유 파일 관리

실제 경로, 사용자명, 서버 주소와 장비의 상세 버전·설치 현황은 공유하지 않는다. 공개 문서에는 프로젝트 상대 경로, 설정 키, 비식별 결과만 기록한다.

| 파일 | 용도 | Git 관리 |
|---|---|---|
| `config/local.example.json` | 설정 키와 빈 값으로 구성한 공용 양식 | 포함 |
| `config/local.json` | 해당 장비의 실행 파일 경로와 환경 선호 | 제외 |
| `notes/environment.md` | 공유 가능한 환경 점검 안내 | 포함 |
| `notes/environment.local.md` | 해당 장비의 상세 점검 결과 | 제외 |
| `.env`, `.env.*`, `*.local.*`, `.local/` | 비공개 환경값과 로컬 자료 | 제외 (`.env.example`은 예외) |

새 장비에서는 프로젝트 루트에서 예시 파일을 `config/local.json`으로 복사하고, 필요한 경로만 해당 장비에 맞게 입력한다. 기존 로컬 설정은 덮어쓰지 않는다. Git clone으로 비공개 설정은 전달되지 않으므로 장비마다 구성한다. 사용하지 않는 선택 항목은 비워 둔다.

PowerShell에서는 설정을 데이터로 읽어 실행 경로를 참조한다. 설정 파일이 없거나 `python_executable`이 비어 있으면 먼저 구성한다.

```powershell
$localConfig = Get-Content -LiteralPath ./config/local.json -Raw -Encoding UTF8 | ConvertFrom-Json
& $localConfig.paths.python_executable -B -c "print('configured interpreter: OK')"
```

Python에서도 같은 JSON을 표준 라이브러리로 읽을 수 있다. 다음 예시는 프로젝트 루트에서 실행하며 값을 화면에 출력하지 않는다.

```python
import json
from pathlib import Path

local_config = json.loads(Path('config/local.json').read_text(encoding='utf-8'))
python_executable = local_config['paths']['python_executable']
```

앱에서 `.env`를 사용하게 되면 필요한 로더를 명시한다. 파일을 만드는 것만으로 환경변수가 자동 설정되지는 않는다. JSON이나 `.env`는 암호화 저장소가 아니므로 비공개 파일 자체도 외부에 첨부하지 않는다.

커밋 전에는 다음 순서로 직접 확인한다. 출력 내용에 개인 정보가 없는지 확인한 뒤 공유한다.

1. `git status --short`: 변경 파일을 공유 대상과 로컬 전용으로 분류한다.
2. `git check-ignore -v -- config/local.json notes/environment.local.md`: 제외 규칙이 적용되는지 확인한다.
3. `git ls-files -- config/local.json notes/environment.local.md`: 아무 출력도 없어야 한다. 이미 추적된 파일은 `.gitignore`만 추가해도 추적이 해제되지 않는다.
4. 공유할 파일만 명시적으로 `git add`한 뒤 `git diff --cached --name-only`와 `git diff --cached`로 최종 내용을 검토한다. 실제 경로, 사용자명, 서버 정보와 원본 오류 로그가 없는지 확인한다.

비공개 파일을 강제 추가하지 않는다. 과거 커밋에 들어간 정보는 `.gitignore`로 제거되지 않으므로 발견 시 공개 범위를 별도로 확인한다.

## 운영 기준

- 목표: 2027-02-28까지 최소 13주 트랙의 필수 게이트 통과 및 로컬에서 재현 가능한 서비스 완성.
- 권장 12h/주, 총 156h. 시간이 부족하면 선택 항목을 빼고 미통과 게이트부터 보완한다.
- 기본 학습 도구: Python + FastAPI, PostgreSQL + SQLAlchemy 2.x + Alembic, React + TypeScript, Docker Compose, GitHub Actions(선택적 원격 실행).
- Windows에서는 PowerShell 명령을 우선 안내. WSL2 또는 Docker Desktop은 선택 가능한 환경이며 설치는 사용자 승인 후 진행한다.
- 공개/합성 데이터만 사용. 실제 산학과제 데이터·소스·API 키·회사 기밀을 가져오지 않는다.
- 강의 영상 전체 수강보다 지정 부분을 읽고 직접 구현·실패 재현·설명하는 데 시간을 쓴다.
