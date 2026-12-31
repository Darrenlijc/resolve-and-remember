# 解决并记住 / resolve-and-remember

办公软件有个按钮叫“解决并隐藏”。对面坐的是同事，隐藏没毛病，他记得。对面换成 AI，一隐藏，这句话就白说了。

这个 skill 只改两个字：**解决并记住**。

- 说第一遍，是意见。它照改，顺手记下原来写的是什么、你嫌哪里不好、最后改成了什么。
- 说第二遍，它先改好，再问你一句：就改这里，这份都改，还是以后都这样？
- 选了“以后都这样”，下一份稿子交上来之前，它先拿这些规则自己查一遍。
- 每条规则都带出处：谁说的，哪天说的，管哪些稿子。60 天没用上，自动作废。

## 为什么做它

2026 年 10 月 6 日到 12 月 30 日，我给 AI 写了 4,649 条批注，其中 398 条只有两个字：删除。随机抽 120 条 12 月的批注，54 条是前两个月就说过的。

顺手玩一下：[你和 AI 的年度单曲是哪一首](https://darrenlijc.github.io/resolve-and-remember/)

也可以先试试[《删不掉的页脚》](https://darrenlijc.github.io/resolve-and-remember/delete.html)，看看你要跟 AI 说几遍它才记得住。数字和统计方法都在[数据页](https://darrenlijc.github.io/resolve-and-remember/data.html)，可以下载和引用。

完整的故事：[《AI 负责写，我负责删》](https://dlpairmode.substack.com/p/next-office-remembers-comments)

## 安装

Claude Code：把整个文件夹放进 `~/.claude/skills/`。

    git clone https://github.com/Darrenlijc/resolve-and-remember ~/.claude/skills/resolve-and-remember

别的工具：只要支持 SKILL.md，或者能读文件、跑 Python 3，就能用。只用标准库，不联网。

## 数据在哪

项目文件夹里的 `.remember/`，两个纯文本文件，一个存批注，一个存规则。都是你的，想带走就带走，想删就删。里面有你的原稿片段，**不想公开就把 `.remember/` 加进 `.gitignore`**。

## 它还做不到什么

- 找“以前说过的话”靠的是字面相似，换个说法要靠 AI 自己判断，会漏。
- “太丑了”这种话，写不成规则。
- 刚写出来，还没有大规模测过。有用没用，欢迎来提 issue。

---

## English

Office software has a button that resolves a comment and hides it. That works when a colleague is on the other side, because the colleague remembers. AI doesn't.

This skill logs what was there, what you said and what it became. The second time you say the same thing, it fixes it and asks: just here, everywhere in this draft, or always? "Always" becomes a rule with a source and a scope, checked before the next draft reaches you. Rules unused for 60 days expire.

I wrote it after leaving 4,649 comments on AI drafts in 86 days. 398 of them were one word: delete. [Make your own most-played card](https://darrenlijc.github.io/resolve-and-remember/), or [read the essay](https://pairmode.substack.com/p/next-office-remembers-comments).

Try [the footer that won't go away](https://darrenlijc.github.io/resolve-and-remember/delete.html#en), a one-minute game, or see [the numbers and how I counted](https://darrenlijc.github.io/resolve-and-remember/data-en.html).

It needs Python 3, uses only the standard library and never touches the network. Matching is by wording, so it will miss paraphrases unless the model catches them. It is new and lightly tested.

MIT License. By DL, [Pair Mode](https://pairmode.substack.com).
