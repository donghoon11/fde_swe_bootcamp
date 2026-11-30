# 13주 실전 압축형 SWE 코스워크

**목표:** Palantir FDSE / OpenAI FDE 지원 준비. 2026-11-30~2027-02-28 (13주). Python·AI 연구 및 자료구조/알고리즘 선행 학습을 전제로 한다. 목표는 2월 말까지 혼자 설계, 개발, 디버깅, 재현 실행, 설명이 가능한 작은 업무용 서비스를 구축하는 것. 컴퓨터공학 전 과목의 대체 과정이나 회사의 공식 채용 평가 기준은 아니다.

## 0. 학습 방식 및 우선순위

- 주 12시간 × 13주 = 계획 156시간. 평일 2~2.5시간씩 4회 + 주말 2~4시간 내 복습/평가 등 일정에 맞춰 조정한다. 예: A/B/C/D 각 2.5h + Gate 2h. 각 세션에서 읽기·직접 구현·테스트를 함께 진행한다.
- **P0(필수):** 아래의 주간 필수 학습 및 게이트. P1(선택): 시간이 남을 때만. 시간이 밀려도 완료 조건을 삭제하지 않고 범위를 줄인다.
- 코딩 테스트는 주 30~60분(위 12시간에 포함), 1~2문제의 복습만 수행. 기존에 잘 푸는 자료구조/알고리즘은 재수강하지 않는다. [NeetCode Roadmap](https://neetcode.io/roadmap) 활용. 그래프·해시·힙·이진 탐색·복잡도 위주. Week 1 진단 결과에 따라 조정한다.
- 강의는 지정된 챕터/절만 공부한다. Harvard SQL 및 Full Stack Open 전체 수료는 요구하지 않는다. Full Stack Open의 Node/MongoDB 백엔드 내용은 이번 과정에서 제외하고 FastAPI/PostgreSQL을 사용한다.
- 공식 문서의 버전과 설치된 라이브러리 버전을 맞춘다. 링크가 바뀌면 공식 문서의 동일 주제를 검색하여 `STUDY_LOG.md`에 대체 링크를 기록한다. 주차 링크는 공식 문서·공개 강의·대표 오픈소스 학습 자료 중심이며, 모든 세부 페이지의 장기 유효성이 보장되는 것은 아니다.
- 각 주차의 독립 설명 질문은 게이트 예시이며 Codex는 이를 변형하여 출제한다. 정답은 사용자 응답 전에 공개하지 않는다. PASS 규칙은 `AGENTS.md` 참고.

## 1. 주차 지도

| 주차 | 날짜 (월–일) | 학습 중심 | 필수 산출물 |
|---|---|---|---|
| W01 | 11/30–12/06 | Web & Network | HTTP 관측 로그, 요청 흐름 그림 |
| W02 | 12/07–12/13 | Backend / FastAPI | 인메모리 REST API |
| W03 | 12/14–12/20 | SQL / Relational DB | PostgreSQL schema + SQL 실습 |
| W04 | 12/21–12/27 | DB Integration / Internals | ORM, migration, transaction, index |
| W05 | 12/28–01/03 | Backend Quality / Security | 테스트, 입력 검증, 접근 제어 실습 |
| W06 | 01/04–01/10 | Browser / JavaScript / TypeScript | 타입이 있는 API client |
| W07 | 01/11–01/17 | React | 부품 조회·등록 UI |
| W08 | 01/18–01/24 | Full-stack Integration | 검사 요청~결과 조회 UI/API/DB |
| W09 | 01/25–01/31 | Docker / CI / Cloud basics | Compose 실행, CI 정의 |
| W10 | 02/01–02/07 | Async / Queue / Reliability | 장시간 검사 비동기 작업 |
| W11 | 02/08–02/14 | System Design | 설계 문서, 용량 추정, 대안 비교 |
| W12 | 02/15–02/21 | Observability / Performance | 부하 시험, 장애 재현, runbook |
| W13 | 02/22–02/28 | FDE Capstone / Interview | 재현 데모, 기술 면접, 최종 평가 |

---

## W01 — Web & Network Fundamentals (11/30–12/06)

**목표:** 브라우저에서 요청을 보내면 어떤 계층을 거쳐 서버에 도달하는지 설명하고, 로컬에서 직접 요청·응답을 관측한다. `localhost`, 포트, URL, HTTP, TCP/IP, DNS, TLS를 구분한다.

### A. 진단 및 로컬 환경 (2.5h)
- 읽기: [MIT Missing Semester](https://missing.csail.mit.edu/) — Shell/Git/Debugging은 모르는 부분만 참조.
- 환경 확인: `python --version`, `git --version`, `node --version`, `npm --version`, `docker --version`, `psql --version` (미설치도 기록). Windows PowerShell에서는 `Get-Command`, `curl.exe` 사용. VS Code/터미널/가상환경 구분.
- 코딩 진단: Hash Map 문제 1개, 그래프/탐색 문제 1개를 풀이하고 복잡도를 설명한다. 초기에는 사용자 요청에 따라 튜터 초안의 핵심 1~2줄을 채우는 연습부터 시작하고 지원 수준을 기록한다. 독립 진단은 이후 별도로 실시하며 기존 통과 기준을 유지한다. 시간 제한을 적용한 진단과 미측정 연습을 구분한다. 별도 알고리즘 입문 강의는 생략.
- 실습: 학습 폴더에 로컬 Git 저장소 및 Python venv 구성(사용자 동의). 실제 버전/누락 사항은 Git 제외 파일 `notes/environment.local.md`에만 기록하고, `notes/environment.md`에는 비식별 안내만 남긴다.

### B. Internet / TCP / DNS / TLS (2.5h)
- 읽기: [MDN How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works), [Cloudflare What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/), [What is TCP/IP?](https://www.cloudflare.com/learning/network-layer/what-is-tcp-ip/), [What is TLS?](https://www.cloudflare.com/learning/ssl/transport-layer-security-tls/).
- 개념: IP, DNS name resolution, port, socket, TCP connection, TLS 인증/암호화, HTTP 계층. HTTP/1.1 및 HTTP/2는 TCP 기반, HTTP/3의 QUIC/UDP는 선택 비교.
- 실습: `nslookup example.com`, `curl.exe -v https://example.com`; 로컬 Python Socket echo 또는 `python -m http.server 8000 --bind 127.0.0.1`을 별도 lab 폴더에서 실행하고 접속한다. 서버 종료 후 연결 실패도 관찰한다.

### C. HTTP / REST / Browser (2.5h)
- 읽기: [MDN Overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview), [HTTP methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods), [HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status).
- 개념: request line, method, path, query string, header, body, status, JSON, statelessness, safe/idempotent method.
- 실습: localhost 서버에 `curl.exe -i` 및 `-v` 요청을 보내고, 브라우저 개발자 도구 Network 탭에서 요청 헤더, 응답 헤더, status, timing을 확인. 존재하지 않는 경로를 요청해 404를 관찰한다.

### D. Network troubleshooting (2.5h)
- 읽기: [Stanford CS144](https://cs144.github.io/) — Internet/TCP 자료가 필요할 때만 참고.
- 실습: `localhost` vs `127.0.0.1`, 올바른 포트 vs 닫힌 포트, 서버 정상 vs 404 응답을 비교한다. Windows `Test-NetConnection localhost -Port 8000` 또는 OS에 맞는 대체 명령. HTTP 오류와 전송 연결 오류를 분리한다.
- 산출물: `notes/w01_network.md`에 DNS→TCP/TLS→HTTP→서버→응답 흐름을 그림/글로 기록하고 `evidence/w01_http.md`에 실제 관측 결과를 정제해 저장한다.

**필수 Gate:** (1) 실제 요청/응답 관측 및 404·연결 실패 차이 설명, (2) URL에서 화면 표시까지 2분 내 그림 없이 설명, (3) 포트 변경 후 올바르게 재접속, (4) HTTP method, body, status를 구분. 질문: DNS와 IP의 관계? HTTPS는 HTTP와 무엇이 다른가? 서버가 실행 중인데 404인 이유는?

P1: TCP 3-way handshake, Wireshark(설치 승인 필요).

---

## W02 — Backend API / FastAPI (12/07–12/13)

**목표:** 프레임워크가 HTTP 요청을 Python 함수에 연결하는 구조를 이해하고 인메모리 API를 구현한다.

### A. HTTP API 및 첫 서버
- 읽기: [FastAPI First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/), [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/), [Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/).
- 실습: venv에서 FastAPI 설치(승인 후), `/health`, `/parts`, `/parts/{id}` 구현. `/docs`에서 요청 실행하고 `curl.exe`로 같은 요청 재현. ASGI/서버/프레임워크의 역할 구분.

### B. Data Contract / Validation
- 읽기: [Request Body](https://fastapi.tiangolo.com/tutorial/body/), [Response Model](https://fastapi.tiangolo.com/tutorial/response-model/), [Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/).
- 실습: Pydantic 모델, `POST /parts`(201), `PATCH`, 없는 ID(404), 잘못된 두께/필수 필드(422). UUID 또는 정수 ID의 결정 근거 기록. OpenAPI의 request/response schema 확인.

### C. Layering and domain logic
- 읽기: [FastAPI Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/), [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/).
- 실습: Router / Service / Repository 또는 간단한 동등 구조를 분리. 저장소는 인메모리 구현; domain function에서 합성 검사 결과 반환. `POST /inspections` 및 조회 구현.

### D. Tests and API design
- 읽기: [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/), [pytest Get Started](https://docs.pytest.org/en/stable/getting-started.html).
- 실습: API 테스트 최소 5개(정상 등록·조회, 검증 오류, 존재하지 않는 ID, 검사). 테스트가 잘못된 코드를 실제로 잡는지 일부러 결함을 넣었다 복원.

**필수 Gate:** (1) 최소 5개 실제 테스트 실행, (2) curl로 201/404/422 재현, (3) API 계약과 domain logic 구분 설명, (4) 사용자 스스로 새 필드 또는 endpoint 추가. 질문: HTTP POST와 Python 함수는 어떻게 연결되는가? API 문서와 서버 코드는 왜 서로 맞아야 하는가?

P1: pagination, PATCH vs PUT, OpenAPI client generation.

---

## W03 — Relational Database & SQL (12/14–12/20)

**목표:** DB를 단순 파일 저장이 아닌 관계, 무결성, 쿼리, 지속성을 가진 시스템으로 이해. ORM을 사용하기 전에 SQL을 직접 쓴다.

### A. Querying
- 읽기: [Harvard CS50 SQL](https://cs50.harvard.edu/sql/) — Lecture 0 Querying, 영상 또는 Notes. [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html) — Getting Started / SQL Language.
- 실습: 설치된 PostgreSQL 사용 또는 Docker가 있으면 로컬 컨테이너로 실행(설치/다운로드 승인). `psql`에서 database, table 생성. `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `COUNT` 사용. 임시 SQLite 허용하되 PostgreSQL 게이트는 나중에 실제 검증해야 함.

### B. Relating / JOIN
- 읽기: [CS50 SQL Lecture 1](https://cs50.harvard.edu/sql/weeks/1/) — primary/foreign key, JOIN, subquery.
- 실습: `parts`, `inspections`, `findings` ERD. INNER/LEFT JOIN, GROUP BY, HAVING으로 부품별 검사 수와 위반 수 구하기. 검사 없는 부품도 반환하는 질의 작성.

### C. Designing / Constraints
- 읽기: [CS50 SQL Lecture 2](https://cs50.harvard.edu/sql/weeks/2/), [PostgreSQL Constraints](https://www.postgresql.org/docs/current/ddl-constraints.html).
- 실습: `schema.sql`, `seed.sql` 생성. PK/FK, UNIQUE, NOT NULL, CHECK 설계. 고아 레코드/잘못된 두께 삽입 실패 확인. 정규화와 중복 저장의 위험 설명.

### D. Writing / SQL practice
- 읽기: [CS50 SQL Lecture 3](https://cs50.harvard.edu/sql/weeks/3/) — INSERT, UPDATE, DELETE, constraints. PostgreSQL 공식 SQL 튜토리얼 Transaction 부분.
- 실습: SQL CRUD 및 JOIN/집계 총 12문제 작성·실행. `labs/w03_sql/`에 재현 가능한 SQL 및 기대 결과 저장. DELETE/UPDATE는 학습 DB 내에서만 실행.

**필수 Gate:** (1) PostgreSQL에 실제로 schema+seed 실행, (2) PK/FK 위반 실험, (3) JOIN/집계 포함 12문제 중 10개 이상 정확, (4) 미지의 요구사항에 맞춰 JOIN 쿼리 직접 작성. 질문: LEFT JOIN은 왜 필요한가? FK와 JOIN은 같은 개념인가? CSV와 관계형 DB의 차이는?

P1: View, CTE, window function.

---

## W04 — Database Integration, Transactions & Indexes (12/21–12/27)

**목표:** API↔DB 연결을 구현하고 트랜잭션·인덱스·실행 계획을 직접 관찰한다.

### A. SQLAlchemy & DB connections
- 읽기: [SQLAlchemy 2.0 Unified Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/) — Engine, Connection, ORM Session, ORM Select/Insert.
- 실습: W02 Repository를 PostgreSQL ORM으로 교체. DB URL은 환경변수에 보관. 세션 lifecycle과 pool 개념 이해. 앱 재시작 후 데이터 유지 확인. 실제 의존성 버전 기록.

### B. Schema migration
- 읽기: [Alembic Tutorial](https://alembic.sqlalchemy.org/en/latest/tutorial.html) — migration environment, create revision, upgrade.
- 실습: 초기 migration을 작성하고 새 학습 DB에서 적용. 컬럼 추가 migration 1개 작성. rollback은 disposable DB에 한정. seed 재현 절차 작성.

### C. Transactions / Isolation
- 읽기: [PostgreSQL Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), [Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html).
- 실습: 검사 행과 finding 행 추가 중 의도적 실패 → rollback 후 불완전 데이터가 없는지 확인. 두 DB 세션으로 동시 읽기/쓰기 및 lock 대기를 간단히 관찰. ACID와 isolation 개념 정리.

### D. Index & query plans
- 읽기: [CS50 SQL Lecture 5](https://cs50.harvard.edu/sql/weeks/5/), [PostgreSQL Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), [Indexes](https://www.postgresql.org/docs/current/indexes.html).
- 실습: 합성 검사 행 10,000~100,000개(PC 성능에 맞춤) 생성, `ANALYZE`, 선택도 높은 query의 `EXPLAIN (ANALYZE, BUFFERS)`를 인덱스 전후 비교. 계획이 바뀌지 않아도 원인 설명. 실측 시간만 기록.

**필수 Gate:** (1) 실제 DB 사용 API 및 재시작 후 데이터 유지, (2) 새 DB에서 migration 성공, (3) rollback 확인, (4) EXPLAIN 전후 실제 계획·trade-off 설명. 질문: ORM이 SQL을 없애는가? 인덱스는 왜 모든 컬럼에 만들면 안 되는가? commit과 rollback의 역할은?

P1: [CMU 15-445](https://15445.courses.cs.cmu.edu/) 인덱스/쿼리 실행 강의 발췌.

---

## W05 — Backend Quality, Authentication & Security (12/28–01/03)

**목표:** API가 정상 입력 외에도 안전하게 작동하도록 자동 검증. 인증과 권한, CORS를 구별한다.

### A. Tests / fixtures
- 읽기: [pytest fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html), [FastAPI Testing](https://fastapi.tiangolo.com/tutorial/testing/).
- 실습: unit vs API integration tests 구분. test DB를 별도로 두고 DB 격리 fixture 구성. 정상, 실패, 경계, rollback 포함 테스트 추가.

### B. Authentication & Authorization
- 읽기: [FastAPI Security First Steps](https://fastapi.tiangolo.com/tutorial/security/first-steps/), [OAuth2 with Password and Bearer](https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/), [OWASP API Security](https://owasp.org/www-project-api-security/).
- 실습: 로컬 테스트용 bearer token 또는 공식 라이브러리를 활용한 간단한 사용자 인증. role 또는 리소스 소유권 기반 권한 확인. 401/403/정상 결과 재현. 직접 암호 알고리즘 만들지 않기. 실제 운영 OAuth 구현은 비범위.

### C. CORS / secrets / security basics
- 읽기: [FastAPI CORS](https://fastapi.tiangolo.com/tutorial/cors/), [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS), [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).
- 실습: 특정 로컬 frontend origin 허용. CORS preflight의 요청·응답 헤더 확인. `.env.example` 및 `.gitignore` 확인. 파라미터 바인딩과 문자열 연결 SQL 위험 비교(로컬 합성 데이터만).

### D. Code review & debugging
- 읽기: [Software Engineering at Google](https://abseil.io/resources/swe-book) — Testing Overview/Code Review 중 필요 절.
- 실습: 예외와 로그, 의존성 정리. 의도적 실패 1개 테스트로 잡고 수정. 새 API를 작성하기보다 기존 서비스 품질 개선.

**필수 Gate:** (1) 정상/실패/권한/DB 통합 테스트 포함 최소 10개 실제 실행 및 결과 기록, (2) 401과 403 실제 재현, (3) CORS와 인증의 차이 설명 및 preflight 확인, (4) 비밀값 미커밋 확인. 질문: 프론트에서 버튼을 숨기는 것만으로 권한이 보장되는가? 단위 테스트와 통합 테스트는 어떤 차이가 있는가?

P1: JWT 만료, refresh token 개념, rate limiting.

---

## W06 — Browser, JavaScript & TypeScript (01/04–01/10)

**목표:** 브라우저가 Python 서버에 요청하는 코드의 작동 원리를 이해하고 작은 타입 기반 API client를 작성한다.

### A. HTML / CSS / DOM
- 읽기: [MDN Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) — HTML/CSS/DOM 기초만.
- 실습: 입력 폼, 버튼, 리스트, 상태 표시 영역을 가진 단일 HTML 페이지. DOM 이벤트로 리스트 변경.

### B. JavaScript / async
- 읽기: [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) — functions, objects, promises. [Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
- 실습: JSON 읽기, map/filter, fetch로 W02 API 호출. Promise, async/await, try/catch. fetch는 HTTP 404/500에서 자동 reject되지 않는다는 점을 `response.ok`로 검증. Network 탭에서 요청 확인.

### C. TypeScript
- 읽기: [TypeScript Handbook — The Basics](https://www.typescriptlang.org/docs/handbook/2/basic-types.html), [Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html), [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).
- 실습: `Part`, `Inspection`, `InspectionStatus` 타입 작성. 타입 오류 및 런타임 JSON 불일치의 차이 확인. `any` 남발 금지.

### D. API client / local build tools
- 읽기: [Vite Getting Started](https://vite.dev/guide/), [Full Stack Open Part 2 — Getting data from server](https://fullstackopen.com/en/part2/getting_data_from_server/).
- 실습: Node/npm, package.json/lockfile, dev server vs build 구분. 타입 있는 `getParts`, `createPart` 함수 작성하고 오류 처리. API base URL 환경설정 분리(프론트 번들에 비밀값 넣지 않기).

**필수 Gate:** (1) 브라우저에서 실제 GET/POST 호출, (2) 비정상 HTTP 응답과 네트워크 실패 구분 처리, (3) TypeScript typecheck 통과, (4) DevTools로 요청 흐름 설명. 질문: JS가 어디서 실행되는가? TypeScript가 런타임 데이터를 자동 검증하는가? `await`가 서버의 작업까지 동기화하는가?

P1: AbortController, event loop/microtask 심화.

---

## W07 — React & State Management (01/11–01/17)

**목표:** React로 실제 사용자 업무 흐름을 만드는 데 필요한 최소한의 컴포넌트·상태·폼·API 연동 역량 확보.

### A. Components / props
- 읽기: [React Quick Start](https://react.dev/learn), [Full Stack Open Part 1](https://fullstackopen.com/en/part1) — introduction to React.
- 실습: `PartList`, `PartCard`, `PartForm` 컴포넌트. props와 state 차이 설명. 고정 샘플 데이터부터 표시.

### B. State / forms
- 읽기: [React Managing State](https://react.dev/learn/managing-state), [Full Stack Open Part 2](https://fullstackopen.com/en/part2) — forms, rendering collections.
- 실습: controlled input, 사용자 입력 검증, 리스트 추가/업데이트. 배열 state 직접 mutation 금지.

### C. Server data
- 읽기: [React Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects), [Full Stack Open — Getting data from server](https://fullstackopen.com/en/part2/getting_data_from_server/).
- 실습: 실제 FastAPI에서 목록 가져오기, 등록 후 refresh, loading/empty/error 표시. Effect cleanup 또는 outdated response 방지의 필요 설명.

### D. Small UI feature
- 실습: 부품 선택, 검사 요청 버튼, 결과 출력. 1개 컴포넌트를 독립적으로 리팩터링. 사용자 관점에서 3개 시나리오 수동 점검. [React Learn](https://react.dev/learn)에서 부족한 주제 보충.

**필수 Gate:** (1) React UI에서 실제 DB-backed 부품 조회·등록, (2) loading/empty/error 구분, (3) state와 props의 차이 설명, (4) 요구 변경(필터 또는 정렬)을 혼자 구현. 질문: React가 왜 다시 렌더링되는가? 언제 Effect가 필요한가? 버튼 클릭과 서버 응답의 관계는?

P1: Router, reusable custom hook. Redux/Next.js는 이번 과정 비범위.

---

## W08 — Full-stack Integration (01/18–01/24)

**목표:** 브라우저→API→DB→응답→UI까지 end-to-end 데이터 흐름을 한 사람이 구현하고 디버깅한다.

### A. Workflow integration
- 읽기: [Full Stack Open Part 2](https://fullstackopen.com/en/part2) — server interaction, errors; [React State](https://react.dev/learn/managing-state).
- 실습: 부품 등록→검사 요청→결과/이력 조회. DB에서 실제 기록 확인. 검사 실패 이유 및 메시지를 UI에 표시.

### B. Error / access control
- 읽기: W05 CORS/권한 자료 복습. [MDN Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
- 실습: 잘못된 입력, 401/403, 404, API offline 처리. frontend 인증 실습 시 테스트용 토큰만 사용하고 운영 수준 인증 구현으로 주장하지 않는다.

### C. End-to-end testing
- 읽기: [Playwright Introduction](https://playwright.dev/docs/intro), [Playwright Writing Tests](https://playwright.dev/docs/writing-tests).
- 실습: 브라우저에서 등록→검사→조회 E2E 테스트 1개 이상. 설치 제약으로 자동화 불가 시 스크린샷 없는 수동 재현 로그와 명령을 기록하고 자동화는 미검증으로 표기.

### D. Trace a request
- 실습: UI 이벤트, HTTP 요청, API 함수, DB transaction, response, React state 변화의 각 파일 위치/호출 경로를 따라간다. `notes/w08_flow.md`에 sequence diagram 작성. UI 오류 1개를 DevTools 및 서버 로그로 해결.

**필수 Gate:** (1) 정상 end-to-end 흐름 실제 실행, (2) 잘못된 입력/서버 중단을 UI에서 검증, (3) 최소 한 개 E2E 자동 테스트 실행 또는 환경상 미실행 명시 후 재평가, (4) 새로운 필드의 변경이 UI/API/DB에 미치는 영향 설명. 질문: 프론트에서 데이터가 보이지 않을 때 어디부터 확인하는가? OpenAPI 계약을 바꾸면 어떤 파일이 영향받는가?

P1: File upload, optimistic update. 실제 CAD 파일 처리 생략.

---

## W09 — Docker, CI & Deployment Basics (01/25–01/31)

**목표:** 로컬 개발 환경에 의존하지 않는 재현 가능한 실행 및 자동 테스트 환경을 갖춘다.

### A. Images & containers
- 읽기: [Docker Get Started](https://docs.docker.com/get-started/), [Docker build concepts](https://docs.docker.com/build/concepts/overview/).
- 실습: backend Dockerfile 작성, image와 container 구분, build/run/stop/logs. host/container 포트 구분. 실제 Docker 사용 가능 여부 먼저 확인. Windows 설치 또는 WSL 설정은 승인 후.

### B. Docker Compose
- 읽기: [Docker Compose Quickstart](https://docs.docker.com/compose/gettingstarted/), [Networking in Compose](https://docs.docker.com/compose/how-tos/networking/).
- 실습: API + frontend + PostgreSQL의 compose 구성. container DNS service name, network, volume, health check. DB 포트 공개 최소화. seed/migration 실행 방법 문서화.

### C. CI pipeline
- 읽기: [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart), [Full Stack Open Part 11 — CI/CD](https://fullstackopen.com/en/part11).
- 실습: backend pytest, frontend typecheck/build를 CI workflow로 작성. GitHub 사용 승인 및 원격 저장소가 있으면 실행. 없다면 로컬 동일 명령 검증, remote CI not run 표시. CD(실제 배포)와 CI의 차이 설명.

### D. Deployment architecture
- 읽기: [Cloud Run Python Quickstart](https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service) — 개념만. [Docker Compose](https://docs.docker.com/compose/) 복습.
- 실습: localhost 배포와 public cloud 차이(도메인/TLS/LB/env/managed database) 그림 작성. 클라우드 사용은 선택, 요금과 보안 때문에 기본 로컬. `docker compose up --build` 또는 문서화된 동등 명령으로 재실행.

**필수 Gate:** (1) Compose로 앱 및 DB 실행/데이터 유지 검증, (2) 새 환경 재현 절차, (3) 테스트·빌드 CI 정의와 로컬 명령 실행, 원격 실행 여부 명시, (4) container network/volume/port 설명. 질문: 컨테이너가 삭제될 때 데이터가 남는 이유는? CI 성공이 배포 성공을 의미하는가?

P1: 무료/예산 제한 계정의 실제 클라우드 배포(명시적 승인 필요).

---

## W10 — Asynchronous Processing, Queues & Reliability (02/01–02/07)

**목표:** 장시간 걸리는 검사/AI 요청을 API 응답과 분리하고 실패, 재시도, 중복 처리 문제를 이해한다.

### A. Concurrency fundamentals
- 읽기: [FastAPI async / await](https://fastapi.tiangolo.com/async/), [Python asyncio](https://docs.python.org/3/library/asyncio.html), [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) — Threads / Locks 발췌.
- 실습: sleep 기반 I/O mock의 순차/동시 처리 비교. CPU-bound 처리와 I/O-bound 처리 차이, async가 CPU 연산을 자동 가속하지 않는 이유 설명.

### B. Worker & Queue
- 읽기: [Celery Introduction](https://docs.celeryq.dev/en/stable/getting-started/introduction.html), [Redis Documentation](https://redis.io/docs/latest/).
- 실습: 별도 Python worker와 Redis/Celery를 Compose에 추가(또는 동등 단순 대안). 모의 검사에 지연 삽입. `POST /inspections`는 202와 ID를 먼저 반환, DB에 queued/running/succeeded/failed 기록. UI는 polling으로 상태 확인.

### C. Failure / Retry / Idempotency
- 읽기: [Celery Tasks](https://docs.celeryq.dev/en/stable/userguide/tasks.html) — retry/idempotency 부분, [AWS Builders Library — Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).
- 실습: timeout/worker 실패 모의, retry 횟수 제한, 동일 idempotency key 재전송 시 중복 결과 방지. 작업 전달과 DB 저장 사이 장애 가능성 기록. exactly-once를 보장한다고 주장하지 않기.

### D. Integrate & measure
- 실습: 동기 검사 응답과 비동기 job 접수 응답의 실제 시간 차이, queue에 5개 요청, 정상/실패 상태 및 UI 확인. worker 중지/재시작 시 동작과 한계 기록.

**필수 Gate:** (1) 장시간 작업에 202 + job ID 반환 및 완료 조회, (2) 정상/실패 작업 실제 재현, (3) 중복 요청 테스트, (4) async와 queue의 역할, retry의 부작용 설명. 질문: HTTP 요청이 끝났는데도 worker가 실행되는 이유는? worker가 죽으면 무엇이 발생하는가?

P1: dead-letter queue, transactional outbox, exponential backoff + jitter.

---

## W11 — System Design & Architectural Trade-offs (02/08–02/14)

**목표:** 소프트웨어 구조를 요구사항 및 병목으로부터 설계한다. 컴포넌트 이름을 외우기보다 도입 조건과 trade-off를 설명한다.

### A. Requirements & estimation
- 읽기: [System Design Primer](https://github.com/donnemartin/system-design-primer) — Performance vs scalability, Latency vs throughput, System design interview approach.
- 실습: 합성 고객 요구사항 예시: 100명의 사용자, 하루 1,000건 검사, 건당 처리 10초(모두 가정). peak RPS/평균 RPS, 동시 작업, 스토리지, worker 수를 단위와 함께 계산. 실제 측정값과 가정 분리. Little's Law 직관 이해.

### B. Scalability / LB / cache
- 읽기: Primer — DNS, Load balancer, Reverse proxy, Cache, Asynchronism.
- 실습: 현재 단일 API와 worker에서 각각 bottleneck을 추정. 여러 API instance/worker 확장 설계. cache key, TTL, invalidation, stale data 위험을 제조 검사 결과 사례로 설명.

### C. DB scaling / consistency
- 읽기: Primer — SQL vs NoSQL, Replication, Sharding, CAP theorem; [CS50 SQL Lecture 6](https://cs50.harvard.edu/sql/weeks/6/).
- 실습: 단일 PostgreSQL, read replica, sharding 비교. 네트워크 분할 상황의 일관성/가용성 선택. 기존 서비스는 단일 DB 유지: 어떤 규모에서 바꿀지 설명. CAP를 단순 평상시 C/A 선택으로 오해하지 않기.

### D. Architecture review / FDE scenario
- 실습: `notes/design.md` 작성. 1) functional/non-functional requirements, 2) architecture + request sequence, 3) API and schema, 4) estimation, 5) bottlenecks & failure, 6) alternatives/security. modular monolith vs microservices, sync vs async, SQL vs NoSQL의 trade-off를 1문단씩 기록.
- 모의 질문: 사용자가 100배가 되었을 때 어떤 컴포넌트부터 변경하는가? 응답 지연이 DB 때문인지 worker 때문인지 어떻게 확인하는가?

**필수 Gate:** (1) 2~4페이지 수준의 기술 설계 Markdown, (2) 단위가 있는 규모 추정 및 가정, (3) 최소 3개 trade-off 및 선택 근거, (4) 새로운 설계 조건 1개에 대해 15분 구두/텍스트 설계. 단순 도식만 그려서는 통과하지 않는다.

P1: [Designing Data-Intensive Applications](https://dataintensive.net/) — replication, partitioning 관련 부분(도서 접근 가능할 때).

---

## W12 — Observability, Performance & Incident Handling (02/15–02/21)

**목표:** 프로그램이 작동한다는 사실을 넘어, 서비스 상태를 관찰하고 실패를 진단하며 개선 근거를 제시한다.

### A. Logging & request tracing
- 읽기: [Google SRE Book](https://sre.google/sre-book/table-of-contents/) — Chapter 4 Service Level Objectives, Chapter 6 Monitoring Distributed Systems. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) — 신호(Logs/Metrics/Traces) 개념.
- 실습: request/job ID, duration, status가 포함된 정제된 구조 로그. 민감값 미기록. API→worker→DB 상태를 ID로 추적.

### B. Load testing
- 읽기: [Locust Documentation](https://docs.locust.io/en/stable/) — Quickstart, writing tests.
- 실습: loopback의 본인 서비스만 대상으로 1/5/10명 등 작은 부하 실행. latency p50/p95, throughput, error rate, queue wait time 중 가능한 지표 측정. 워밍업·샘플 수·환경 기록. 미계측 값은 `not measured`.

### C. Failure drills / recovery
- 읽기: [Google SRE Book](https://sre.google/sre-book/table-of-contents/) — Chapter 12 Effective Troubleshooting, Chapter 15 Postmortem Culture.
- 실습: disposable 환경에서 worker 중지, API DB 연결 실패 중 2개를 재현하고 증상/원인/복구 확인. 데이터 손실 가능성 설명. 한 가지 병목 개선 시 전후 조건 동일하게 측정.

### D. Runbook & final verification
- 실습: `notes/runbook.md` 작성 (시작/정지, health, 로그, 장애, 복구, 백업 개념). 실측 지표에 기반한 교육용 SLO 목표를 정의하되 production SLA로 주장하지 않음. `evidence/w12_report.md`에 실제 측정과 제한 기록.

**필수 Gate:** (1) 로컬 부하 시험 실제 결과 기록, (2) 실패 시나리오 2개 및 복구 확인, (3) latency/throughput/error rate와 SLI/SLO 차이 설명, (4) runbook으로 재현 가능한 운영 절차. 질문: p95가 무엇이며 평균과 왜 다른가? 로그만으로 성능 저하 원인을 파악할 수 있는가?

P1: Prometheus/OpenTelemetry SDK, 대시보드. 복잡한 인프라 설치는 시간 부족 시 생략.

---

## W13 — FDE Capstone & Interview (02/22–02/28)

**목표:** 개발 결과를 사용자 문제 및 업무 성과 관점에서 설명하고, 기술 면접에서 설계·구현·디버깅 역량을 증명한다.

### A. Capstone cleanup / reproducibility
- 읽기: `PROJECT_SPEC.md`, W09–W12 산출물 복습.
- 실습: 깨끗한 로컬 환경 또는 새로운 학습용 checkout에서 실행 절차 검증. 전체 테스트·typecheck·build 실행. 실패를 숨기지 않고 known limitations 기록. 실제 CI 실행 여부 및 미검증 영역 정리.

### B. FDE problem framing / portfolio
- 읽기: [Palantir Careers](https://www.palantir.com/careers/), [Palantir Getting Hired](https://www.palantir.com/careers/getting-hired/), [OpenAI Careers](https://openai.com/careers/), [OpenAI Interview Guide](https://openai.com/interview-guide/). 채용 직무 요구사항은 변할 수 있으니 지원 전 재확인.
- 실습: `notes/fde_case.md` 작성: 고객 문제, 기존 업무, 요구사항, 설계, implementation, 검증, KPI, 가정과 한계. 실제 고객 배포/사용률이 없으면 PoC라고 명시. 고객 데이터 사용 금지.
- 선택 읽기: [Palantir Foundry Ontology overview](https://www.palantir.com/docs/foundry/ontology/overview/), [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling), [OpenAI Evaluation Best Practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices). 기존 AI 역량을 연결하는 확장 방향만 정리(필수 구현 아님).

### C. Mock interviews
- Coding 30분: 기존 강점 진단용 1문제(자료구조/그래프).
- Debugging 30분: 잘못된 endpoint, DB constraint, CORS 중 하나를 실제 로그로 해결.
- System design 45분: 제조 검사/AI 서비스의 규모 증가, 비동기 처리, 보안 및 실패 복구 설계.
- Behavioral/FDE 30분: 모호한 고객 요구를 구체화, 실패 경험과 의사결정, PoC 성공 기준. 실제 경험과 가상의 케이스를 구분.
- 영어로 2분 프로젝트 설명과 5분 아키텍처 설명 연습.

### D. Final evaluation & gap map
- `PROGRESS.md` 전 주차 게이트 재검토. 미통과 필수 영역은 `REVIEW` 또는 `BLOCKED`로 남긴다. `notes/final_assessment.md`에 지원 역량 매트릭스, 증거 파일, 부족한 영역 및 이후 학습 계획 기록.
- 최종 데모: 부품 등록→비동기 검사→결과 확인→오류 재현→로그 확인. 실행한 결과만 보고.

**필수 Gate:** (1) 재현 가능한 demo 및 실행 절차 실제 검증, (2) 전 주차 증거 검토와 누락 표시, (3) System Design/FDE case 면접 각 1회 실제 답변 후 평가, (4) 기술 영어 설명 및 부족한 역량 기록. 전체 코스 완료는 13개 Gate 모두 PASS일 때만 기록한다.

---

## 2. 일정이 밀릴 경우의 압축 규칙

1. 알고리즘 복습, P1, UI 디자인, 클라우드 공개, AI 추가 구현부터 줄인다.
2. 네트워크 관측, 직접 SQL, API+DB, React 기본, full-stack 흐름, 테스트/실패 재현, system design의 필수 게이트는 남긴다.
3. Docker/Celery 설치가 어려우면 로컬 대안 구현으로 학습을 진행하고 실제 기술 검증 여부는 별도로 기록한다. 불가능한 실습을 했다고 표시하지 않는다.
4. 주간 게이트에 실패하면 다음 주 시작에 보완 세션을 배치한다. 휴일·연구 일정은 실제 시간 기록에 반영하고 2월 말 최종평가에서 남은 항목을 정직하게 표시한다.

## 3. 2월 말에 확인할 수 있어야 하는 질문

- 네트워크: DNS, IP, port, TCP, TLS, HTTP가 어떻게 연결되는가? 실제 연결 오류를 어떻게 진단하는가?
- 백엔드: HTTP 요청에서 validation, business logic, DB transaction까지 어떻게 진행되는가?
- DB: 관계 모델, constraint, JOIN, transaction, index, execution plan의 역할은?
- 프론트엔드: 브라우저, JavaScript/TypeScript, React state, API 요청 및 실패 처리는 어떻게 연결되는가?
- 시스템: 어떤 이유로 queue/cache/LB/replication을 도입하는가? 무엇을 측정한 후 확장할 것인가?
- SWE: 다른 사람이 코드를 실행, 테스트, 디버깅할 수 있는가? 실패를 어떻게 예방/복구하는가?
- FDE: 고객의 불명확한 문제를 요구사항과 검증 가능한 업무 성과로 바꾸고 솔루션의 한계를 설명할 수 있는가?
