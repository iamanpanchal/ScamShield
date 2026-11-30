"""Base agent interface and contracts for Phase 2+."""

from abc import ABC, abstractmethod
from typing import Any


class BaseAgent(ABC):
    """Abstract contract for all RecruitX autonomous agents."""

    name: str
    description: str

    @abstractmethod
    async def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Execute the agent task with a structured payload."""
        raise NotImplementedError
