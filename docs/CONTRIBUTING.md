# Contributing Guide

> 이 문서는 팀원이 섹션을 나눠 작성한다. 각 섹션은 담당자가 Issue → `feature/*` 브랜치 → PR로 채운다.

## 브랜치 전략 (GitHub Flow)

<!-- 작성: 전준호 (@joonho0410) -->

| 브랜치 | 역할 | 규칙 |
| --- | --- | --- |
| `main` | 항상 "깨지지 않는" 상태 | 직접 push 금지, PR + 승인 1명 이상일 때만 병합 (관리자 포함) |
| `feature/*` | 작업 단위(Issue 1개) 브랜치 | 최신 `main`에서 생성 → PR로 `main`에 병합 |

- 흐름: Issue 생성 → `main`에서 `feature/*` 생성 → 커밋 → push → PR(`Closes #N`) → 리뷰/반영 → 승인 → **Merge commit**으로 병합
- 병합 방식은 "Create a merge commit"만 허용한다 (squash/rebase 비활성화). 브랜치 단위 작업 흔적이 그래프에 남게 하기 위함이다.
- 공유 브랜치(`main`, 남이 리뷰 중인 PR 브랜치)에서는 rebase · force push · reset으로 히스토리를 바꾸지 않는다.
  - 리뷰 중인 PR 브랜치에 최신 `main`을 반영해야 하면(충돌, 뒤처짐) rebase 대신 **본인 feature 브랜치에서 merge**한다. 기존 커밋과 리뷰 코멘트가 그대로 남는다.

    ```bash
    git switch feature/<github-id>-<topic>
    git fetch origin
    git merge origin/main   # 충돌이 나면 해결 후 git add → git commit
    git push                # 일반 push (force push 금지)
    ```

    충돌 해결 절차와 기록 방법은 [mission-guide 3. 충돌 실습](mission-guide.md#3-충돌-실습)을 따른다.

**우리 팀이 GitHub Flow를 선택한 이유**
1. 배포 주기나 릴리스 버전이 없는 작은 팀 과제라 `develop`/`release` 브랜치를 두는 Git Flow는 과하다.
2. `main` + `feature/*` 두 종류만 있어 처음 협업하는 팀원도 규칙을 바로 따라 할 수 있다.
3. 모든 변경이 PR을 거치므로 리뷰 · 이슈 추적 · 충돌 해결 기록이 자연스럽게 남는다.

## 브랜치 네이밍 규칙

<!-- 작성: 전준호 (@joonho0410) -->

```
feature/<github-id>-<topic>
```

- `<github-id>`: 작업자의 GitHub 아이디 (누구의 브랜치인지 바로 알 수 있게)
- `<topic>`: 작업 내용을 2~4단어 **영문 소문자 kebab-case**로 (공백 · 한글 · 대문자 · `_` 금지)
- 브랜치 하나 = Issue 하나. 작업이 다르면 브랜치도 나눈다.

| 예시 | 판단 |
| --- | --- |
| `feature/joonho0410-string-utils` | O |
| `feature/joonho0410-contributing-branch-commit` | O |
| `feature/joonho0410-revert-greeting` | O (되돌리기 작업도 feature 브랜치 + PR) |
| `joonho-work`, `test`, `feature/fix` | X (prefix 누락 / 작업자·대상 불명) |
| `feature/Joonho_StringUtils` | X (대문자, `_` 사용) |

## 커밋 메시지 컨벤션

<!-- 작성: 전준호 (@joonho0410) -->

```
<type>: <subject>

<body: 필요할 때만. 무엇을/왜 바꿨는지>
```

| type | 언제 |
| --- | --- |
| `feat` | 새 기능 (유틸 함수 추가 등) |
| `fix` | 버그 수정 |
| `docs` | 문서만 변경 |
| `refactor` | 동작 변화 없는 구조 개선 |
| `test` | 테스트 코드 추가/수정 |
| `chore` | 설정, 템플릿, 폴더 구성 등 |

- subject는 **무엇을 어디에** 바꿨는지 드러나게 쓴다 (영어 명령형 또는 한국어, 50자 안팎, 끝에 마침표 없음).
- 커밋 하나에는 한 가지 목적만 담는다.
- 머지 커밋, revert 커밋은 Git이 만든 기본 메시지를 그대로 써도 된다.

**의미없는 메시지 판정 기준** — 하나라도 해당하면 금지이며, push 전이라면 `git commit --amend`로 고친다.

1. 변경 대상을 유추할 수 없는 단어만 있는 경우: `update`, `fix`, `temp`, `wip`, `final`
2. 무엇을/왜 바꿨는지 드러나지 않는 경우: `bug fix`, `edit file`, `수정`, `ㅇㅇ`

| 예시 | 판단 |
| --- | --- |
| `feat: add slugify and truncate to string_utils` | O |
| `docs: add commit message rules to CONTRIBUTING` | O |
| `fix: handle empty string in truncate()` | O |
| `update`, `wip`, `final`, `fix: bug fix` | X |
| `add string utils` | X (type 누락) |

## PR 규칙

작성 담당은 @juhyulee입니다.

1. 작업 이슈 하나를 기준으로 `feature/*`에서 `main`으로 PR을 엽니다. 본문에 실제 이슈 번호를 사용해 `Closes #번호`를 적습니다.
2. **What**에는 변경 사항을, **Why**에는 해결하려는 문제를 적습니다. 코드가 바뀌면 작성자는 저장소 루트에서 `PYTHONPATH=src python3 -m unittest discover -s tests -v`를 실행하고 **How**에 명령과 통과 개수를 기록합니다. 리뷰어는 필요하면 PR 브랜치에서 같은 명령으로 재확인합니다. 문서만 바뀌면 작성자는 확인한 링크의 목적지나 재현한 절차와 결과를 **How**에 기록합니다.
3. 다른 팀원에게 리뷰를 요청합니다. 작성자는 파일이나 줄을 짚은 의견에 답하고, 수정했다면 해당 커밋 링크를 남겨 리뷰어가 다시 확인할 수 있게 합니다.
4. 변경 유형에 맞는 **How**의 검증 결과, 충돌 해결 여부, 실질적인 리뷰 의견과 작성자의 응답, 다른 팀원 한 명 이상의 승인을 확인한 뒤 **Create a merge commit**으로 병합합니다.

## 코드 리뷰 규칙

<!-- 작성: @juhyulee -->

각 PR에서 리뷰어는 **Files changed**의 해당 줄을 짚어 실질적인 코멘트를 하나 이상 남깁니다. “LGTM”이나 “좋아요”만으로는 리뷰 기준을 충족하지 않습니다. 어떤 입력이나 협업 상황에서 그 줄이 중요한지 적으면 작성자가 의견을 재현하고 답하기 쉽습니다.

| 유형 | 줄을 짚어 남길 수 있는 코멘트 예시 |
| --- | --- |
| 질문 | `dict.fromkeys(items)`에 리스트가 들어오면 예외가 발생합니다. 해시 가능한 값만 받는 것이 함수의 계약인가요? [#11 리뷰](https://github.com/joonho0410/m_2_2/pull/11#discussion_r4868918676) |
| 대안 제안 | 해시 가능한 값만 받기로 했다면 docstring에 예외를 명시하고 `assertRaises(TypeError)`로 동작을 검증하면 어떨까요? [#11 반영 결과](https://github.com/joonho0410/m_2_2/pull/11#discussion_r4869563588) |
| 위험 지적 | 접미사 길이를 먼저 검사하면 `truncate('a', 2)`처럼 자를 필요가 없는 입력도 실패합니다. 이 경우 원문을 반환해야 할까요? [#5 리뷰](https://github.com/joonho0410/m_2_2/pull/5#discussion_r4868802638) |
| 개선 제안 | 공유 브랜치 규칙 아래에 `git fetch origin`과 `git merge origin/main` 예시를 넣으면 리뷰 중인 브랜치를 갱신하는 방법까지 따라 할 수 있습니다. [#4 리뷰](https://github.com/joonho0410/m_2_2/pull/4#discussion_r4868802454) |

작성자는 같은 스레드에 답합니다. 수정한 경우 “반영했습니다”와 함께 커밋 링크와 검증 결과를 남깁니다. 기존 동작을 유지한다면 그 이유와 확인한 사례를 설명합니다.

리뷰어는 답글과 수정 커밋을 확인한 후 해당 스레드에서 **Resolve conversation**을 누릅니다. 추가로 확인할 점이 있으면 같은 스레드에 이어서 질문합니다. 모든 의견이 해결되고 PR 규칙의 검증 결과를 확인하면 **Approve**를 제출합니다.

## 충돌 대응 흐름

<!-- 작성: 전준호 (@joonho0410) -->

충돌은 **PR 브랜치에서, 그 PR의 작성자가, merge로** 해결한다. `main`에서 직접 고치거나 rebase · force push로 히스토리를 바꾸지 않는다.

| 단계 | 누가 | 무엇을 |
| --- | --- | --- |
| 1. 발생 | PR 작성자 | 다른 PR이 병합된 뒤 내 PR에 "This branch has conflicts"가 뜨거나, `main`을 반영하다 `CONFLICT`가 나면 시작한다 |
| 2. 공유 | PR 작성자 | 상대 PR 작성자에게 충돌 파일을 알린다. 상대 쪽 내용을 바꿔야 하면 해결 전에 먼저 합의한다 |
| 3. 해결 | PR 작성자 | 아래 명령으로 PR 브랜치에서 해결한다. **해결 전에 충돌 마커 원문을 복사해 둔다** |
| 4. 검증 | PR 작성자 | 테스트를 실행하고, 남긴 쪽 내용이 원문과 같은지 확인한다 |
| 5. 기록 | PR 작성자 | [`docs/conflict-resolution.md`](conflict-resolution.md)에 템플릿대로 기록한다 |
| 6. 재확인 | 리뷰어 | 해결 커밋을 확인한다. 상대 PR 작성자가 리뷰어가 아니면 상대도 자기 내용이 보존됐는지 확인한다 |

```bash
git switch feature/<github-id>-<topic>
git fetch origin
git merge origin/main            # CONFLICT 발생 → 마커 원문 복사
git status                       # 충돌 파일 확인 (UU)
# 충돌 구간 정리 → 마커(<<<<<<< ======= >>>>>>>)가 남지 않았는지 확인
PYTHONPATH=src python3 -m unittest discover -s tests -v
git add <file>
git commit                       # 기본 머지 메시지 사용
git push                         # 일반 push (force push 금지)
```

**해결 기준** — 어느 쪽을 고를지는 "상대의 작업이 사라지지 않는가"로 판단한다.

- **양쪽 모두 필요하면 keep both + 의미 단위로 합친다.** 단순히 위아래로 붙이면 안 되는 경우가 있다. 예: `__all__`을 두 번 대입하면 앞의 값이 사라진다 ([기록 #1](conflict-resolution.md)).
- **행마다 주인이 다른 표는 블록째 고르지 않고 행 단위로 고른다.** 한쪽 블록을 통째로 고르면 상대가 바꾼 행이 예전 값으로 되돌아간다 ([기록 #2](conflict-resolution.md)).
- **구간이 잘게 쪼개졌으면 구간별로 고르지 말고 기준 버전을 정해 파일을 다시 조립한다.** 구조가 비슷한 섹션끼리는 Git이 줄을 엇갈려 맞춘다 ([기록 #3](conflict-resolution.md)).
- 상대 PR의 내용을 고쳐야 할 것 같으면 해결 커밋에 섞지 말고 상대에게 알려 상대 PR이나 후속 PR에서 고친다.

**기록 · 공유 규칙**

- 기록은 해결한 PR 안에 커밋으로 함께 올린다. 해결 커밋 SHA와 PR 링크를 기록의 "결과"에 적는다.
- 해결을 push한 뒤 PR에 코멘트를 남긴다: 충돌 파일, 고른 전략, 해결 커밋, 검증 결과. 이미 받은 승인이 해결 커밋 뒤에도 유지되므로(`dismiss_stale_reviews: false`), 리뷰어가 이 코멘트를 보고 다시 확인할 수 있게 한다.
- 기록 파일도 모두가 끝에 덧붙이는 파일이라 충돌이 날 수 있다. 다른 사람이 기록을 추가한 PR이 열려 있으면, 그 PR이 병합된 뒤 `main`을 반영하고 기록한다.
- 충돌을 줄이려면 다른 PR이 병합될 때마다 바로 `git merge origin/main`으로 따라간다. 리뷰가 길어질수록 `main`과의 거리가 벌어진다.
