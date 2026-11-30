# 학습 진도 및 검증 대시보드

> Codex: 이 파일은 현재 상태를 나타내는 단일 진도 원장이다. `STUDY_LOG.md`의 실제 기록 및 테스트/코드/답변 근거로만 갱신한다. 목표일 2027-02-28. 날짜 경과/자료 링크 전달/코드 자동 생성만으로 완료 표시 금지.

## 현재 요약

- 상태 갱신일: 2026-11-30
- 목표 기간: 2026-11-30 ~ 2027-02-28
- 주간 계획: 12h / 총 156h
- 실제 누적 학습시간: 미집계 (시간 미기록 1세션; 임의 추정 없음)
- PASS: 0 / 13 (0%)
- 진행 중: W01-A 환경·Git·Python 및 알고리즘 진단
- 미통과 또는 보완: set/dict·Git 개념 재확인, 독립 구현 미검증, 그래프 진단 미실시
- 다음 행동: 초안의 핵심 1~2줄 채우기로 dict 복습 → 그래프 탐색 실습 → W01-B 인터넷/네트워크
- 일정 위험: 첫 세션으로 평가 근거 부족. 알고리즘 보완은 짧게 진행하고 네트워크 등 필수 영역을 우선한다.
- 기록 방식: 날짜 브랜치별 독립 보관. 이 대시보드는 해당 브랜치의 상태이며 다른 브랜치 기록은 자동 합산하지 않는다.

## 주간 게이트

상태: NOT_STARTED / IN_PROGRESS / REVIEW / BLOCKED / PASS. C=개념, I=직접 구현, V=검증/디버깅, E=설명/설계. 각 0–3점, 총 12점. PASS: 총 9 이상 + 모든 항목 최소 2점 + 해당 필수 Gate 증거 확인. 미평가는 `—`로 표시. 시간은 실제 확인된 값만 기입.

| Week | 기간 | 학습 주제 | A/B/C/D 진행 | 상태 | C/I/V/E | /12 | 실제 h | 핵심 증거 / 보완 |
|---|---|---|---|---|---|---:|---:|---|
| W01 | 11/30–12/06 | Network & HTTP | 0/4 (A 진행 중) | IN_PROGRESS | — | — | 미기록 | 환경·Git 확인, hash_map 6/6, exactly_twice 7/7; assisted. 그래프 및 W01 네트워크 Gate 미검증. evidence/w01_diagnostics.md |
| W02 | 12/07–12/13 | Backend & REST | 0/4 | NOT_STARTED | — | — | — | — |
| W03 | 12/14–12/20 | SQL & DB model | 0/4 | NOT_STARTED | — | — | — | — |
| W04 | 12/21–12/27 | ORM, transaction, index | 0/4 | NOT_STARTED | — | — | — | — |
| W05 | 12/28–01/03 | Testing & security | 0/4 | NOT_STARTED | — | — | — | — |
| W06 | 01/04–01/10 | JavaScript & TypeScript | 0/4 | NOT_STARTED | — | — | — | — |
| W07 | 01/11–01/17 | React | 0/4 | NOT_STARTED | — | — | — | — |
| W08 | 01/18–01/24 | Full-stack integration | 0/4 | NOT_STARTED | — | — | — | — |
| W09 | 01/25–01/31 | Docker & CI | 0/4 | NOT_STARTED | — | — | — | — |
| W10 | 02/01–02/07 | Async & queue | 0/4 | NOT_STARTED | — | — | — | — |
| W11 | 02/08–02/14 | System design | 0/4 | NOT_STARTED | — | — | — | — |
| W12 | 02/15–02/21 | Observability & reliability | 0/4 | NOT_STARTED | — | — | — | — |
| W13 | 02/22–02/28 | Capstone & interview | 0/4 | NOT_STARTED | — | — | — | — |

## 역량별 평가 (미평가)

| 역량 | 현재 수준(0–3/미평가) | 근거 | 다음 보완 |
|---|---|---|---|
| Network / HTTP | 미평가 | — | — |
| Backend / API | 미평가 | — | — |
| SQL / DB internals | 미평가 | — | — |
| JavaScript / TypeScript / React | 미평가 | — | — |
| Testing / Debugging / Security | 미평가 | Git diff 관측, 제외/추적 분리 학습, 튜터 실행 테스트 확인 | 실패 원인과 테스트 결과를 직접 설명하는지 재확인 |
| Docker / CI / Deployment | 미평가 | — | — |
| Queue / Concurrency | 미평가 | — | — |
| System Design / Trade-offs | 미평가 | — | — |
| Reliability / Observability | 미평가 | — | — |
| FDE / Technical English | 미평가 | CWD 관련 영어 설명을 시도했고 parent/root 및 표현 교정 | 영어 한 문장으로 동작 원리 재설명 |
| Algorithms (maintenance) | 미평가 (독립 구현 미검증) | hash_map 반환부 해법 제공, exactly_twice 튜터 직접 수정; 현 구현의 I는 최대 1 | 핵심 1~2줄 채우기 → 블록 구현 → 독립 재구현, 그래프 진단 |

## 복습 및 재평가 큐

| 주차/개념 | 부족한 점 | 재실습/질문 | 예정 또는 다음 세션 | 결과/근거 |
|---|---|---|---|---|
| W01 / 상대 경로·Git | parent/root, CWD/PATH, diff 없음과 commit 완료 구분 | 상대 경로 변형과 staged/working 상태 예측 | 다음 세션 Recall | 답변 교정 및 실제 파일/커밋 확인; 간격 복습 필요 |
| W01 / set·dict | set 중복 저장·순서와 membership 혼동; 빈도 집계 직접 구현 미검증 | dict 집계 1~2줄 채우기, 상태 설명 후 독립 변형 | 다음 세션 보완 | 두 함수 테스트 통과, 핵심 구현 도움 있음 |
| W01 / 그래프 | 설계 질문 미응답, 구현 없음 | 탐색 초안의 방문 처리·거리 갱신 빈칸 및 순환/단절 테스트 | 다음 세션 보완 | not run |
| W01 / 네트워크 | B/C/D 및 필수 Gate 미실시 | DNS/IP/port/TCP와 로컬 HTTP 서버 요청·중단 관측 | W01-A 보완 후 | not run |

## 주간 점검 기록 템플릿 (점검 때 복사하여 아래에 추가)

### YYYY-MM-DD — Wxx Gate
- 검증한 필수 기준:
- 실제 실행한 명령 / 테스트 결과:
- 학습자 답변 요약 및 틀린 개념:
- C/I/V/E 및 총점:
- 근거 파일 또는 commit:
- 판정 (PASS / REVIEW / BLOCKED):
- 재평가 항목 및 다음 세션:

## 최종 확인

- [ ] 13주 필수 게이트 통과 (누락 별도 표시)
- [ ] 재현 가능한 full-stack PoC 및 실행 문서
- [ ] 실제 테스트/부하/장애 검증 기록
- [ ] 기술 설계 문서 및 운영 runbook
- [ ] FDE case study 및 영어 기술 설명
- [ ] 최종 부족 역량 분석 (`notes/final_assessment.md`)
