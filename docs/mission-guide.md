# 미션 진행 가이드 (팀원용)

이 저장소로 미션을 끝내기 위해 **각자 해야 할 일**과 **팀이 함께 해야 할 실습**을 정리한 문서입니다.
규칙 자체는 [CONTRIBUTING.md](CONTRIBUTING.md)를, 기록은 각 로그 문서를 따릅니다.

---

## 0. 시작하기

1. 저장소 소유자(@joonho0410)가 **Settings → Collaborators**에서 팀원을 초대한다. 팀원은 메일/알림에서 초대를 수락한다.
2. 클론 후 커밋 작성자 정보를 확인한다.

   ```bash
   git clone https://github.com/joonho0410/m_2_2.git
   cd m_2_2
   git config user.name   # 비어 있으면 설정
   git config user.email
   ```

3. `main`은 보호되어 있다. **직접 push는 거부**되며, PR + 승인 1명 이상이어야 병합된다(소유자 포함).

## 1. 팀원별 체크리스트 (전원 충족)

- [ ] 본인이 만든 Issue 2개 이상 (작업마다 1개)
- [ ] 본인 PR 2개 이상 생성 + 병합 (본문에 `Closes #이슈번호`, What/Why/How)
- [ ] 타인 PR에 리뷰 2개 이상 (LGTM만 금지, 라인 근거 코멘트 1개 이상)
- [ ] 본인 PR에서 리뷰 코멘트 1회 이상 반영 (수정 커밋 + 답글로 "반영했습니다: <커밋 링크>")
- [ ] 결과물(`src/team_utils/`) 기여 커밋 1건 이상: 본인 모듈 + 테스트 + README 함수 목록 1줄
- [ ] `docs/CONTRIBUTING.md` 섹션 1개 이상 작성 (분담)
- [ ] 트러블슈팅 시나리오 1개 이상 기록 참여 (`docs/troubleshooting-log.md`)
- [ ] `SUBMISSION.md`에 본인 Issue/PR/리뷰 링크 정리

### 분담 현황

| 항목 | 담당 |
| --- | --- |
| CONTRIBUTING: 브랜치 전략 · 네이밍 · 커밋 컨벤션 | 전준호 |
| CONTRIBUTING: PR 규칙 | TBD |
| CONTRIBUTING: 코드 리뷰 규칙 | TBD |
| CONTRIBUTING: 충돌 대응 흐름 | TBD |
| 트러블슈팅: amend · stash | 전준호 |
| 트러블슈팅: reset --soft | TBD |
| 트러블슈팅: revert | TBD |
| 충돌 실습 Lab 1 (같은 hunk) | TBD × 2명 |
| 충돌 실습 Lab 2 (삭제 vs 수정) | TBD × 2명 |
| 마무리: git-history.md · SUBMISSION 정리 | TBD |

## 2. 작업 한 사이클 (GitHub Flow)

```bash
# 1) 이슈 만들기 (웹 또는 CLI)
gh issue create --title "feat: add math utils" --body "..."

# 2) 최신 main에서 브랜치 생성
git switch main
git pull origin main
git switch -c feature/<github-id>-<topic>

# 3) 작업 + 커밋 (컨벤션 준수)
git add <files>
git commit -m "feat: add clamp() to math utils"

# 4) push + PR (템플릿의 What/Why/How, Closes #N 채우기)
git push -u origin feature/<github-id>-<topic>
gh pr create --base main

# 5) 리뷰 반영 → 같은 브랜치에 커밋 추가 후 push (force push 금지)
# 6) 승인 1명 이상 → "Create a merge commit"으로 병합
```

### 결과물에 본인 유틸 추가하기

1. `src/team_utils/<topic>_utils.py`에 함수 1개 이상 + docstring 사용 예시
2. `src/team_utils/__init__.py`의 import 목록과 `__all__`에 등록
3. `tests/test_<topic>_utils.py`에 테스트 추가
4. `README.md`의 "유틸 함수 목록" 표에 한 줄 추가

> `__init__.py`와 README 표는 모두가 같은 위치를 수정하므로 **자연스럽게 충돌이 난다.** 이때도 기록을 남기면 충돌 기록으로 인정된다.

