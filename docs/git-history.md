# Git History Evidence

> 모든 PR이 병합된 뒤 아래 명령 결과를 붙여 넣는다 (마지막 PR에서 갱신).

```bash
git fetch --all --prune
git log --oneline --graph --all
```

### 중간 스냅샷 — 2026-12-10 09:03 UTC (`main` = `83f0e5c`)

전준호 · @juhyulee의 PR(#4 #5 #6 #8 #11 #12 #14 #16)이 모두 병합되고 병합된 feature 브랜치를 정리한 직후의 기록이다. 브랜치를 삭제해도 각 작업 줄기는 병합 커밋(`Merge pull request #N`)의 두 번째 부모로 그래프에 남는다. 팀원 C의 작업과 마무리 PR이 병합되면 아래에 최종 스냅샷을 추가한다.

읽는 법:
- `Merge pull request #N`: GitHub에서 **Create a merge commit**으로 병합한 지점 (squash · rebase 비활성화)
- `Merge remote-tracking branch 'origin/main' into feature/...`: 리뷰 중인 PR 브랜치에 `main`을 rebase 대신 merge로 반영한 지점. 그중 충돌을 해결한 커밋은 `1998cf2`, `f9c9ae9`, `3f91737`이다 ([충돌 기록](conflict-resolution.md) #1~#3). `2272553`, `66f424d`는 충돌 없이 최신 `main`만 따라간 병합이다.
- `4229953` (#8): 관리자 권한으로 승인 없이 병합한 예외 1건 ([사유](evidence/branch-protection.md#예외-기록))

```txt
*   83f0e5c Merge pull request #6 from joonho0410/feature/joonho0410-troubleshooting-amend-stash
|\
| *   3f91737 Merge remote-tracking branch 'origin/main' into feature/joonho0410-troubleshooting-amend-stash
| |\
| |/
|/|
* |   8615664 Merge pull request #5 from joonho0410/feature/joonho0410-string-utils
|\ \
| * | 9ae066b docs: record __init__ and README conflict resolution with list_utils
| * |   1998cf2 Merge remote-tracking branch 'origin/main' into feature/joonho0410-string-utils
| |\ \
| * | | 86fb89e fix: return short text unchanged in truncate before suffix length check
| * | | 962031c docs: list string_utils functions in README
| * | | afbd0b7 test: add unit tests for slugify and truncate
| * | | 642d18b feat: add slugify and truncate to string_utils
* | | |   4b8f5c3 Merge pull request #14 from joonho0410/feature/joonho0410-branch-protection-evidence
|\ \ \ \
| * | | | 0cad3bd docs: add branch protection API evidence and link it in SUBMISSION
* | | | |   b4e5e2c Merge pull request #4 from joonho0410/feature/joonho0410-contributing-branch-commit
|\ \ \ \ \
| * | | | | 88cb516 docs: explain merging origin/main into a PR branch under review
| * | | | | a95e4d4 docs: add test type to commit convention
| * | | | | 4dc2365 docs: add branch strategy, naming and commit rules to CONTRIBUTING
| | |/ / /
| |/| | |
* | | | |   e18b3a2 Merge pull request #16 from joonho0410/feature/juhyulee-merged-evidence
|\ \ \ \ \
| |_|_|/ /
|/| | | |
| * | | | f36f950 docs: record approved merges and update mission progress
|/ / / /
| | | * ebe2957 docs: record troubleshooting status table conflict resolution with reset log
| | | *   f9c9ae9 Merge remote-tracking branch 'origin/main' into feature/joonho0410-troubleshooting-amend-stash
| | | |\
| |_|_|/
|/| | |
* | | |   0c1f89f Merge pull request #12 from joonho0410/feature/juhyulee-reset-log
|\ \ \ \
| * | | | 9097c70 docs: link review responses and implementation evidence
| * | | | fa64a48 docs: specify PR verification steps and align reset status
| * | | | 968fc40 docs: index juhyulee issues, pull requests and review evidence
| * | | |   66f424d Merge remote-tracking branch 'origin/main' into feature/juhyulee-reset-log
| |\ \ \ \
| | | |/ /
| | |/| |
| * | | | 09230a3 docs: define pull request rules and index juhyulee contributions
| * | | | 7aefd09 docs: record soft reset and verify split commits
| | |/ /
| |/| |
* | | |   6680da2 Merge pull request #11 from joonho0410/feature/juhyulee-list-utils
|\ \ \ \
| |_|/ /
|/| | |
| * | | 2d3ddbd docs: record completed review feedback in team progress
| * | | 265a7ae test: document and verify unhashable input rejection
| * | | ec61657 docs: link submitted pull requests and reviews in team checklist
| * | | 820d60b docs: record juhyulee responsibilities and local progress
| * | |   2272553 Merge remote-tracking branch 'origin/main' into feature/juhyulee-list-utils
| |\ \ \
| |/ / /
|/| | |
* | | |   4229953 Merge pull request #8 from joonho0410/feature/joonho0410-todo-team
|\ \ \ \
| |_|/ /
|/| | |
| * | | 3287053 docs: require troubleshooting per member and add member progress table to TODO_TEAM
| * | | 38d773f docs: add TODO_TEAM.md onboarding checklist for teammates
|/ / /
| * | a3dd4e0 docs: list unique_in_order usage and module owner
| * | 650cde8 feat: add and test order-preserving duplicate removal
|/ /
| * 72e6709 docs: link joonho0410 reviews and review responses in SUBMISSION
| * 517c45c docs: add joonho0410 issue and PR links to SUBMISSION
| * ab0d96e docs: record amend and stash scenarios in troubleshooting log
|/
* bb1ad19 chore: initialize repository skeleton for git collaboration mission
```
