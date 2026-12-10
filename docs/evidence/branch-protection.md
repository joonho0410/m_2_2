# Branch Protection Evidence (`main`)

> 조회 시각: 2026-12-10 08:39 UTC · 조회자: @joonho0410 (저장소 관리자)
> 설정 화면 스크린샷은 후속으로 추가한다. 이 문서는 GitHub API 응답을 그대로 기록한 텍스트 증빙이다.

## 요약

| 항목 | 설정 | 의미 |
| --- | --- | --- |
| PR 필수 + 승인 수 | `required_approving_review_count: 1` | `main`에는 PR로만 병합되고, 작성자 외 1명 이상의 승인이 필요하다 |
| 관리자 포함 적용 | `enforce_admins: true` | 저장소 관리자도 위 규칙을 우회할 수 없다 |
| 리뷰 대화 해결 필수 | `required_conversation_resolution: true` | 열린 리뷰 스레드를 모두 Resolve해야 병합할 수 있다 |
| force push 금지 | `allow_force_pushes: false` | `main` 히스토리를 덮어쓸 수 없다 |
| 브랜치 삭제 금지 | `allow_deletions: false` | `main` 브랜치를 지울 수 없다 |
| 병합 방식 | merge commit만 허용 (squash·rebase 비활성화) | 브랜치 단위 작업 흔적이 그래프에 남는다 ([CONTRIBUTING](../CONTRIBUTING.md)) |

## 원본 응답

```bash
gh api repos/joonho0410/m_2_2/branches/main/protection
```

```json
{
  "required_pull_request_reviews": {
    "dismiss_stale_reviews": false,
    "require_code_owner_reviews": false,
    "require_last_push_approval": false,
    "required_approving_review_count": 1
  },
  "required_signatures": {
    "enabled": false
  },
  "enforce_admins": {
    "enabled": true
  },
  "required_linear_history": {
    "enabled": false
  },
  "allow_force_pushes": {
    "enabled": false
  },
  "allow_deletions": {
    "enabled": false
  },
  "block_creations": {
    "enabled": false
  },
  "required_conversation_resolution": {
    "enabled": true
  },
  "lock_branch": {
    "enabled": false
  },
  "allow_fork_syncing": {
    "enabled": false
  }
}
```

(가독성을 위해 각 항목의 `url` 필드만 제거했다.)

```bash
gh api repos/joonho0410/m_2_2 --jq '{allow_merge_commit,allow_squash_merge,allow_rebase_merge}'
```

```json
{"allow_merge_commit":true,"allow_rebase_merge":false,"allow_squash_merge":false}
```

## 예외 기록

| 일시 | 내용 | 사유 | 복구 |
| --- | --- | --- | --- |
| 2026-12-10 | 관리자가 `enforce_admins`를 잠시 끄고 [PR #8](https://github.com/joonho0410/m_2_2/pull/8)(TODO_TEAM 온보딩 체크리스트)을 **리뷰 승인 없이** 병합 | 팀원들이 작업 순서를 담은 TODO_TEAM을 main에서 봐야 작업을 시작할 수 있었는데, 리뷰를 기다리는 동안 팀원 작업이 막혀 있었음 | 병합 직후 `enforce_admins: true`로 복구 (위 원본 응답에서 확인). PR #8에 사유 코멘트 기록 |

이 1건을 제외한 모든 PR은 위 규칙을 따라 승인 후 병합한다.
