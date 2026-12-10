# Troubleshooting Log

> 아래 4개 시나리오를 팀 전체가 모두 수행한다. 각 팀원은 최소 1개 시나리오 기록에 참여하고, 참여자 이름/역할을 남긴다.

| 시나리오 | 명령 | 담당 | 상태 |
| --- | --- | --- | --- |
| amend | `git commit --amend` | 전준호 | 완료 |
| reset | `git reset --soft HEAD~1` | @juhyulee | 완료 |
| revert | `git revert -m 1 <merge commit>` | 전준호 | 완료 |
| stash | `git stash` / `git stash pop` | 전준호 | 완료 |

<!--
## 시나리오: <amend/reset/revert/stash>

### 참여자
- <name> (역할: 실행/기록/검토)

### 상황
- 문제가 무엇이었는지 (재현 가능한 설명)

### 시도한 명령/절차
```bash
git ...
```

### 결과
- 무엇이 어떻게 해결됐는지
- 주의할 점 (특히 원격 히스토리/협업 영향)

### 왜 이 방법을 선택했는가 (Why)
- 예: reset 대신 revert를 선택한 이유
-->

## 시나리오: amend — 컨벤션을 어긴 최근 커밋 메시지 수정

### 참여자

- 전준호 (@joonho0410) — 실행 · 기록

### 상황

- 브랜치 `feature/joonho0410-string-utils`에서 `slugify`, `truncate`를 구현하고 커밋했는데, 메시지에 type prefix를 빠뜨렸다.
  → CONTRIBUTING의 "`add string utils` → X (type 누락)" 규칙 위반.
- 아직 **push 전**이라 원격/다른 팀원에게 영향이 없는 상태.

### 시도한 명령/절차

```bash
$ git commit -m "add slugify and truncate string utils"
[feature/joonho0410-string-utils 6b8b3fb] add slugify and truncate string utils
 2 files changed, 32 insertions(+), 1 deletion(-)
 create mode 100644 src/team_utils/string_utils.py

$ git log --oneline -1
6b8b3fb add slugify and truncate string utils

$ git commit --amend -m "feat: add slugify and truncate to string_utils"
[feature/joonho0410-string-utils 642d18b] feat: add slugify and truncate to string_utils
 Date: Wed Dec 9 18:23:22 2026 +0900
 2 files changed, 32 insertions(+), 1 deletion(-)
 create mode 100644 src/team_utils/string_utils.py

$ git log --oneline -1
642d18b feat: add slugify and truncate to string_utils
```

### 결과

