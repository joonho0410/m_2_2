"""문자열 유틸 함수 (작성: 전준호 @joonho0410)."""

import re


def slugify(text: str) -> str:
    """문자열을 URL/브랜치 이름에 쓰기 좋은 kebab-case 슬러그로 바꾼다.

    >>> slugify("Hello, Git World!")
    'hello-git-world'
    """
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """문자열이 max_length보다 길면 잘라서 suffix를 붙인다 (결과 길이 <= max_length).

    >>> truncate("Git collaboration", 10)
    'Git col...'
    >>> truncate("short", 10)
    'short'
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be >= len(suffix)")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
