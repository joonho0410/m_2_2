# Conflict Resolution Log

> 팀 전체 최소 2회, 그중 1회 이상은 **비자명 충돌**(같은 hunk 수정 / 이동·삭제 vs 내용 수정)이어야 한다.
> 실습 방법은 [mission-guide.md](mission-guide.md#3-충돌-실습)를 참고한다. 아래 템플릿을 복사해서 기록을 추가한다.

<!--
## 충돌 기록 #N — <한 줄 요약>

### 참여자
- 작성자(해결자): <name>
- 상대: <name>

### 상황 (What happened)
- 어떤 브랜치/파일에서, 어떤 명령을 실행할 때 충돌이 났는지
- 충돌 유형: content(같은 hunk) / modify-delete / rename

### 충돌 내용 (Conflict markers)
```txt
<<<<<<< HEAD
...
=======
...
>>>>>>> origin/main
```

### 해결 과정 (How)
- 선택한 해결 전략(keep both / choose one / refactor)과 이유
- 실제로 수행한 명령
```bash
git fetch origin
git merge origin/main
# 파일 수정 후
git add <file>
git commit
git push
```

### 결과 (Outcome)
- 최종 병합 결과 요약, 관련 PR/커밋 링크

### 배운 점 (Learnings)
- 다음에 예방하려면 무엇을 할지
-->

## 충돌 기록 #1 — 유틸 모듈 등록(`__init__.py`)과 README 함수 표 동시 수정

### 참여자
- 작성자(해결자): 전준호 (@joonho0410)
- 상대: @juhyulee

### 상황 (What happened)
- `feature/joonho0410-string-utils`(PR [#5](https://github.com/joonho0410/m_2_2/pull/5))가 리뷰를 기다리는 동안 @juhyulee의 `list_utils` PR [#11](https://github.com/joonho0410/m_2_2/pull/11)이 먼저 `main`에 병합됐다.
- 두 브랜치 모두 `bb1ad19`에서 갈라져 비어 있던 같은 자리를 채웠다. PR 브랜치에서 `git merge origin/main`을 실행하자 두 파일에서 충돌이 났다.
- 충돌 유형: content (같은 hunk 수정)
  - `src/team_utils/__init__.py`: 비어 있던 `__all__` 한 줄을 양쪽이 서로 다른 import와 목록으로 바꿈
  - `README.md`: 비어 있던 "유틸 함수 목록" 표의 같은 위치에 양쪽이 각자 행을 추가

### 충돌 내용 (Conflict markers)
```txt
# src/team_utils/__init__.py
<<<<<<< HEAD
from .string_utils import slugify, truncate

__all__: list[str] = ["slugify", "truncate"]
=======
from .list_utils import unique_in_order

__all__: list[str] = ["unique_in_order"]
>>>>>>> origin/main
```

```txt
# README.md (유틸 함수 목록 표)
<<<<<<< HEAD
| `slugify(text)` | `string_utils` | 전준호 | `slugify("Hello, Git World!")` → `'hello-git-world'` |
| `truncate(text, max_length, suffix="...")` | `string_utils` | 전준호 | `truncate("Git collaboration", 10)` → `'Git col...'` |
=======
| `unique_in_order` | `list_utils` | @juhyulee | `unique_in_order([3, 2, 3]) == [3, 2]` |
>>>>>>> origin/main
```

### 해결 과정 (How)
- 전략: **keep both + 합치기**. 어느 한쪽을 고르면 다른 팀원의 모듈이 패키지에서 import되지 않거나(`from team_utils import ...` 실패) 함수 목록에서 빠지므로, 둘 다 살렸다.
  - `__init__.py`: 두 import를 모듈 이름순으로 나란히 두고, `__all__`은 두 목록을 합쳐 `["slugify", "truncate", "unique_in_order"]`로 만들었다. 단순히 두 블록을 이어 붙이면 `__all__`이 두 번 대입돼 뒤의 값만 남으므로 한 줄로 합쳐야 했다.
  - `README.md`: 두 행을 모두 남기고 모듈 이름순(`list_utils` → `string_utils`)으로 정렬했다.
- 실제로 수행한 명령
```bash
git switch feature/joonho0410-string-utils
git fetch origin
git merge origin/main          # CONFLICT: README.md, src/team_utils/__init__.py
# 두 파일의 충돌 구간 정리
PYTHONPATH=src python3 -m unittest discover -s tests -v   # 14개 통과
git add README.md src/team_utils/__init__.py
git commit                     # 기본 머지 메시지
git push
```

### 결과 (Outcome)
- 해결 커밋: [`1998cf2`](https://github.com/joonho0410/m_2_2/commit/1998cf25bd410c78bdac65572f3d96ff8574ca04) (PR [#5](https://github.com/joonho0410/m_2_2/pull/5))
- `string_utils`와 `list_utils` 테스트 14개 모두 통과. rebase나 force push 없이 merge로 해결해서 기존 리뷰 코멘트와 커밋이 그대로 남았다.

### 배운 점 (Learnings)
- `__init__.py`의 `__all__`이나 README 표처럼 **모든 팀원이 같은 줄에 한 줄씩 추가하는 파일**은 충돌이 날 수밖에 없다. 리뷰가 길어질수록 `main`과의 거리도 벌어지므로, 다른 PR이 병합되면 바로 `git merge origin/main`으로 따라가는 편이 낫다.
- `__all__`처럼 값을 대입하는 줄은 "둘 다 남기기"를 기계적으로 하면 안 된다. 위아래로 붙이면 문법상 오류가 없어도 앞의 대입이 사라지므로, 의미 단위로 합친 뒤 테스트로 확인해야 한다.

## 충돌 기록 #2 — 트러블슈팅 상태 표의 같은 행을 서로 다른 값으로 수정

### 참여자
- 작성자(해결자): 전준호 (@joonho0410)
- 상대: @juhyulee

### 상황 (What happened)
- `feature/joonho0410-troubleshooting-amend-stash`(PR [#6](https://github.com/joonho0410/m_2_2/pull/6))가 리뷰를 기다리는 동안 @juhyulee의 reset 기록 PR [#12](https://github.com/joonho0410/m_2_2/pull/12)가 먼저 `main`에 병합됐다.
- PR 브랜치에서 `git merge origin/main`을 실행하자 `docs/troubleshooting-log.md`의 두 곳에서 충돌이 났다.
- 충돌 유형: content (같은 hunk 수정)
  - 상태 표: 연달아 있는 amend · reset 두 행을 양쪽이 동시에 고쳤다. 내 쪽은 amend만 `완료`로, 상대 쪽은 reset만 `완료`로 바꿨고, 나머지 행은 각자 원래 값(`TBD` / `대기`)을 그대로 들고 있었다.
  - 기록 본문: 템플릿 주석 바로 아래, 같은 위치에 양쪽이 각자 시나리오 섹션을 추가했다(내 쪽 amend · stash, 상대 쪽 reset).

### 충돌 내용 (Conflict markers)
```txt
| 시나리오 | 명령 | 담당 | 상태 |
| --- | --- | --- | --- |
<<<<<<< HEAD
| amend | `git commit --amend` | 전준호 | 완료 |
| reset | `git reset --soft HEAD~1` | TBD | 대기 |
=======
| amend | `git commit --amend` | TBD | 대기 |
| reset | `git reset --soft HEAD~1` | @juhyulee | 완료 |
>>>>>>> origin/main
| revert | `git revert <commit>` | TBD | 대기 |
| stash | `git stash` / `git stash pop` | 전준호 | 완료 |
```

```txt
<<<<<<< HEAD
## 시나리오: amend — 컨벤션을 어긴 최근 커밋 메시지 수정
... (amend 기록)
## 시나리오: stash — 작업 중 다른 브랜치로 급히 전환
... (stash 기록)
=======
## reset --soft로 구현과 사용 문서 분리
... (reset 기록)
>>>>>>> origin/main
```

### 해결 과정 (How)
- 전략
  - 상태 표: **행 단위로 골라 섞기**. 어느 한쪽 블록을 통째로 고르면 다른 사람의 `완료` 표시가 `TBD / 대기`로 되돌아간다. 그래서 행마다 실제로 작업한 사람 쪽 값을 골랐다. amend는 HEAD에서, reset은 `origin/main`에서 가져왔다.
  - 기록 본문: **keep both + 재배치**. 세 기록을 모두 남기되, 표 순서(amend → reset → revert → stash)에 맞춰 내 블록을 amend와 stash로 나누고 그 사이에 reset 기록을 넣었다. 다른 사람의 기록 내용은 수정하지 않았다.
- 실제로 수행한 명령
```bash
git switch feature/joonho0410-troubleshooting-amend-stash
git fetch origin
git merge origin/main          # CONFLICT: docs/troubleshooting-log.md (SUBMISSION.md는 자동 병합)
# 상태 표 행 선택, 본문 세 섹션 순서 정리
git add docs/troubleshooting-log.md
git commit                     # 기본 머지 메시지
git push
```

### 결과 (Outcome)
- 해결 커밋: [`f9c9ae9`](https://github.com/joonho0410/m_2_2/commit/f9c9ae9cea4589a4326347bd0d7b2369530bca03) (PR [#6](https://github.com/joonho0410/m_2_2/pull/6))
- 상태 표: amend · reset · stash `완료`, revert `대기`. 본문에 세 기록이 모두 있다.
- 같은 머지에서 `SUBMISSION.md`도 양쪽이 수정했지만, 서로 다른 팀원 섹션이라 Git이 자동 병합했다.

### 배운 점 (Learnings)
- 이 충돌에서 가장 위험한 실수는 "내 쪽(HEAD) 선택"이다. 텍스트로는 충돌이 깔끔하게 사라지지만, 상대가 `완료`로 바꾼 reset 행이 조용히 `대기`로 되돌아간다. 표처럼 행마다 주인이 다른 블록은 통째로 고르지 말고 행 단위로 비교해야 한다.
- 상태 표처럼 여러 사람이 같은 영역을 갱신하는 파일은 자기 행만 고치는 습관이 중요하다. 다른 사람 행의 예전 값을 들고 있는 것만으로 충돌 범위가 커진다.

## 충돌 기록 #3 — 충돌 기록끼리의 충돌: 구조가 같은 두 섹션을 Git이 줄 단위로 엇갈려 맞춤

### 참여자
- 작성자(해결자): 전준호 (@joonho0410)
- 상대: 없음. 내 PR 두 개(#5, #6) 사이의 충돌

### 상황 (What happened)
- 충돌 기록 #1은 PR [#5](https://github.com/joonho0410/m_2_2/pull/5) 브랜치에, 기록 #2는 PR [#6](https://github.com/joonho0410/m_2_2/pull/6) 브랜치에 작성했다. 두 기록 모두 이 파일의 같은 위치(템플릿 주석 바로 아래, 파일 끝)에 추가됐다.
- #5가 먼저 병합된 뒤 #6 브랜치에서 `git merge origin/main`을 실행하자 `docs/conflict-resolution.md`에서 충돌이 났다.
- 충돌 유형: content (같은 위치 추가). 다만 충돌 구간이 **4개로 쪼개졌다.** 두 기록이 같은 템플릿(참여자 · 상황 · 충돌 내용 · 해결 과정 · 결과 · 배운 점)을 따르다 보니, Git이 `### 참여자`, `- 상대: @juhyulee`, 코드 블록 구분선 같은 **우연히 같은 줄**을 공통 부분으로 보고 그 사이사이만 충돌로 표시했다. 기록 본문에 들어 있는 충돌 마커 예시(`<<<<<<<`, `=======`, `>>>>>>>`)까지 섞여서, 파일에 `<<<<<<<` 줄이 9개 보였지만 그중 진짜 충돌은 4개뿐이었다. 어디까지가 진짜 충돌 마커인지 눈으로 구분하기 어려웠다.

### 충돌 내용 (Conflict markers)
앞의 두 구간만 줄여서 옮긴다. 기록 #2와 #1의 제목이 마주 놓였고, 바로 아래 `### 참여자` 블록은 두 기록에서 글자가 같아 공통 부분으로 합쳐졌다.

```txt
<<<<<<< HEAD
## 충돌 기록 #2 — 트러블슈팅 상태 표의 같은 행을 서로 다른 값으로 수정
=======
## 충돌 기록 #1 — 유틸 모듈 등록(`__init__.py`)과 README 함수 표 동시 수정
>>>>>>> origin/main

### 참여자
- 작성자(해결자): 전준호 (@joonho0410)
- 상대: @juhyulee

### 상황 (What happened)
<<<<<<< HEAD
- `feature/joonho0410-troubleshooting-amend-stash`(PR #6)가 리뷰를 기다리는 동안 ...
(기록 #2의 상황부터 충돌 마커 예시까지 약 30줄. 예시 안의 <<<<<<< / ======= 줄도 그대로 포함)
=======
- `feature/joonho0410-string-utils`(PR #5)가 리뷰를 기다리는 동안 ...
>>>>>>> origin/main
(이하 2개 구간 생략)
```

### 해결 과정 (How)
- 전략: **구간별로 고르지 않고 파일 단위로 다시 조립**. 구간마다 HEAD/origin 중 하나를 고르면 두 기록이 한 섹션 안에 뒤섞인다. 두 섹션을 통째로 이어 붙이는 것이 올바른 결과였으므로 다음 순서로 만들었다.
  1. `origin/main` 버전 전체를 가져온다 (머리말, 템플릿, 기록 #1).
  2. 그 뒤에 HEAD 버전에서 `## 충돌 기록 #2`부터 파일 끝까지를 그대로 붙인다.
- 검증: 조립한 파일의 앞부분이 `origin/main` 파일과, 뒷부분이 HEAD의 기록 #2와 `diff`가 없음을 확인했다. 남은 `<<<<<<<` 줄은 모두 기록 본문의 예시 코드 블록 안에 있는 것뿐이었다.
- 실제로 수행한 명령
```bash
git switch feature/joonho0410-troubleshooting-amend-stash
git fetch origin
git merge origin/main          # CONFLICT: docs/conflict-resolution.md
{ git show origin/main:docs/conflict-resolution.md; echo; \
  git show HEAD:docs/conflict-resolution.md | sed -n '/^## 충돌 기록 #2/,$p'; } > docs/conflict-resolution.md
diff <(git show origin/main:docs/conflict-resolution.md) <(sed -n '1,104p' docs/conflict-resolution.md)
diff <(git show HEAD:docs/conflict-resolution.md | sed -n '/^## 충돌 기록 #2/,$p') \
     <(sed -n '/^## 충돌 기록 #2/,$p' docs/conflict-resolution.md)
git add docs/conflict-resolution.md
git commit                     # 기본 머지 메시지
git push
```

### 결과 (Outcome)
- 해결 커밋: [`3f91737`](https://github.com/joonho0410/m_2_2/commit/3f91737) → PR [#6](https://github.com/joonho0410/m_2_2/pull/6) 병합 ([`83f0e5c`](https://github.com/joonho0410/m_2_2/commit/83f0e5c2f3cdb38f0d207493eb3ac1db1a018123))
- 기록 #1과 #2가 원문 그대로 순서대로 남았다. 해결 후 PR에 "승인받은 내용 외 변경 없음"을 코멘트로 남겨 리뷰어가 확인할 수 있게 했다.

### 배운 점 (Learnings)
- 같은 템플릿으로 쓴 문서 두 개가 같은 위치에 추가되면, Git은 의미 단위(섹션)가 아니라 **줄 단위로** 공통 부분을 찾는다. 충돌 구간이 잘게 쪼개져 있으면 구간별 선택 대신 "어느 버전을 기준으로 무엇을 덧붙일지"를 먼저 정하고 파일을 다시 조립하는 편이 안전하다.
- 기록용 문서처럼 모두가 파일 끝에 덧붙이는 파일은 충돌을 피할 수 없다. 기록을 별도 파일로 나누거나, 먼저 병합된 쪽을 받은 뒤 다음 기록을 쓰는 순서로 작업하면 예방할 수 있다.
