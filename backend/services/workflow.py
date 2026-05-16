"""Deterministic workflow primitives for the Agent Exam War Room prototype.

The real project will connect these steps to LangGraph, ChromaDB, NetworkX and
LLM providers. This module keeps the public API useful before those integrations
are wired: it models the same long-chain loop with transparent Python logic.
"""

from __future__ import annotations

from dataclasses import dataclass
from statistics import mean


@dataclass(frozen=True)
class KnowledgePoint:
    """A study item tracked by the review and planning agents."""

    id: str
    title: str
    subject: str
    chapter: str
    mastery: float
    risk: str


@dataclass(frozen=True)
class PracticeItem:
    """A practice task generated from weak knowledge points."""

    point_id: str
    prompt: str
    reason: str


SAMPLE_POINTS: list[KnowledgePoint] = [
    KnowledgePoint(
        id="math-limit-001",
        title="极限的等价无穷小替换",
        subject="数学一",
        chapter="高等数学 / 极限与连续",
        mastery=0.42,
        risk="high",
    ),
    KnowledgePoint(
        id="ds-tree-001",
        title="二叉树遍历与递归边界",
        subject="408",
        chapter="数据结构 / 树与二叉树",
        mastery=0.55,
        risk="medium",
    ),
    KnowledgePoint(
        id="os-memory-001",
        title="虚拟内存与页面置换",
        subject="408",
        chapter="操作系统 / 存储管理",
        mastery=0.38,
        risk="high",
    ),
]


def list_weak_points(limit: int = 3) -> list[KnowledgePoint]:
    """Return the weakest points first, combining mastery and risk."""

    risk_weight = {"high": 0, "medium": 1, "low": 2}
    return sorted(SAMPLE_POINTS, key=lambda p: (risk_weight.get(p.risk, 9), p.mastery))[:limit]


def build_daily_plan(hours: float = 4.0) -> dict[str, object]:
    """Create a compact daily plan from current weak points."""

    weak_points = list_weak_points()
    per_point_minutes = max(25, int(hours * 60 / max(len(weak_points), 1)))
    return {
        "version": "0.5.25",
        "goal": "优先处理高风险薄弱知识点，形成学习—练习—复盘闭环。",
        "estimated_hours": hours,
        "average_mastery": round(mean(point.mastery for point in SAMPLE_POINTS), 2),
        "tasks": [
            {
                "point_id": point.id,
                "title": point.title,
                "subject": point.subject,
                "chapter": point.chapter,
                "minutes": per_point_minutes,
                "agent_flow": [
                    "Retrieval Agent 召回教材与笔记",
                    "Reasoning Agent 生成解题框架",
                    "Practice Agent 生成专项练习",
                    "Review Agent 更新掌握度",
                ],
            }
            for point in weak_points
        ],
    }


def generate_practice(limit: int = 3) -> list[PracticeItem]:
    """Generate practice prompts for weak points."""

    items: list[PracticeItem] = []
    for point in list_weak_points(limit):
        items.append(
            PracticeItem(
                point_id=point.id,
                prompt=f"围绕《{point.chapter}》中的“{point.title}”完成 3 道递进题，并写出每一步推理依据。",
                reason=f"当前掌握度 {point.mastery:.0%}，风险等级 {point.risk}，需要优先复盘。",
            )
        )
    return items


def review_answer(point_id: str, score: float) -> dict[str, object]:
    """Simulate Review Agent feedback after a practice answer."""

    score = max(0.0, min(1.0, score))
    point = next((item for item in SAMPLE_POINTS if item.id == point_id), None)
    if point is None:
        return {
            "found": False,
            "message": "未找到该知识点，后续会接入知识库索引进行自动匹配。",
        }

    delta = round((score - point.mastery) * 0.35, 2)
    next_action = "进入下一轮综合题" if score >= 0.8 else "继续做同章节专项练习"
    return {
        "found": True,
        "point_id": point.id,
        "title": point.title,
        "previous_mastery": point.mastery,
        "submitted_score": score,
        "estimated_mastery_delta": delta,
        "next_action": next_action,
    }
