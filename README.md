# Agent Exam War Room

当前版本：v0.5.25

一个面向考研学习场景的多 Agent 智能学习系统。它把教材、笔记、真题、错题和复盘记录串成一个持续更新的学习闭环，帮助用户知道今天该学什么、为什么学、做哪些题、哪些知识点最危险。

## 项目背景

传统备考常见问题不是“没有资料”，而是资料太分散：教材、网课笔记、错题、真题解析和每日计划彼此割裂。用户经常知道某个知识点，但不知道它和其他章节如何关联；错题会越积越多，但很难自动转化成下一轮复习计划。

Agent Exam War Room 的目标是验证：大模型不只是回答问题，还可以作为一个长期学习系统中的 Agent，参与资料整理、知识检索、推理分析、练习生成、错题复盘和计划调整。

## 核心痛点

1. 教材、笔记、题目分散，无法形成统一知识库
2. 知识点之间的章节关系不清晰，难以做系统复盘
3. 错题只会堆积，不能自动转化为针对性练习
4. 学习计划固定，不能根据掌握度动态调整
5. 普通 AI 问答缺少长期状态记录和任务闭环

## 核心工作流

系统采用“知识库 + 知识图谱 + 多 Agent 协作”的方式运行：

1. Ingestion Agent：导入 PDF、笔记、题目和解析，完成文本清洗、切分和结构化处理
2. Retrieval Agent：从向量库和知识图谱中双路召回相关知识点
3. Reasoning Agent：基于召回内容进行多步推理，生成解释、总结或解题思路
4. Practice Agent：根据薄弱点和历史错题生成专项练习
5. Review Agent：分析答题结果，更新知识点掌握度和复习优先级
6. Planning Agent：结合目标日期、学习进度和薄弱知识点，生成每日/每周学习计划

最终形成：资料入库 → 知识检索 → 长链推理 → 练习生成 → 错题反馈 → 动态规划 的闭环。

## 为什么这是 Agent 项目

这个项目不是单轮聊天 Demo，而是一个包含外部工具调用、状态回写和多角色协作的 Agent 工作流：

- 包含多个 Agent 的职责分工
- 包含长链任务流，而不是单次问答
- 包含向量数据库和知识图谱作为外部记忆
- 包含用户答题结果的状态回写
- 输出可执行学习任务，而不仅是文本回答

## 技术栈

- LLM：OpenAI / Claude / DeepSeek / MiMo 等模型接口
- Agent Orchestration：LangGraph
- Vector Database：ChromaDB
- Knowledge Graph：NetworkX
- Backend：Python / FastAPI
- Frontend：Streamlit 或 Next.js
- Data Sources：PDF 教材、学习笔记、真题、错题记录

## MVP 功能进度

- [x] 建立 FastAPI 后端入口
- [x] 定义六个核心 Agent 角色
- [x] 提供 v0.5.25 版本信息与健康检查接口
- [x] 提供基于薄弱点的每日计划 API
- [x] 提供专项练习生成 API
- [x] 提供复盘反馈与掌握度变化模拟 API
- [ ] 上传 PDF 教材或学习资料
- [ ] 自动切分知识点并建立向量索引
- [ ] 基于知识库进行语义问答
- [ ] 构建章节级知识图谱
- [ ] 保存错题记录并更新真实掌握度
- [ ] 提供 Web 演示页面

## 项目结构

```text
agent-exam-war-room/
├── backend/
│   ├── agents/          # 多 Agent 角色定义
│   ├── services/        # 检索、图谱、计划等服务
│   └── app.py           # FastAPI 入口
├── data/
│   └── sample_notes.md  # 示例学习资料
├── docs/
│   ├── workflow.md      # Agent 工作流说明
│   └── release-v0.5.25.md
├── CHANGELOG.md
├── VERSION
├── requirements.txt
└── README.md
```

## 当前进度

当前仓库已经发布 v0.5.25 原型版本，包含项目说明、核心架构、FastAPI 后端入口、Agent 角色定义、基于薄弱点的计划/练习/复盘接口和示例学习资料。后续会持续补充：

1. LangGraph Agent 编排代码
2. ChromaDB 检索流程
3. NetworkX 知识图谱构建
4. FastAPI 接口
5. Web 演示页面和项目截图

## MiMo Token Plan 测试方向

如果接入 MiMo，本项目会重点测试以下能力：

1. 复杂学习任务中的长链推理稳定性
2. 多 Agent 协作中的任务拆解与结果合成能力
3. 代码生成、错误修复和自动化开发能力
4. 知识库问答中的检索增强生成效果
5. 面向真实学习产品的持续任务执行能力

## License

MIT
