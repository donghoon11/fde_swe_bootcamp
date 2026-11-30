# 집합, 딕셔너리와 알고리즘 진단

## set의 역할

`set()`은 빈 집합을 만든다. 동일한 원소를 여러 번 저장하지 않으며 순서를 보장하지 않는다. `value in collection`은 포함 여부(membership) 검사다. 집합의 첫 번째 원소와 비교하는 연산이 아니다.

학습자는 처음에는 duplicates가 같은 값 여러 개를 담은 리스트라고 설명했다. 교정 후 입력 A/B/A의 첫 순회 결과를 seen={A,B}, duplicates={A}라고 답했다.

## 중복 ID 실습

파일: `labs/w01_diagnostics/hash_map.py`.

학습자의 초안은 seen과 duplicates 집합으로 중복 여부를 찾았으나 `list(duplicates)` 반환이 최초 등장 순서를 보장하지 못했다. 튜터가 제시한 방법은 먼저 중복 ID를 찾은 뒤 원본 입력을 다시 순회하면서 결과에 추가하고 해당 ID를 duplicates에서 제거하는 것이다. 제거하지 않으면 입력에 반복 등장할 때마다 결과에 다시 들어간다. 최종 동작 테스트는 6/6 통과했다. 해법 제공을 받았으므로 assisted다.

## 정확히 두 번 등장하는 ID

파일: `labs/w01_diagnostics/exactly_twice.py`.

Counter 초안은 동작 테스트 7/7을 통과했으나 이번 진단의 Counter 미사용 조건을 위반했다. 사용자 요청으로 튜터가 아래 집계 원리를 이용해 직접 수정했다.

```python
id_counts[part_id] = id_counts.get(part_id, 0) + 1
```

처음 만난 키는 기본값 0에서 증가하고 기존 키는 누적 횟수를 증가시킨다. 이후 count가 2인 항목만 선택한다. dict의 최초 삽입 순서를 이용해 요구 순서를 유지한다. 수정 후 같은 7개 테스트가 모두 통과했다.

튜터 설명상 두 구현의 평균 시간은 O(n), 공간은 O(k)다(n은 입력 길이, k는 서로 다른 ID 수). 학습자의 독립 복잡도 설명 및 전체 재구현은 아직 검증하지 않았다. 테스트 상세는 `evidence/w01_diagnostics.md`를 참고한다.

## 앞으로의 연습 방식

사용자는 코드 초안에서 핵심 1~2줄을 채우는 방식으로 작성 감각을 회복하고 싶다고 요청했다. 예상 → 빈칸 구현 → 실행 → 설명 순서로 연습한 뒤, 작은 블록과 함수 전체 작성으로 확장한다. 핵심 풀이가 제공된 초안은 assisted로 구분하며 독립 평가를 대체하지 않는다.

## 다음 학습 예고

먼저 dict 집계 빈칸과 상태 변화 설명을 복습한다. 이어서 방향·무가중치 그래프의 최소 간선 수 문제에서 방문 처리와 거리 갱신을 연습한다. 도달 불가, 순환, 출발점=도착점 조건을 포함한다. 그래프는 현재 문제만 제시했고 설계 답변·구현·테스트는 not run이다.

보완 후 W01-B에서 DNS/IP/port/TCP와 로컬 HTTP 요청을 다룬다. 예정 자료는 [MDN How the web works](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works)이며 현재 독서 완료나 네트워크 실습 완료로 기록하지 않는다.