- 내용은 그대로, 메시지만 바뀐 **새 커밋**(`6b8b3fb` → `642d18b`)으로 교체됐다. 원래 작성 시각(Date)은 유지된다.
- 이후 push한 브랜치/PR([#5](https://github.com/joonho0410/m_2_2/pull/5))에는 수정된 커밋만 존재한다.
- 주의: amend는 커밋 해시를 바꾸는 **히스토리 재작성**이다. 이미 push한 커밋을 amend하면 `git push --force`가 필요해지고, 같은 브랜치를 받은 팀원의 히스토리와 어긋난다. → push 이후에는 amend하지 않고 새 커밋을 추가한다.

### 왜 이 방법을 선택했는가 (Why)

- 고칠 대상이 "가장 최근 커밋의 메시지" 하나뿐이고 push 전이었으므로, 가장 간단하고 히스토리도 깔끔하게 남는 amend가 적합했다.
- `reset --soft HEAD~1` 후 재커밋해도 같은 결과지만 단계가 더 많다. revert는 잘못된 메시지의 커밋을 그대로 남기므로 목적에 맞지 않는다.

## reset --soft로 구현과 사용 문서 분리

**참여자** @juhyulee (실습 및 기록)

`feature/juhyulee-list-utils`에서 함수와 테스트, README 두 파일을 하나의 로컬 커밋(`fd9b259`)에 담았다. 구현과 사용 문서를 따로 검토할 수 있도록 push 전에 커밋을 나눴다.

1. `git reset --soft HEAD~1`을 실행했다. HEAD가 부모 커밋 `bb1ad19`로 이동했다. `git status --short`에는 아래처럼 다섯 파일 모두 첫 번째 열에 변경 표시가 남았다. 작업 내용이 그대로 스테이징되어 다시 작성할 필요가 없었다.

   ```text
   M  README.md
   M  src/team_utils/__init__.py
   A  src/team_utils/list_utils.py
   M  team/README.md
   A  tests/test_list_utils.py
   ```

2. `git restore --staged README.md team/README.md`로 문서만 스테이징에서 꺼냈다. 남은 구현과 테스트를 `650cde8`로 커밋한 뒤, `git add README.md team/README.md`로 문서를 다시 올려 `a3dd4e0`로 커밋했다.
3. `git diff --exit-code fd9b259 a3dd4e0`이 출력 없이 0으로 종료됐다. 두 커밋으로 나눈 뒤에도 최종 파일 내용은 처음과 같았다. `PYTHONPATH`를 `src`로 설정하고 `python -m unittest discover -s tests -v`를 실행해 테스트 5개 통과를 확인했다.

이 절차는 아직 공유하지 않은 개인 브랜치에서 수행한다. 이미 push한 커밋의 변경을 취소해야 한다면 팀원이 참조하는 히스토리를 유지하도록 `git revert`로 취소 커밋을 추가한다.

## 시나리오: revert — main에 병합된 PR을 히스토리 변경 없이 되돌리기

### 참여자

- 전준호 (@joonho0410) — 실행 · 기록
- @juhyulee — 실습 대상 PR과 revert PR 검토 · 승인

### 상황

- revert 실습을 위해 `greet()` 인사 문구를 `Hello, {name}!` → `안녕하세요, {name}!`로 바꾸는 PR [#22](https://github.com/joonho0410/m_2_2/pull/22)를 만들었다. 실습 대상이라는 점을 이슈와 PR 본문에 밝히고 승인받은 뒤 `main`에 병합했다(병합 커밋 `20ec6c5`).
- 이 변경은 되돌려야 하는 변경이다. `greet()`의 반환문은 충돌 실습 Lab 1의 기준 줄이라, 문구가 바뀌면 [mission-guide](mission-guide.md)의 Lab 1 절차와 예시가 실제 코드와 맞지 않는다.
- 병합 직후 #18, #20이 이어서 병합돼 `20ec6c5` 위에 다른 사람이 받은 커밋이 쌓여 있었다. `main`은 보호 브랜치라 force push도 막혀 있다.

### 시도한 명령/절차

```bash
$ git switch main && git pull origin main
$ git switch -c feature/joonho0410-revert-greet-korean
$ git log --oneline --graph -6
*   c9e6ff1 Merge pull request #20 ...
* |   d062e54 Merge pull request #18 ...
* |   20ec6c5 Merge pull request #22 from joonho0410/feature/joonho0410-greet-korean
$ git show --format='%h %s%nparents: %p' --stat 20ec6c5
20ec6c5 Merge pull request #22 from joonho0410/feature/joonho0410-greet-korean
parents: 83f0e5c cdb3fe9
 src/playground/greeting.py | 4 ++--

$ git revert -m 1 --no-edit 20ec6c5      # 병합 커밋은 기준 부모(-m 1 = main 쪽)를 지정해야 한다
$ git diff 83f0e5c -- src/playground/greeting.py   # 출력 없음 = #22 이전과 동일
$ PYTHONPATH=src python3 -m unittest discover -s tests -v   # 14개 통과
$ PYTHONPATH=src python3 -m doctest src/playground/greeting.py
$ git push -u origin feature/joonho0410-revert-greet-korean
$ gh pr create --base main      # main은 보호되어 있으므로 revert도 PR로
```

### 결과

- `20ec6c5`의 변경을 반대로 적용한 **새 커밋**(`6c9f354`)이 생겼다. `greet()`와 doctest가 #22 이전(`83f0e5c`)과 글자 하나 다르지 않게 돌아왔다.
- #22의 커밋과 병합 기록은 히스토리에 그대로 남는다. 무엇을 왜 되돌렸는지 그래프와 PR에서 추적할 수 있다.
- 주의: 병합 커밋을 revert하면 Git은 그 브랜치의 커밋들이 "이미 병합됐다"고 기억한다. 같은 브랜치를 다시 병합해도 변경이 돌아오지 않는다. 나중에 다시 적용하려면 이 revert 커밋을 revert하거나 새 커밋으로 다시 만들어야 한다.

### 왜 이 방법을 선택했는가 (Why)

- 되돌릴 커밋이 이미 `main`에 push됐고, 그 위에 #18 · #20이 쌓여 팀원이 받아 간 상태였다. `reset`이나 `rebase`로 지우면 force push가 필요하고(보호 규칙상 불가), 다른 사람의 히스토리와 어긋난다.
- revert는 히스토리를 지우지 않고 되돌리는 커밋을 **추가**하므로 공유 브랜치에서도 안전하고, 보호 규칙대로 PR · 리뷰를 거쳐 병합할 수 있다.
- `-m 1`을 쓴 이유: 병합 커밋은 부모가 둘이라 어느 쪽을 기준으로 되돌릴지 정해야 한다. 1번 부모(`83f0e5c`, 병합 전 `main`)를 기준으로 해야 PR #22가 가져온 변경 전체가 취소된다.

## 시나리오: stash — 작업 중 다른 브랜치로 급히 전환

### 참여자

- 전준호 (@joonho0410) — 실행 · 기록

### 상황

- `feature/joonho0410-string-utils`에서 `slugify`만 만든 상태(커밋 전: `__init__.py` 수정 + `string_utils.py` 신규)였다.
- 테스트를 쓰려다 CONTRIBUTING 커밋 type 목록에 `test`가 빠진 것을 발견 → 다른 브랜치(`feature/joonho0410-contributing-branch-commit`)부터 고쳐야 했다.
- 미완성 코드를 커밋하고 싶지 않았다 (`wip` 커밋은 컨벤션 위반).

### 시도한 명령/절차

**1) 실수: stash 없이 먼저 `switch` 해 버림** — 충돌이 없으면 Git은 커밋하지 않은 변경을 그대로 들고 브랜치를 옮긴다.

```bash
$ git switch feature/joonho0410-contributing-branch-commit
Switched to branch 'feature/joonho0410-contributing-branch-commit'
M	src/team_utils/__init__.py
```

→ string_utils 변경이 CONTRIBUTING 브랜치로 따라왔다. 이대로 `git commit -a` 했다면 엉뚱한 PR에 코드가 섞였을 것.

**2) 실수: `git stash`만 실행 — 새 파일(untracked)은 보관되지 않음**

```bash
$ git stash
Saved working directory and index state WIP on feature/joonho0410-contributing-branch-commit: 4dc2365 docs: add branch strategy, naming and commit rules to CONTRIBUTING

$ git status --short
?? src/team_utils/string_utils.py
```

**3) 되돌리고 `-u`(untracked 포함) + 메시지로 다시 보관**

