# Quick Learning

以人工智能为主线的个人跨学科知识库，记录从第一次了解一个领域，到用它解决实际问题的过程。

**[Week 01 开始学习](weeks/W01.md) · [按学科查阅](knowledge/README.md) · [大模型学习方法](docs/guide.md) · [笔记示例](docs/example.md)**

## 当前目标 · 大一下期末前完成第一轮探索

用 17 个学习周了解计算机、人工智能、数学与工程的主要分支，重点探索 **AI Infra、AI for Science 和具身智能**。到 Week 17，从开源项目、竞赛和实验室研究中各选一个候选方向，写清任务、评价方法和第一步能做的工作。

进入项目后，沿原来的 Week 笔记补充推导、实验结果和修正过的判断。跨周反复用到的内容可以整理成专题，由[学科索引](knowledge/README.md)连接最初的笔记和后续实践。

## 每周一篇笔记

每周沿用一份文件。比如学习推理系统时，六天的内容都写进 [Week 06 · AI Infra · 推理](weeks/W06.md)。勾选当周清单记录进度，按天追加笔记，周末整理成一篇能独立阅读的文章。

- **D1–D5**　每天 3–5 小时，围绕一个分支比较方法，用原始资料核对模型的解释。
- **D6**　读代表项目和一张论文图表，脱稿讲清任务、方案、指标与局限。把最值得继续做的事留在本周结尾。
- **D7**　机动。实现细节和大规模复现可以留到项目阶段。

[每周模板](templates/week.md)提供写作参考。[64 个知识主题](docs/topics.md)供查漏补缺。每周标题和清单预先排好，勾选情况与笔记正文反映实际进展。

## 17 周学习路线

| 周次与领域 | 学习主线 | 代表项目 |
|---|---|---|
| [Week 01 · 机器学习与深度学习](weeks/W01.md) | 用一个分类任务串起 AI 方法 | [pytorch](https://github.com/pytorch/pytorch) |
| [Week 02 · 语言模型与智能体](weeks/W02.md) | 追踪一句话从语料到工具调用 | [transformers](https://github.com/huggingface/transformers) |
| [Week 03 · 计算机系统与编译](weeks/W03.md) | 沿程序向下看到芯片 | [xv6-riscv](https://github.com/mit-pdos/xv6-riscv) |
| [Week 04 · 网络、分布式与云](weeks/W04.md) | 沿请求追踪到一个集群 | [kubernetes](https://github.com/kubernetes/kubernetes) |
| [Week 05 · AI Infra · 训练](weeks/W05.md) | 追踪一次训练迭代的时间与显存 | [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) |
| [Week 06 · AI Infra · 推理](weeks/W06.md) | 追踪一次请求的成本和等待时间 | [vllm](https://github.com/vllm-project/vllm) |
| [Week 07 · 视觉、生成与多模态](weeks/W07.md) | 从像素走到三维空间和视频 | [opencv](https://github.com/opencv/opencv) |
| [Week 08 · 科学计算与数学工具](weeks/W08.md) | 按任务认识常用数学方法 | [scipy](https://github.com/scipy/scipy) |
| [Week 09 · AI4S · 方法](weeks/W09.md) | 理清数据、模型与科学证据 | [neuraloperator](https://github.com/neuraloperator/neuraloperator) |
| [Week 10 · AI4S · 学科应用](weeks/W10.md) | 比较不同科学问题的证据标准 | [deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| [Week 11 · 电子、电路与芯片](weeks/W11.md) | 从模拟信号到数字计算 | [yosys](https://github.com/YosysHQ/yosys) |
| [Week 12 · 机械、动力学与控制](weeks/W12.md) | 把力、电和反馈接起来 | [mujoco](https://github.com/google-deepmind/mujoco) |
| [Week 13 · 具身智能 · 机器人系统](weeks/W13.md) | 追踪一台机器人如何感知和行动 | [ros2](https://github.com/ros2/ros2) |
| [Week 14 · 具身智能 · 学习策略](weeks/W14.md) | 比较从示范、奖励与预测中学习 | [lerobot](https://github.com/huggingface/lerobot) |
| [Week 15 · 算法、理论与经典 AI](weeks/W15.md) | 用计算成本和问题结构选方法 | [Python](https://github.com/TheAlgorithms/Python) |
| [Week 16 · 数据系统与软件工程](weeks/W16.md) | 读懂一个数据产品的技术栈 | [duckdb](https://github.com/duckdb/duckdb) |
| [Week 17 · 可信计算、人机交互与应用](weeks/W17.md) | 从使用者和风险角度重新审视系统 | [presidio](https://github.com/data-privacy-stack/presidio) |

## 延伸实践

[小车仿真实验](labs/README.md)用 Python 和 NumPy 比较逐车计算与批量计算。先验证两份程序的结果是否一致，再解释不同批量下的性能差异。还可以顺着[备选实验](docs/topics.md)继续研究参数辨识和反馈控制。

## 范围与维护

领域范围参考 [CS2023](https://csed.acm.org/knowledge-areas/) 和 [CE2016](https://acm.org/binaries/content/assets/education/ce2016-final-report.pdf)，课程、论文和会议目录见[资料清单](docs/guide.md)。

欢迎通过 Issue 补充遗漏分支、报告失效链接或指出技术错误。建议附上对应周次、具体条目和可核对的原始出处。
