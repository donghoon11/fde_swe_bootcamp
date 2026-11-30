# 날짜별 학습 로그 (Append-only)

이 파일은 실제 수행한 학습의 이력이다. Codex는 과거 항목을 덮어쓰지 말고 새 세션마다 아래 템플릿을 복사하여 하단에 추가한다. 날짜·학습시간·답변·실행 결과는 확인된 정보만 기록. 실행하지 않은 테스트는 `not run`, 미측정 시간은 `미기록`, 아직 확인하지 않은 결과는 `미검증`. 실제로 완료되지 않은 계획을 실적에 넣지 않는다. 필요 시 사용자와 사실을 확인한다.

## 초기 상태

- 계획 시작일: 2026-11-30
- 목표 종료일: 2027-02-28
- 선행 학습: 자료구조·알고리즘 경험 있음, Python 및 AI 연구 경험 있음 (실제 진단은 W01)
- 아직 기록된 학습 세션 없음.

---

## 세션 기록 템플릿 (아래 항목은 예시 틀, 실제 학습으로 집계하지 않음)

### YYYY-MM-DD | Wxx-A/B/C/D/Gate | 제목

- 실제 학습시간: ___분 / 미기록
- 지원 수준: independent / hinted / assisted
- 목표와 완료 여부:
- 읽은 자료 (URL + 확인한 절; 링크만 받은 것은 구분):
- 직접 구현한 내용 (파일 경로/commit, 없는 경우 명시):
- 실행한 명령 및 실제 결과 (요약, 비밀값 제거):
- 성공/실패 시나리오:
- 오늘 새로 이해한 개념 (학습자 자신의 설명):
- 확인 질문 및 학습자 답변 요약 (정오 및 수정할 점):
- 혼동했던 개념/버그 및 해결 과정:
- 아직 미검증 또는 남은 학습:
- 다음 시작점 (Wxx-세션, 구체적 행동):
- PROGRESS.md 변경 사항:

---

## 실제 세션 이력

(아직 없음. 첫 세션 종료 후 여기에 추가.)

### 2026-11-30 | W01-A | 환경·파일 관리·Git·Python 진단

