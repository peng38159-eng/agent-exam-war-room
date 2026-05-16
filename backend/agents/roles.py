"""Agent role definitions for the exam intelligence workflow."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AgentRole:
    name: str
    responsibility: str


AGENT_ROLES = [
    AgentRole(
        name="Ingestion Agent",
        responsibility="Parse教材、笔记、真题与解析，完成切分、清洗和入库。",
    ),
    AgentRole(
        name="Retrieval Agent",
        responsibility="从向量库和知识图谱中召回相关知识点。",
    ),
    AgentRole(
        name="Reasoning Agent",
        responsibility="对召回内容进行多步推理，生成解释和解题思路。",
    ),
    AgentRole(
        name="Practice Agent",
        responsibility="根据薄弱点和历史错题生成专项练习。",
    ),
    AgentRole(
        name="Review Agent",
        responsibility="分析答题结果，更新掌握度和复习优先级。",
    ),
    AgentRole(
        name="Planning Agent",
        responsibility="生成每日和每周学习计划。",
    ),
]
