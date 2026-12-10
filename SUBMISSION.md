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

- Issue: [#1](https://github.com/joonho0410/m_2_2/issues/1), [#2](https://github.com/joonho0410/m_2_2/issues/2), [#3](https://github.com/joonho0410/m_2_2/issues/3), [#7](https://github.com/joonho0410/m_2_2/issues/7)
- PR (생성·병합): [#4](https://github.com/joonho0410/m_2_2/pull/4) CONTRIBUTING 브랜치/커밋 규칙, [#5](https://github.com/joonho0410/m_2_2/pull/5) string_utils, [#6](https://github.com/joonho0410/m_2_2/pull/6) 트러블슈팅 amend·stash, [#8](https://github.com/joonho0410/m_2_2/pull/8) TODO_TEAM 온보딩 체크리스트 (병합)
- 리뷰 작성 (타인 PR): [#11 리뷰](https://github.com/joonho0410/m_2_2/pull/11#pullrequestreview-6275577917) 해시 불가능한 입력의 TypeError 계약 · [#12 리뷰](https://github.com/joonho0410/m_2_2/pull/12#pullrequestreview-6275578449) 병합 조건의 테스트 확인 주체·명령, 트러블슈팅 상태 값 통일
- 리뷰 반영: [#5 `truncate` 짧은 문자열 경계 사례](https://github.com/joonho0410/m_2_2/pull/5#discussion_r4868897589) ([커밋 86fb89e](https://github.com/joonho0410/m_2_2/commit/86fb89eac7f733ecbe7308db9c67829f2ad339c2)) · [#4 리뷰 중 브랜치에 main 반영 방법](https://github.com/joonho0410/m_2_2/pull/4#discussion_r4868900846) ([커밋 88cb516](https://github.com/joonho0410/m_2_2/commit/88cb5160bb4bc0251deefd39baeea1d5b4990950))
- 트러블슈팅 기록 참여: amend, stash — [docs/troubleshooting-log.md](docs/troubleshooting-log.md)
- 결과물 기여 커밋: `src/team_utils/string_utils.py` (PR [#5](https://github.com/joonho0410/m_2_2/pull/5))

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
- 충돌 해결 PR/커밋: TBD
- Branch Protection 설정: [텍스트 증빙 (API 응답 · 예외 기록)](docs/evidence/branch-protection.md) · 설정 화면 스크린샷 TBD