```bash
$ git stash pop
...
Dropped refs/stash@{0} (7268998f6716e11247ec6b102f8d00b3509b4c0c)

$ git stash push -u -m "string_utils 작성 중 (slugify만 완료)"
Saved working directory and index state On feature/joonho0410-contributing-branch-commit: string_utils 작성 중 (slugify만 완료)

$ git status --short
(출력 없음 — 깨끗한 상태)

$ git stash list
stash@{0}: On feature/joonho0410-contributing-branch-commit: string_utils 작성 중 (slugify만 완료)
```

**4) 급한 수정 커밋 → 원래 브랜치로 돌아가 복원**

```bash
$ git add docs/CONTRIBUTING.md
$ git commit -m "docs: add test type to commit convention"
[feature/joonho0410-contributing-branch-commit a95e4d4] docs: add test type to commit convention
 1 file changed, 1 insertion(+)

$ git switch feature/joonho0410-string-utils
Switched to branch 'feature/joonho0410-string-utils'

$ git stash pop
...
Dropped refs/stash@{0} (063346c0d1431d5e7ddc37023a02d7c48e9fc7d9)

$ git status --short
 M src/team_utils/__init__.py
?? src/team_utils/string_utils.py

$ git stash list
(출력 없음)
```

### 결과

- 미완성 코드를 커밋하지 않고 CONTRIBUTING 수정(`a95e4d4`, PR [#4](https://github.com/joonho0410/m_2_2/pull/4))을 먼저 끝낸 뒤, string_utils 작업을 그대로 이어갔다 (PR [#5](https://github.com/joonho0410/m_2_2/pull/5)).
- 주의할 점
  - 브랜치를 바꾸기 **전에** `git status`로 작업 트리가 깨끗한지 확인한다. 변경은 브랜치에 속하지 않고 작업 트리에 있으므로 switch 시 따라온다.
  - `git stash`는 기본적으로 **추적 중인 파일만** 보관한다. 새 파일이 있으면 `git stash push -u`를 쓴다.
  - stash는 로컬에만 있고 push되지 않는다. 오래 두면 잊어버리므로 `-m`으로 이름을 붙이고 `git stash list`로 확인한다.
  - stash 목록의 "On <브랜치>"는 보관 당시 브랜치 표시일 뿐이고, pop은 **현재** 브랜치에 적용된다. 그래서 원래 작업 브랜치로 돌아간 뒤 pop해야 한다.

### 왜 이 방법을 선택했는가 (Why)

- 미완성 코드를 `wip` 커밋으로 남기면 컨벤션 위반이고 나중에 amend/reset으로 정리해야 한다. stash는 히스토리를 건드리지 않고 작업 트리만 잠시 비운다.
- 작업 단위(Issue/PR)를 섞지 않는다는 GitHub Flow 원칙을 지키기 위해, 수정은 해당 브랜치에서 따로 커밋했다.
