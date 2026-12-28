# Quick Learning

用大模型辅助学习，17 周探索计算机、人工智能与工程。每周围绕一个具体任务，弄清主要技术路线之间的关系，再读一个真实的开源项目，检验自己能否解释它的设计。

**[从 W01 开始](weeks/W01.md) · [学习方法与提示词](docs/guide.md) · [笔记示例](docs/example.md) · [64 个知识主题](docs/topics.md)**

## 选一条路线

| 方向 | 第一周 | 第二周 | 能够解释的现象 |
|---|---|---|---|
| AI Infra | [训练](weeks/W05.md) | [推理](weeks/W06.md) | 服务总吞吐量提高后，某个用户仍可能等得更久 |
| AI for Science | [科学机器学习](weeks/W09.md) | [学科应用](weeks/W10.md) | 预测误差很小，仍可能无法确定真实物理参数 |
| 具身智能 | [机器人系统](weeks/W13.md) | [学习策略](weeks/W14.md) | 模仿策略在离线数据上表现很好，执行时却逐渐偏离目标 |

## 第一周怎么学

1. 打开[机器学习与深度学习](weeks/W01.md)，把本周清单和[建图提示词](docs/guide.md)一起交给大模型。先用一个分类案例认识每个分支。
2. 前五天每天选一组概念，比较两种方法，找一份原始资料核对关键说法。第六天看代表项目，用十分钟脱稿解释任务、方案、指标和局限。第七天机动。
3. 复制[每周模板](templates/week.md)记录自己的判断。个人草稿可以放在本地 `personal/`，想纳入版本管理的笔记可以放在 `notes/`。

完整计划按每天 3–5 小时安排。也可以从感兴趣的两周专题开始，遇到陌生词再查相关分支。

## 17 周学习路线

| 周次与领域 | 学习主线 | 代表项目 |
|---|---|---|
| [W01 · 机器学习与深度学习](weeks/W01.md) | 用一个分类任务串起 AI 方法 | [pytorch](https://github.com/pytorch/pytorch) |
| [W02 · 语言模型与智能体](weeks/W02.md) | 追踪一句话从语料到工具调用 | [transformers](https://github.com/huggingface/transformers) |
| [W03 · 计算机系统与编译](weeks/W03.md) | 沿程序向下看到芯片 | [xv6-riscv](https://github.com/mit-pdos/xv6-riscv) |
| [W04 · 网络、分布式与云](weeks/W04.md) | 沿请求追踪到一个集群 | [kubernetes](https://github.com/kubernetes/kubernetes) |
| [W05 · AI Infra · 训练](weeks/W05.md) | 追踪一次训练迭代的时间与显存 | [Megatron-LM](https://github.com/NVIDIA/Megatron-LM) |
| [W06 · AI Infra · 推理](weeks/W06.md) | 追踪一次请求的成本和等待时间 | [vllm](https://github.com/vllm-project/vllm) |
| [W07 · 视觉、生成与多模态](weeks/W07.md) | 从像素走到三维空间和视频 | [opencv](https://github.com/opencv/opencv) |
| [W08 · 科学计算与数学工具](weeks/W08.md) | 按任务认识常用数学方法 | [scipy](https://github.com/scipy/scipy) |
| [W09 · AI4S · 方法](weeks/W09.md) | 理清数据、模型与科学证据 | [neuraloperator](https://github.com/neuraloperator/neuraloperator) |
| [W10 · AI4S · 学科应用](weeks/W10.md) | 比较不同科学问题的证据标准 | [deepmd-kit](https://github.com/deepmodeling/deepmd-kit) |
| [W11 · 电子、电路与芯片](weeks/W11.md) | 从模拟信号到数字计算 | [yosys](https://github.com/YosysHQ/yosys) |
| [W12 · 机械、动力学与控制](weeks/W12.md) | 把力、电和反馈接起来 | [mujoco](https://github.com/google-deepmind/mujoco) |
| [W13 · 具身智能 · 机器人系统](weeks/W13.md) | 追踪一台机器人如何感知和行动 | [ros2](https://github.com/ros2/ros2) |
| [W14 · 具身智能 · 学习策略](weeks/W14.md) | 比较从示范、奖励与预测中学习 | [lerobot](https://github.com/huggingface/lerobot) |
| [W15 · 算法、理论与经典 AI](weeks/W15.md) | 用计算成本和问题结构选方法 | [Python](https://github.com/TheAlgorithms/Python) |
| [W16 · 数据系统与软件工程](weeks/W16.md) | 读懂一个数据产品的技术栈 | [duckdb](https://github.com/duckdb/duckdb) |
| [W17 · 可信计算、人机交互与应用](weeks/W17.md) | 从使用者和风险角度重新审视系统 | [presidio](https://github.com/data-privacy-stack/presidio) |

## 延伸实践

[小车仿真实验](labs/README.md)用 Python 和 NumPy 比较逐车计算与批量计算。先验证两份程序的结果是否一致，再解释不同批量下的性能差异。还可以顺着[备选实验](docs/topics.md)继续研究参数辨识和反馈控制。

## 范围与维护

这是一份可独立使用的学习路线和提问指南。每周清单列出学习入口与验收任务，实际学习笔记可以逐周补充。领域范围参考 [CS2023](https://csed.acm.org/knowledge-areas/) 和 [CE2016](https://acm.org/binaries/content/assets/education/ce2016-final-report.pdf)，课程、论文和会议目录见[资料清单](docs/guide.md)。

欢迎通过 Issue 补充遗漏分支、报告失效链接或指出技术错误。建议附上对应周次、具体条目和可核对的原始出处。
