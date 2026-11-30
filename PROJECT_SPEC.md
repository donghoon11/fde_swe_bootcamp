# 누적 실습 프로젝트 — Engineering Inspection Workbench

## 목적

가상의 제조 엔지니어가 부품 정보를 등록하고, 검사 작업을 요청하며, 결과와 이력을 확인하는 작은 업무용 시스템. FDE형 문제 정의와 SWE 기본기를 연결한다. **실제 CAD/AI 기능은 필수가 아니다.** 합성 부품 메타데이터와 단순한 결정론적 검사를 사용해 소프트웨어 구조에 집중한다. 제조 규칙은 교육용 가정이며 실제 제조 적합성을 보장하지 않는다.

## 사용자 스토리 및 최소 기능

- 엔지니어: 부품의 이름, 두께(mm), 재질 등 등록/조회; 교육용 검사 요청.
- 검사 담당자: 진행 상태 및 위반 이유 확인; 과거 검사 결과 조회.
- 운영자: 실패 원인 추적, 작업 재시도, 서비스 상태 확인.
- 합성 규칙 예: 입력 두께가 양수인지 확인하고, 예시 임계값을 벗어나는 경우 교육용 경고를 반환한다. 동일 입력에 대해 결정론적 결과를 반환한다.

## 데이터 모델 (초안)

| 엔터티 | 핵심 필드 |
|---|---|
| parts | id PK, name, thickness_mm, material, created_at |
| inspections | id PK, part_id FK, status, idempotency_key UNIQUE (Week 10), created_at, finished_at |
| findings | id PK, inspection_id FK, rule_code, severity, message |
| users (선택 또는 Week 5 간단 구현) | id PK, username UNIQUE, role, password_hash (로그인 구현 시) |

- 관계: Part 1:N Inspection 1:N Finding. FK, NOT NULL, CHECK 제약으로 데이터 무결성을 보장한다.
- 처음에는 인메모리 API, Week 3 PostgreSQL 스키마, Week 4 ORM 및 마이그레이션으로 교체한다.
- 초기 동기 검사는 Week 10에서 장시간 비동기 작업으로 변경한다. 상태는 `queued → running → succeeded | failed`. 재시도 및 실패 정책 명시.
- 실제 코드 구조와 계약을 변경할 때는 `notes/adr/`에 이유를 짧게 기록한다.

## API 계약 (목표; 단계적으로 구현)

| Method | Path | 응답/의미 |
|---|---|---|
| GET | /health | 200, 서비스 생존 확인 |
| POST | /parts | 201, 새 부품 |
| GET | /parts | 200, 필터/페이지네이션 선택 |
| GET | /parts/{id} | 200 또는 404 |
| PATCH | /parts/{id} | 200 또는 404, 입력 검증 |
| POST | /inspections | Week 2–9는 201 동기 결과, Week 10부터 202 + job ID |
| GET | /inspections/{id} | 200, status + findings 또는 404 |
| GET | /parts/{id}/inspections | 200, 해당 부품 검사 이력 |

- 요청 검증 오류 422, 없는 리소스 404, 인증 실패 401, 접근 금지 403 등 구분. 중복 처리 정책은 409 또는 기존 작업 반환 중 하나를 선택하고 문서화한다.
- `GET`은 의도된 데이터 변경을 하지 않는다. `POST /inspections` 재전송 시 중복 검사 방지는 Week 10에서 다룬다.
- 토큰 또는 간단한 인증 실습은 로컬 교육용이다. 직접 암호 알고리즘을 만들지 않고 공식 라이브러리를 사용. 실제 운영 인증은 별도 검토 필요.

## 최종 목표 아키텍처

```mermaid
flowchart LR
  U[Engineer / Browser] --> F[React + TypeScript]
  F -->|HTTP JSON| A[FastAPI]
  A --> D[(PostgreSQL)]
  A --> Q[Redis task queue]
  Q --> W[Python worker]
  W --> D
  A --> L[Logs / metrics]
  W --> L
```

처음부터 모든 요소를 만들지 않는다. 로컬 단일 서버와 PostgreSQL부터 시작한다. Docker Compose는 Week 9, 별도 worker와 queue는 Week 10에 도입한다. Celery 또는 동등한 단순 큐를 선택하되 시간 부족 시 DB 기반 로컬 작업 처리로 최소 구현하고 차이를 설명한다.

## 최종 산출물 체크리스트

- [ ] `app/`의 API, DB migration, UI, 검사를 수행하는 worker 코드
- [ ] 합성 seed 데이터 및 재현 가능한 실행 절차 (`APP_README.md` 또는 `app/README.md`)
- [ ] 자동화 테스트: 정상, 입력 오류, 없는 리소스, 권한 오류(구현 시), DB 무결성, 중복 작업, 실패 재현
- [ ] Docker Compose로 로컬 재현 실행 및 테스트 명령
- [ ] CI 워크플로 정의 및 실제 실행 상태(실행 불가 시 명시)
- [ ] `notes/design.md`: 요구사항, 아키텍처, API, DB, 병목, trade-off, 규모 추정 가정
- [ ] `notes/runbook.md`: 시작/정지, 장애 진단, 복구, 로그, 한계
- [ ] `evidence/`: 실제 테스트, 부하 실험, 장애 시나리오 결과 (민감 정보 제거)
- [ ] `notes/fde_case.md`: 고객 문제, 업무 흐름, 성공 지표, 실제 검증된 사실 vs 가정 구분

## 비범위

실제 CAD 업로드/3D 뷰어/형상 편집, Kubernetes, 여러 마이크로서비스, 고가 클라우드, 실제 기업 데이터, 실제 제조 인증은 제외. OpenAI API 및 Palantir Foundry 연동도 선택 항목으로만 남긴다.
