# TODO_TEAM — 팀원이 해야 할 일

> 저장소에 처음 들어왔다면 **이 파일부터** 읽어 주세요. 위에서부터 순서대로 하면 됩니다.
> 명령어와 실습 절차의 자세한 설명은 [docs/mission-guide.md](docs/mission-guide.md), 규칙은 [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)에 있습니다.

## 현재 상태 (2026-12-10 기준)

- [x] 저장소 생성, `main` 브랜치 보호 (PR로만 병합 · 승인 1명 이상 · 리뷰 대화 해결 필수 · force push 금지)
- [x] PR/Issue 템플릿, 문서 뼈대, 충돌 실습용 파일(`src/playground/`)
- [x] 전준호: 개인 요건 전부 완료 (PR #4 #5 #6 #14 병합)
- [x] @juhyulee: 개인 요건 전부 완료 (PR #11 #12 #16 병합)
- [x] 충돌 해결 기록 3건 (팀 기준 2회 충족)
- [ ] 팀원 C: 개인 요건 전부 (아래 STEP 1~4)
- [ ] 팀 공동: CONTRIBUTING 코드 리뷰 규칙 · 충돌 대응 흐름, 트러블슈팅 revert, 팀명, 마무리(git-history · 스크린샷)

---

## STEP 1. 합류하자마자 (10분)

- [ ] GitHub 알림/메일에서 **Collaborator 초대 수락**
- [ ] 클론하고 커밋 작성자 정보 확인

  ```bash
  git clone https://github.com/joonho0410/m_2_2.git
  cd m_2_2
  git config user.name    # 비어 있으면: git config user.name "<GitHub 아이디>"
  git config user.email   # 비어 있으면: git config user.email "<GitHub 이메일>"
  PYTHONPATH=src python3 -m unittest discover -s tests -v   # Python 3.10+ 에서 OK 확인
  ```

- [ ] [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)의 브랜치 이름 규칙, 커밋 메시지 규칙 읽기
  - 브랜치: `feature/<github-id>-<topic>`
  - 커밋: `feat: ...`, `docs: ...`, `test: ...` 등 (`update`, `wip`, `fix` 같은 단어만 쓰는 메시지 금지)

## STEP 2. 다른 팀원 PR 리뷰

본인 리뷰 2개 기준을 여기서 채울 수 있습니다. **"LGTM"만 남기면 리뷰로 인정되지 않습니다.**

> 아래 #4~#6은 2026-12-10에 병합됐습니다. [열려 있는 PR 목록](https://github.com/joonho0410/m_2_2/pulls)에서 새로 올라오는 PR을 리뷰하세요.

| PR | 내용 | 리뷰어 |
| --- | --- | --- |
| [#4](https://github.com/joonho0410/m_2_2/pull/4) | CONTRIBUTING: 브랜치 전략 · 브랜치 이름 · 커밋 규칙 | @juhyulee (병합됨) |
| [#5](https://github.com/joonho0410/m_2_2/pull/5) | `string_utils` (slugify, truncate) + 테스트 | @juhyulee (병합됨) |
| [#6](https://github.com/joonho0410/m_2_2/pull/6) | 트러블슈팅 기록: amend, stash | @juhyulee (병합됨) |

리뷰하는 방법:
1. PR → **Files changed** 탭 → 특정 줄의 `+` 버튼을 눌러 그 줄에 코멘트를 단다.
2. 질문 · 대안 제안 · 위험 지적 · 개선 제안 중 하나 이상을 근거와 함께 적는다.
   - 예: "`slugify`가 한글을 전부 지우는데, `slugify('깃 협업')`은 빈 문자열이 됩니다. 의도한 동작인가요?"
3. 작성자가 답글을 달거나 수정 커밋을 올리면 확인한 뒤 **Approve**.

## STEP 3. 역할 정하기

아래 빈 칸을 팀 회의/단톡에서 나눠 정하고, 각자 **첫 PR에서 이 표에 본인 이름을 적어 주세요.**
(모두 같은 표를 고치므로 나중에 병합되는 PR에서 충돌이 날 수 있습니다. 그것도 충돌 기록으로 쓸 수 있습니다.)

| 작업 | 담당 | 비고 |
| --- | --- | --- |
| CONTRIBUTING: 브랜치 전략 · 이름 규칙 · 커밋 규칙 | 전준호 | PR #4 |
| CONTRIBUTING: **PR 규칙** | @juhyulee | 본문 필수 항목, 병합 조건 |
| CONTRIBUTING: **코드 리뷰 규칙** | @juhyulee | 리뷰 최소 품질 기준 포함 |
| CONTRIBUTING: **충돌 대응 흐름** | 전준호 | 누가 / 어떻게 / 어디에 기록 |
| 트러블슈팅: amend · stash | 전준호 | PR #6 |
| 트러블슈팅: **reset --soft** | @juhyulee | [절차](docs/mission-guide.md#reset---soft-로컬-커밋-취소--변경-유지) |
| 트러블슈팅: **revert** | 전준호 | #22 → revert PR, [절차](docs/mission-guide.md#revert-원격에-push된-커밋-취소), revert도 PR로 |
| 충돌 실습 **Lab 1** (같은 줄 수정) | 선택 (요건은 [충돌 기록 #1~#3](docs/conflict-resolution.md)으로 충족) | [절차](docs/mission-guide.md#lab-1--같은-hunk-충돌-비자명) |
| 충돌 실습 **Lab 2** (삭제 vs 수정) | 선택 | [절차](docs/mission-guide.md#lab-2--삭제이동-vs-내용-수정-비자명) |
| 마무리: `docs/git-history.md`, `SUBMISSION.md` 정리 | | 모든 PR 병합 후 |
| 팀명 정하기 → `SUBMISSION.md`, `README.md`, `team/README.md` | | |

## STEP 4. 각자 꼭 채워야 하는 것 (전원)

과제 기준상 **팀원 한 명이라도 빠지면 미션 미완료**입니다. 복사해서 본인 메모에 두고 체크하고, 진행 상황은 아래 [팀원별 진행 현황](#팀원별-진행-현황)에 기록하세요.

> 충돌 해결 기록(2회)과 트러블슈팅 4종은 **팀 전체** 기준이라 나눠 맡으면 됩니다. 단, 트러블슈팅은 **각자 1개 이상** 참여해야 하므로, 아직 참여하지 않은 팀원이 reset · revert를 맡는 것을 추천합니다.

```md
- [ ] Issue 2개 이상 직접 생성 (작업 하나 = Issue 하나)
- [ ] 본인 PR 2개 이상 생성 + 병합 (본문에 Closes #이슈번호, What / Why / How)
- [ ] 다른 사람 PR에 리뷰 2개 이상 (줄을 짚은 실질 코멘트 1개 이상)
- [ ] 내 PR에 달린 리뷰 코멘트 1회 이상 반영 (수정 커밋 + 답글 "반영했습니다: <커밋 링크>")
- [ ] 유틸 함수 1개 이상 추가 (아래 '유틸 함수 추가' 참고)
- [ ] 트러블슈팅 시나리오 1개 이상 기록 참여 (필수 · docs/troubleshooting-log.md에 이름/역할이 드러나게)
- [ ] (STEP 3에서 맡은 경우) CONTRIBUTING 담당 섹션 작성
- [ ] SUBMISSION.md에 내 Issue / PR / 리뷰 링크 정리
- [ ] README.md, team/README.md 팀원 표에 내 이름/아이디 기입
```

### 유틸 함수 추가 (결과물 기여)

1. Issue 생성 → `feature/<github-id>-<topic>-utils` 브랜치
2. `src/team_utils/<topic>_utils.py`에 함수 1개 이상 + docstring 사용 예시 (예: `math_utils`, `date_utils`, `list_utils`)
3. `src/team_utils/__init__.py`의 import 목록과 `__all__`에 등록
4. `tests/test_<topic>_utils.py` 테스트 추가 → `PYTHONPATH=src python3 -m unittest discover -s tests -v`
5. `README.md`의 "유틸 함수 목록" 표에 한 줄 추가 → PR

## STEP 5. 팀 공동 작업 순서 (추천)

1. 전원 합류 → STEP 2 리뷰로 #4~#6 병합
2. 각자 유틸 함수 PR (`__init__.py`, README 표에서 충돌이 날 가능성 높음 → 나면 기록)
3. CONTRIBUTING 나머지 섹션 PR
4. 충돌 실습 Lab 1, Lab 2 → `docs/conflict-resolution.md` 기록 (**팀 전체 2회 이상, 그중 1회 이상 비자명 충돌**)
5. 트러블슈팅 reset --soft, revert → `docs/troubleshooting-log.md` 기록
6. 마무리: `git log --oneline --graph --all` → `docs/git-history.md`, `SUBMISSION.md` 완성, 브랜치 보호 설정 화면 캡처

## 하지 말 것

- `main`에 직접 push (어차피 거부됩니다)
- 남과 공유 중인 브랜치에서 `git push --force`, rebase, 이미 push한 커밋의 `reset`/`--amend`
- 충돌을 해결하고 기록 없이 넘어가기 → 해결 전에 충돌 마커(`<<<<<<<` ~ `>>>>>>>`)를 복사해 두세요
- "LGTM", "좋아요"만 남기는 리뷰
- Squash/Rebase 병합 (저장소 설정에서 꺼져 있음, **Create a merge commit**만 사용)

## 팀원별 진행 현황

본인 행은 본인이 갱신합니다 (해당 작업 PR에서 같이 수정). 4~5인 팀이면 행을 추가하세요.
표기: ✅ 완료(병합됨) · ⏳ 진행/병합 대기 · ⬜ 미시작 · 숫자는 `완료/기준`

| 팀원 | Issue 연동 PR 병합 (2) | 리뷰 작성 (2) | 리뷰 반영 (1) | 유틸 함수 (1) | 트러블슈팅 참여 (1) | SUBMISSION 정리 |
| --- | --- | --- | --- | --- | --- | --- |
| 전준호 (@joonho0410) | ✅ 4/2 ([#4](https://github.com/joonho0410/m_2_2/pull/4), [#5](https://github.com/joonho0410/m_2_2/pull/5), [#6](https://github.com/joonho0410/m_2_2/pull/6), [#14](https://github.com/joonho0410/m_2_2/pull/14)) | ✅ 3/2 ([#11 리뷰](https://github.com/joonho0410/m_2_2/pull/11#pullrequestreview-6275577917), [#12 리뷰](https://github.com/joonho0410/m_2_2/pull/12#pullrequestreview-6275578449), [#16 승인](https://github.com/joonho0410/m_2_2/pull/16#pullrequestreview-6276586142)) | ✅ 2/1 ([#5 반영](https://github.com/joonho0410/m_2_2/pull/5#discussion_r4868897589), [#4 반영](https://github.com/joonho0410/m_2_2/pull/4#discussion_r4868900846)) | ✅ `string_utils` (#5) | ✅ amend · stash (#6) | ✅ #18 |
| @juhyulee | ✅ 2/2 ([#11](https://github.com/joonho0410/m_2_2/pull/11), [#12](https://github.com/joonho0410/m_2_2/pull/12)) | ✅ 2/2 ([#4 리뷰](https://github.com/joonho0410/m_2_2/pull/4#pullrequestreview-6275425319), [#5 리뷰](https://github.com/joonho0410/m_2_2/pull/5#pullrequestreview-6275425561)) | ✅ 1/1 ([반영 답글](https://github.com/joonho0410/m_2_2/pull/11#discussion_r4869563588)) | ✅ `unique_in_order` (#11) | ✅ soft reset (#12) | ✅ #12 |
| (팀원 C) | ⬜ 0/2 | ⬜ 0/2 | ⬜ 0/1 | ⬜ | ⬜ | ⬜ |

## 팀 전체 완료 현황

| 요구사항 | 상태 |
| --- | --- |
| 브랜치 보호 (`main`) | 완료 ([텍스트 증빙](docs/evidence/branch-protection.md), 스크린샷 대기) |
| CONTRIBUTING 전체 섹션 | ✅ 6/6 (브랜치 전략 · 네이밍 · 커밋 #4, PR 규칙 #12, 충돌 대응 흐름 #20, 코드 리뷰 규칙 #25) |
| 충돌 해결 기록 2회 이상 (비자명 1회 이상) | ✅ 3/2 ([기록 #1~#3](docs/conflict-resolution.md), 모두 같은 hunk/위치 충돌) |
| 트러블슈팅 4종 | ✅ 4/4 (amend · stash #6, reset #12, revert #22 되돌리기) |
| 팀원별 PR 2개 · 리뷰 2개 · 리뷰 반영 1회 | 2/3명 완료 (팀원 C 남음, [팀원별 진행 현황](#팀원별-진행-현황) 참고) |
| 결과물(유틸 함수) 팀원별 1건 이상 | 2/3명 병합 (`string_utils` #5, `list_utils` #11) |
| `docs/git-history.md` | 중간 스냅샷 기록 (#18) · 모든 PR 병합 후 최종 갱신 |
| `SUBMISSION.md` 완성 | 2/3명 정리 · 남음: 팀원 C, 팀명, 스크린샷 |

> 작업을 끝낼 때마다 해당 PR에서 이 표도 같이 갱신해 주세요.
