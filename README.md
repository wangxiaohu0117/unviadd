# unvi-add

把 WorkBuddy 中「检索学校信息 → 写两段原创中文简介 → 提交到 ai_unvi.php」的流程沉淀成的技能包。

## 目录结构

```
SKILL.md                 技能定义与工作流程
scripts/submit_unvi.py   提交脚本（仅标准库，无第三方依赖）
README.md                本说明
```

## 快速使用

1. 将本目录放到技能的加载路径下（例如 `~/.workbuddy/skills/unvi-add/`）。
2. 对话中给出学校中文名，并要求按同样流程处理即可。
3. 也可直接命令行调用脚本：

```bash
python scripts/submit_unvi.py --data-json school.json
```

`school.json` 示例：

```json
{
  "cn_name": "示例大学",
  "en_name": "Example University",
  "short_name": "EXUNIV",
  "website": "https://www.example.ac.kr/",
  "introduce": "约70字的中文简介",
  "brief": "约270字的中文简介"
}
```

## 约定

- 两段简介必须为原创，角度不同，正文中不要写来源或翻译说明。
- `introduce` 和 `brief` 都必须以学校中文名（`cn_name`）开头，开头不能换成“该校”“学院”等称呼。
- 提交前先统计字数（含标点），target 分别为 70 和 270。
- 脚本只提交一次，返回 JSON 中 `status=1` 才算成功；记录 `id` 与实际 `short_name`。
