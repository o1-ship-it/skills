# Worked edits · 修改示例

All excerpts and numbers below are fictional teaching examples. Adapt the reasoning to the draft.

## 1. 中文报告 · 先交代问题

**原文**

> 将扫描间隔改为 30 秒。我们用两次演练比较了两组结果。

**读者卡在哪里**

扫描什么？为什么要等 30 秒？后文才说，图书馆入口的屏幕显示剩余座位数，原来的刷新间隔是 60 秒。两次演练都记录了座位状态变化到屏幕更新之间的时间。

**改写**

> 图书馆入口的屏幕每 60 秒更新一次空位数。读者看到还有座位，走进阅览室时却可能已经坐满。缩短刷新间隔，能让屏幕上的信息更及时吗？我们进行了两次演练，一次每 60 秒刷新，一次每 30 秒刷新，分别记录座位状态变化后屏幕多久才更新。

**保留的边界**

这两次演练测量显示延迟，无法直接回答读者是否更快找到了座位。若稿件没有交代刷新对象和原始间隔，先向作者核实。

## 2. 中文科研论文 · 给对照组一个理由

**原文**

> 加入历史特征后，模型准确率有所提高。随后，我们又做了时间打乱实验。

**已有信息**

方法部分说明，作者想区分历史观测值本身与其先后顺序的作用。对照组保留每个样本的观测值，随机打乱样本内部的时间顺序。稿件未给出对照结果。

**改写**

> 加入历史特征后，模型准确率有所提高。模型可能利用了历史观测值本身，也可能利用了这些观测值出现的顺序。为考察时间顺序的作用，我们保留每个样本的历史观测值，只随机打乱它们在该样本内的排列顺序。

**为什么停在这里**

没有对照结果，就不能接着写“实验验证了模型对时间顺序的依赖”。

## 3. English abstract · Match the claim to the measure

**Draft**

> Our interface improved learning by 12%.

**Available evidence**

In a single workshop, volunteers chose their interface. The mean completion rate was 64% with the original interface and 76% with the revised one. The study recorded no learning assessment.

**Suggested revision, with an author note**

> In one workshop, volunteers who chose the revised interface completed a mean of 76% of tasks, compared with 64% among those who chose the original interface.

The difference is 12 percentage points. Participants chose their interface, and completion was the measured outcome. The original headline would require evidence about both learning and causality. Confirm the revised claim with the author.

## 4. Theory · Expose a missing assumption

**Draft**

> For each index, a threshold exists. We can therefore choose one threshold that works for every index.

**Review**

The threshold in the first sentence may depend on the index. The second sentence requires a uniform bound. Is the index set finite, or has the paper established such a bound elsewhere? Keep this as a review comment until the relevant hypothesis or argument is supplied.

## 5. When the best edit is no edit

> We sampled 14 sites twice, once in May and once in October.

For a methods section that already defines the sites, this sentence is clear. Replacing it with “28 independent sites were sampled” would change the sampling unit.