## 3. 충돌 실습

충돌은 GitHub에서 PR이 "This branch has conflicts"로 표시될 때, **PR 브랜치에서 main을 merge**해서 해결한다.
공유 브랜치 히스토리를 바꾸지 않기 위해 rebase + force push 대신 merge를 사용한다.

```bash
git switch feature/<내 브랜치>
git fetch origin
git merge origin/main          # 여기서 CONFLICT 발생
git status                     # 충돌 파일 확인
# 파일을 열어 <<<<<<< ======= >>>>>>> 구간을 정리
git add <file>
git commit                     # 머지 커밋 메시지는 기본값 사용 가능
git push
```

해결 직후 `docs/conflict-resolution.md`에 템플릿대로 기록한다(충돌 마커 원문은 해결 전에 복사해 둘 것).

### Lab 1 — 같은 hunk 충돌 (비자명)

대상: `src/playground/greeting.py`의 `greet()` 반환문

1. 팀원 X, Y가 **동시에** 최신 main에서 각자 브랜치를 만든다.
2. X: 반환문을 `f"안녕하세요, {name}님!"`으로 수정 → PR → 병합
3. Y: 같은 줄을 `f"Hello, {name.title()}!"`으로 수정 → PR 생성 시 충돌 표시
4. Y가 위 명령으로 main을 merge → 같은 줄 충돌 → 두 의도를 합친 코드로 정리(예: `lang` 인자 추가)
5. 정리 결과를 X가 리뷰/승인 → 병합 → 기록

### Lab 2 — 삭제(이동) vs 내용 수정 (비자명)

대상: `src/playground/farewell.py`

1. 팀원 X, Y가 동시에 브랜치를 만든다.
2. X: `farewell()`을 `greeting.py`로 옮기고 `git rm src/playground/farewell.py`, `tests/test_playground.py`의 import도 수정 → PR → 병합
3. Y: `farewell.py`의 `farewell()` 내용을 수정 → PR 생성 시 충돌 표시
4. Y가 main을 merge → `CONFLICT (modify/delete)` 발생
5. 해결: 파일을 살리지 않고(`git rm src/playground/farewell.py`) Y의 수정을 `greeting.py`의 새 위치로 옮긴 뒤 커밋
6. 기록: 왜 "파일 복구"가 아니라 "새 위치로 이식"을 선택했는지 적는다

## 4. 트러블슈팅 시나리오

amend · stash는 기록 완료(전준호). 남은 두 개는 아래 절차로 진행 후 `docs/troubleshooting-log.md`에 추가한다.

### reset --soft (로컬 커밋 취소 + 변경 유지)

```bash
# 상황 예: push 전에 커밋 하나에 서로 다른 작업 두 개를 섞어 버림
git log --oneline -3
git reset --soft HEAD~1   # 커밋만 취소, 변경은 staged 상태로 남음
git status
git restore --staged <나중에 커밋할 파일>
git commit -m "feat: ..."  # 작업 단위별로 다시 커밋
```

주의: **push 전**의 로컬 커밋에만 사용한다. 이미 push한 커밋을 reset하면 force push가 필요해진다.

### revert (원격에 push된 커밋 취소)

```bash
# 상황 예: main에 병합된 커밋(또는 PR)에 잘못된 내용이 있음
git switch main && git pull origin main
git switch -c feature/<github-id>-revert-<topic>
git log --oneline --graph -10
git revert <일반 커밋 SHA>          # 일반 커밋인 경우
git revert -m 1 <머지 커밋 SHA>     # PR 머지 커밋 전체를 되돌릴 경우
git push -u origin feature/<github-id>-revert-<topic>
gh pr create --base main            # main은 보호되어 있으므로 revert도 PR로
```

주의: revert는 히스토리를 지우지 않고 "되돌리는 새 커밋"을 만든다. 그래서 이미 공유된 브랜치에서도 안전하다.

## 5. 마무리

1. 모든 PR 병합 후 `docs/git-history.md`에 `git log --oneline --graph --all` 결과를 붙여 넣는다.
2. `SUBMISSION.md`의 팀원별 링크를 모두 채운다.
3. Branch protection 설정 화면을 캡처해 Evidence에 추가한다.
