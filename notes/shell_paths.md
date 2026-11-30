# 셸과 상대 경로

## 핵심 개념

- 터미널은 명령 입력과 출력 인터페이스, 셸은 명령 해석과 프로그램 실행을 담당한다. Bash와 PowerShell은 셸의 예다.
- 외부 실행 파일은 명령 검색 규칙과 PATH의 영향을 받는다. 실제 프로젝트 실행에서는 비공개 설정의 실행 경로를 참조한다.
- 현재 작업 디렉터리(CWD)는 일반적인 상대 파일 경로의 기준이다. 코드 파일이 저장된 위치와 같다고 가정하지 않는다.
- `.`은 현재 위치, `..`는 부모 디렉터리다. 프로젝트 루트와 파일시스템 루트는 구분한다.

## 대화에서 교정한 내용

- 학습자는 상대 경로가 CWD에 따라 실패할 수 있음을 설명했다.
- 처음에는 `..`가 root를 의미한다고 답했다. 부모 디렉터리라는 설명 후, CWD가 `labs/w01`인 가정에서 프로젝트 루트의 설정을 가리키는 경로를 `../../config/local.json`이라고 답했다.
- `Push-Location ./notes`는 CWD 변경이다. PATH에 디렉터리를 추가하는 동작이 아니다.
- 영어 연습 문장: “A relative path is resolved against the current working directory.” 이 문장은 튜터 제공 표현이며 독립 영어 답변으로 평가하지 않는다.

## 실제 관측

학습자는 프로젝트 루트에서 `Test-Path ./config/local.json`이 True, notes로 이동한 뒤 같은 검사가 False였다고 보고했다. 개인 경로는 보관하지 않는다.

## 다음 복습

CWD, PATH, 스크립트 위치의 차이를 새로운 상대 경로 사례로 설명하기.

자료: [MIT Shell — Using / Navigating in the shell](https://missing.csail.mit.edu/2020/course-shell/). 자료 전달과 실제 독서 완료는 구분한다.
