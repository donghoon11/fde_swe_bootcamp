# Git과 공유 파일 관리

## 작업 파일, 스테이징, 커밋

- `git add`는 실행 시점의 파일 내용을 스테이징 영역(index)에 준비한다.
- 이후 파일을 수정하면 작업 파일(working tree)과 스테이징 내용이 달라질 수 있다.
- `git diff`는 스테이징과 작업 파일을, `git diff --cached`는 HEAD와 스테이징을 비교한다.
- diff 출력 없음만으로 커밋 완료를 판단하지 않는다. 비교한 두 상태가 같은 것인지 구분한다.
- `git commit`은 로컬 기록, `git push`는 원격 전송이다. push만으로 다른 브랜치에 병합되지는 않는다.

## 실제 실습과 학습자 설명

`labs/w01_git/staging.txt`에 version 1을 작성해 add한 다음 version 2로 수정했다. 학습자는 두 diff를 실행하고 working에는 version 2, index에는 version 1이 있다고 설명했다. 다시 add한 뒤 커밋했고, 튜터도 HEAD/index/working의 version 2와 diff 없음을 확인했다. 연습 커밋: `a7e942d`.

`git show HEAD:labs/w01_git/staging.txt`는 해당 커밋에 저장된 파일 내용을 보여준다. 학습자는 HEAD 뒤 경로 오입력으로 목록을 보았음을 확인하고 version 2를 재확인했다. 목록 번호를 명령에 함께 붙여 생긴 셸 ParserError도 번호를 제거해 해결했다. `No newline at end of file`은 줄바꿈 상태 표시다.

## 비공개 설정

- 실제 설정은 `config/local.json`, 공유 양식은 `config/local.example.json`에 둔다.
- 상세 환경 기록은 `notes/environment.local.md`에만 보관한다.
- `.gitignore`는 파일 패턴을 제외한다. 파일 내용의 개인 정보를 자동 제거하지 않는다.
- 이미 추적된 파일은 `.gitignore`에 넣어도 추적이 계속된다. `git check-ignore -v`와 `git ls-files`는 각각 규칙과 추적 여부를 확인한다.
- 학습자는 비공개 두 파일의 `git ls-files` 출력 없음을 보고했다. 제외 규칙 출력 자체는 제출하지 않고 다음 단계로 이동했다. 튜터 측 제외/미추적 검증과 학습자 설명 검증을 구분한다.

## 날짜 브랜치 운영: 최종 사용자 선택

깨끗한 main에서 날짜별 dev 브랜치를 만들고, 종료 때 해당 브랜치를 커밋·push하여 독립 보관한다. main에는 자동 병합하지 않는다. 새 날짜 브랜치에 전날 코드·노트가 자동으로 포함되지 않는다. 과거 브랜치 기록 조회, 충돌 검사와 main 병합은 사용자가 필요할 때 요청한다. 전환 전 미커밋 변경과 비공개 파일 보호를 확인한다.

공유할 파일을 명시적으로 add하고 staged diff를 검토한다. 로컬 전용 제외 규칙은 `.git/info/exclude`에도 두어 브랜치 전환 후 보호를 유지한다. 이 로컬 파일은 clone으로 전달되지 않으므로 새 장비에서는 규칙을 따로 확인한다.

자료: [MIT Git](https://missing.csail.mit.edu/2020/version-control/), [Git ignore 공식 문서](https://git-scm.com/docs/gitignore). 독서 완료는 미확인이다.
