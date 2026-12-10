# Submission Index

## Team

- 팀명: TBD
- 저장소: https://github.com/joonho0410/m_2_2
- 저장소 구성: 옵션 B (개인 저장소 + Collaborator 초대)
- 브랜치 보호: `main` 직접 push 금지 · PR 병합만 허용 · 최소 1명 승인 (관리자 포함 적용)
- 결과물: (A) 팀원별 유틸 함수 모음 — `src/team_utils/`

## Member Issues / PRs / Reviews

<!-- 각자 본인 항목을 PR로 채운다. 링크는 전체 URL로 적는다. -->

### 전준호 (@joonho0410)

- Issue: [#1](https://github.com/joonho0410/m_2_2/issues/1), [#2](https://github.com/joonho0410/m_2_2/issues/2), [#3](https://github.com/joonho0410/m_2_2/issues/3), [#7](https://github.com/joonho0410/m_2_2/issues/7), [#13](https://github.com/joonho0410/m_2_2/issues/13), [#17](https://github.com/joonho0410/m_2_2/issues/17)
- PR (생성·승인 후 병합):
  - [#4](https://github.com/joonho0410/m_2_2/pull/4) CONTRIBUTING 브랜치 전략 · 네이밍 · 커밋 규칙 (Closes #1) — [병합 커밋 b4e5e2c](https://github.com/joonho0410/m_2_2/commit/b4e5e2c390f62f03ce42ac1d654831f542067b97)
  - [#5](https://github.com/joonho0410/m_2_2/pull/5) `string_utils` (slugify, truncate) + 테스트 (Closes #2) — [병합 커밋 8615664](https://github.com/joonho0410/m_2_2/commit/861566431b17c0233eb8dbbfaeefec661e3731be)
  - [#6](https://github.com/joonho0410/m_2_2/pull/6) 트러블슈팅 amend · stash (Closes #3) — [병합 커밋 83f0e5c](https://github.com/joonho0410/m_2_2/commit/83f0e5c2f3cdb38f0d207493eb3ac1db1a018123)
  - [#14](https://github.com/joonho0410/m_2_2/pull/14) 브랜치 보호 텍스트 증빙 (Closes #13) — [병합 커밋 4b8f5c3](https://github.com/joonho0410/m_2_2/commit/4b8f5c3daa38ff7a5a3a6bf5ce90e861aab2d8e0)
  - [#8](https://github.com/joonho0410/m_2_2/pull/8) TODO_TEAM 온보딩 체크리스트 (Closes #7) — 리뷰 없이 관리자 권한으로 병합한 예외 1건 ([사유와 복구 기록](docs/evidence/branch-protection.md#예외-기록))
- 리뷰 작성 (타인 PR):
  - [#11 리뷰](https://github.com/joonho0410/m_2_2/pull/11#pullrequestreview-6275577917) — `list_utils.py` 줄 코멘트: 해시 불가능한 입력의 TypeError 계약 → 반영 확인 후 [승인](https://github.com/joonho0410/m_2_2/pull/11#pullrequestreview-6276437645)
  - [#12 리뷰](https://github.com/joonho0410/m_2_2/pull/12#pullrequestreview-6275578449) — `CONTRIBUTING.md` · `troubleshooting-log.md` 줄 코멘트: 병합 조건의 테스트 확인 주체 · 명령, 상태 값 통일 → 반영 확인 후 [승인](https://github.com/joonho0410/m_2_2/pull/12#pullrequestreview-6276437906)
  - [#16 승인](https://github.com/joonho0410/m_2_2/pull/16#pullrequestreview-6276586142) — 병합 커밋 링크와 진행표 수치 대조
- 리뷰 반영:
  - [#5 `truncate` 짧은 문자열 경계 사례](https://github.com/joonho0410/m_2_2/pull/5#discussion_r4868897589) — [커밋 86fb89e](https://github.com/joonho0410/m_2_2/commit/86fb89eac7f733ecbe7308db9c67829f2ad339c2)
  - [#4 리뷰 중 브랜치에 main 반영 방법](https://github.com/joonho0410/m_2_2/pull/4#discussion_r4868900846) — [커밋 88cb516](https://github.com/joonho0410/m_2_2/commit/88cb5160bb4bc0251deefd39baeea1d5b4990950)
- CONTRIBUTING 작성: [브랜치 전략](docs/CONTRIBUTING.md#브랜치-전략-github-flow) · [브랜치 네이밍](docs/CONTRIBUTING.md#브랜치-네이밍-규칙) · [커밋 메시지 컨벤션](docs/CONTRIBUTING.md#커밋-메시지-컨벤션)
- 트러블슈팅 기록 참여: [amend](docs/troubleshooting-log.md#시나리오-amend--컨벤션을-어긴-최근-커밋-메시지-수정) · [stash](docs/troubleshooting-log.md#시나리오-stash--작업-중-다른-브랜치로-급히-전환) · [revert](docs/troubleshooting-log.md#시나리오-revert--main에-병합된-pr을-히스토리-변경-없이-되돌리기) (실습 대상 [#22](https://github.com/joonho0410/m_2_2/pull/22) → revert PR)
- 충돌 해결 · 기록: [충돌 기록 #1 · #2 · #3](docs/conflict-resolution.md) — #5 ↔ #11, #6 ↔ #12, #5 ↔ #6 (커밋 링크는 아래 Evidence)
- 결과물 기여 커밋: `src/team_utils/string_utils.py` — PR [#5](https://github.com/joonho0410/m_2_2/pull/5)

### @juhyulee

- 승인 후 `main` 병합 완료 (2/2) — [#11 병합 커밋](https://github.com/joonho0410/m_2_2/commit/6680da24e6723bbe1378a4f13cd50831c5b0f4c7) · [#12 병합 커밋](https://github.com/joonho0410/m_2_2/commit/0c1f89fdb9ad90e098e17cd89e3776828b46624b)
- 목록 유틸 — [Issue #9](https://github.com/joonho0410/m_2_2/issues/9) · [PR #11](https://github.com/joonho0410/m_2_2/pull/11)
- PR 규칙 및 soft reset — [Issue #10](https://github.com/joonho0410/m_2_2/issues/10) · [PR #12](https://github.com/joonho0410/m_2_2/pull/12)
- 타인 PR 리뷰 — [공유 브랜치에 main 반영하기](https://github.com/joonho0410/m_2_2/pull/4#pullrequestreview-6275425319) · [truncate의 짧은 문자열 경계 사례](https://github.com/joonho0410/m_2_2/pull/5#pullrequestreview-6275425561)
- 본인 PR 리뷰 반영 — [#11 입력 제약 문서화 및 테스트](https://github.com/joonho0410/m_2_2/pull/11#discussion_r4869563588), [#12 검증 절차 명시](https://github.com/joonho0410/m_2_2/pull/12#discussion_r4869563905), [#12 reset 상태 통일](https://github.com/joonho0410/m_2_2/pull/12#discussion_r4869564211). 각 답글에서 반영 커밋을 확인할 수 있다.
- 트러블슈팅 참여 — [soft reset 실행 및 기록](docs/troubleshooting-log.md#reset---soft로-구현과-사용-문서-분리)
- 협업 가이드 담당 — [PR 규칙](docs/CONTRIBUTING.md#pr-규칙)
- 결과물 기여 — [`unique_in_order` 구현 및 단위 테스트](https://github.com/joonho0410/m_2_2/commit/650cde8b862bae526bbdefc40a7fdfa893ab4181)

### (팀원 C)

- Issue:
- PR (생성·병합):
- 리뷰 작성 (타인 PR):
- 리뷰 반영:
- 트러블슈팅 기록 참여:
- 결과물 기여 커밋:

## Key Docs

- Contributing: [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- Conflict log: [docs/conflict-resolution.md](docs/conflict-resolution.md)
- Troubleshooting: [docs/troubleshooting-log.md](docs/troubleshooting-log.md)

## Evidence

- `git log --oneline --graph --all`: [docs/git-history.md](docs/git-history.md)
- 충돌 해결 PR/커밋 ([기록 전문](docs/conflict-resolution.md)):
  - 기록 #1 `__init__.py` · README 함수 표 (같은 hunk) — PR [#5](https://github.com/joonho0410/m_2_2/pull/5), 해결 커밋 [1998cf2](https://github.com/joonho0410/m_2_2/commit/1998cf25bd410c78bdac65572f3d96ff8574ca04)
  - 기록 #2 트러블슈팅 상태 표 · 본문 (같은 hunk) — PR [#6](https://github.com/joonho0410/m_2_2/pull/6), 해결 커밋 [f9c9ae9](https://github.com/joonho0410/m_2_2/commit/f9c9ae9cea4589a4326347bd0d7b2369530bca03)
  - 기록 #3 충돌 기록 파일 (같은 위치 추가, 구간 4개로 분할) — PR [#6](https://github.com/joonho0410/m_2_2/pull/6), 해결 커밋 [3f91737](https://github.com/joonho0410/m_2_2/commit/3f91737a1e8de4c06fb3e2a1b9418f0046cabafe)
- Branch Protection 설정: [텍스트 증빙 (API 응답 · 예외 기록)](docs/evidence/branch-protection.md) · 설정 화면 스크린샷 TBD
