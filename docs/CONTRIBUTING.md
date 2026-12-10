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

<!-- 작성 담당: TBD
- PR 본문 필수 항목 (What / Why / How + Closes #이슈)
- 병합 조건 (승인 1명 이상, 충돌 없음, 테스트 통과)
- PR 크기, 리뷰 요청 방법 등
-->

## 코드 리뷰 규칙

<!-- 작성 담당: TBD
- "LGTM/좋아요"만 남기는 리뷰 금지 → 실질 코멘트 1개 이상
- 라인 근거 코멘트 예시 (질문 / 대안 제안 / 리스크 지적 / 개선 제안)
- 리뷰어 ↔ 작성자 상호작용(답글/수정 반영) 규칙
-->

## 충돌 대응 흐름

<!-- 작성 담당: TBD
- 충돌 발생 → 공유 → 해결 → 기록 (docs/conflict-resolution.md)
- 누가 해결하는가 / 어떤 명령으로 / 어디에 기록하는가
-->