- 실제 학습시간: 미기록. 계획 시간과 도구 실행시간을 학습시간으로 환산하지 않음.
- 지원 수준: `assisted` (환경/Git은 안내 후 학습자 실행 및 설명; 알고리즘 핵심 해법 제공·직접 수정 포함).
- 목표와 완료 여부: 개발 환경 점검, 설정 비공개 분리, 상대 경로와 Git 실습, venv 생성·확인 수행. W01-A는 그래프 진단 및 독립 구현 미검증으로 진행 중. W01 네트워크 필수 Gate는 미실시.
- 자료 안내: MIT Shell의 What is the shell / Using / Navigating (https://missing.csail.mit.edu/2020/course-shell/), MIT Git의 Snapshots / References / Staging area / Basics (https://missing.csail.mit.edu/2020/version-control/), gitignore DESCRIPTION / NOTES (https://git-scm.com/docs/gitignore), Python 가상환경 12.1~12.2 (https://docs.python.org/3/tutorial/venv.html). 공식 페이지는 튜터가 확인했으나 학습자의 실제 독서·영상 수강 완료는 미확인.
- 구현 및 파일: 학습자가 `labs/w01_git/staging.txt`, `labs/w01_diagnostics/hash_map.py`, `labs/w01_diagnostics/exactly_twice.py` 작성. `hash_map.py` 반환부는 튜터 해법을 적용했고, `exactly_twice.py`의 Counter 대체 집계는 사용자 요청으로 튜터가 직접 수정함. 초안을 독립 구현으로 간주하지 않음.
- 실제 근거: `evidence/w01_diagnostics.md`; Git 연습 커밋 `a7e942d`. 정제 노트는 `notes/shell_paths.md`, `notes/git_basics.md`, `notes/python_venv.md`, `notes/python_collections.md`.
- 실행과 관측: 학습자가 프로젝트 루트/notes에서 `Test-Path`의 True/False를 보고. `git diff -- labs/w01_git/staging.txt`, `git diff --cached -- labs/w01_git/staging.txt`의 실제 출력으로 working version 2 / staged version 1 확인. 이후 `git show HEAD:labs/w01_git/staging.txt`에서 version 2, 해당 파일 diff 출력 없음 확인. 튜터도 HEAD/index/working이 version 2임을 읽기 전용 검증함.
- 실패와 해결: 목록 번호를 포함한 명령은 셸 ParserError가 났고 번호 제거 후 재실행 성공. `git show` 대상 경로를 잘못 입력해 목록을 보았으나 학습자가 오입력을 확인하고 파일 내용을 재확인함. 마지막 줄바꿈 표시와 명령 실패를 구분함.
- 비공개 파일 관리: 튜터가 비공개 설정·환경 기록의 제외/미추적을 검증. 학습자는 `git ls-files` 출력 없음을 보고했으나 `git check-ignore -v` 규칙 줄은 제출하지 않고 다음 단계로 이동함. 제외 규칙과 추적 여부가 별도 검사임을 설명했으며 학습자 재설명은 남음. 실제 장비 정보는 공유 기록에 포함하지 않음.
- 가상환경: 학습자 생성 완료 보고 후 튜터가 활성 venv 여부, 프로젝트 venv 선택, pip 존재, Git 제외, 미추적의 5개 조건을 실제 확인함.
- 알고리즘 테스트: 튜터가 가상환경에서 `runpy.run_path`로 함수를 로드하여 표준입력 테스트 스크립트를 실행(`& ./.venv/Scripts/python.exe -B -`). 원본 hash_map은 해당 실행 4/5, 순서 실패 재현. 수정본은 확대한 6개 사례 6/6. exactly_twice의 Counter 초안은 동작 7/7이지만 사용 금지 조건 위반; 튜터가 일반 dict로 수정 후 같은 7개 사례 7/7. 모든 최종 사례에서 입력 보존 확인. 서로 다른 실행 횟수를 하나의 독립 테스트 총수로 합산하지 않음.
- 학습자 설명: `..`를 root로 혼동했으나 parent 설명 후 `../../config/local.json`을 맞힘. staged version 1 / working version 2 및 재-add 필요성을 설명. venv의 버전 충돌과 requirements 명세를 설명했고 YAML은 도구별 형식, Docker도 의존성 명세가 필요함을 보완. set을 리스트처럼 중복 저장한다고 설명했으나 교정 후 입력 A/B/A에서 seen={A,B}, duplicates={A}라고 답함.
- 남은 이해 확인: PATH/CWD 및 영어 설명, diff 출력 없음이 커밋 완료를 보장하지 않는 이유, ignore와 추적 구분, dict 집계·복잡도의 독립 설명. 독립 재구현은 미검증; 핵심 해법 제공 상태이므로 현 구현의 I는 최대 1. 주간 C/I/V/E 총점은 미평가.
- 미실행: 그래프는 요구사항과 설계 질문만 제시했고 답변·구현·테스트 없음(`not run`). HTTP 요청/404/연결 실패·포트 변경 등 W01 Gate도 `not run`.
- 사용자 학습 방식 변경: 코드 작성 감각 회복을 위해 알고리즘은 튜터 초안·테스트 골격의 핵심 1~2줄 채우기로 시작. 이후 빈칸 범위를 늘리고 독립 재구현을 별도로 평가. 기본 평가 기준은 유지.
- 저장 방식 최종 결정: 키워드 기반 정제 노트 사용. 당일 dev 브랜치를 커밋·push하여 독립 보관하고 main은 그대로 둠. 새 날짜 브랜치는 깨끗한 main에서 생성. 과거 기록 확인을 위한 전환 또는 충돌 검사·main 병합은 사용자 요청 시에만 수행. push가 main 병합을 의미하지 않음을 확인함.
- 다음 시작점: 2026-12-01 계획 — 상대 경로/Git Recall, dict 집계 핵심 1~2줄 채우기와 그래프 초안 실습, 이후 W01-B의 DNS/IP/port/TCP 및 로컬 서버 요청·중단 관측. 계획이며 아직 수행하지 않음.
- PROGRESS.md 변경: W01 IN_PROGRESS, A 진행 중(0/4 완료), PASS 0/13 유지, 미기록 시간과 복습 큐 갱신. 날짜별 독립 브랜치 특성상 이 기록이 main에 자동 누적되지 않음을 명시.
