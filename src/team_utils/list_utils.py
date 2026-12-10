"""순서를 보존하는 목록 유틸리티."""

from collections.abc import Hashable, Iterable
from typing import TypeVar

T = TypeVar("T", bound=Hashable)


def unique_in_order(items: Iterable[T]) -> list[T]:
    """해시 가능한 값마다 처음 등장한 항목을 입력 순서대로 반환한다.

    리스트처럼 해시할 수 없는 값이 들어 있으면 TypeError가 발생한다.

    >>> unique_in_order(["git", "PR", "git"])
    ['git', 'PR']
    """
    return list(dict.fromkeys(items))
