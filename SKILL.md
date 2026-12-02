---
name: unvi-add
description: 通过 ai_unvi.php 接口向站点写入学校记录。当用户给出学校名称并要求“获取信息、写简介、提交到 unvi 接口”或要求对多所学校做同样操作时使用。
---

# unvi-add 学校写入技能

通过 HTTP POST 向 `http://xi.jupinzan.com/ai_unvi.php` 写入学校记录，对应数据库表 `think_university`。

## 接口约定

- 地址：`http://xi.jupinzan.com/ai_unvi.php`
- 方式：POST，表单格式 `application/x-www-form-urlencoded` 或 `multipart/form-data`
- 编码：UTF-8；**不支持 JSON 请求体**
- 必填字段：`cn_name`、`en_name`、`short_name`、`website`、`introduce`、`brief`
- 可选字段：`domain`（不传取 `short_name`，冲突自动追加 `-1`、`-2`…）、`full_name`（不传取 `cn_name`）
- 固定值：`is_close=1`（待审核）、`country_id=2`（韩国）
- 长度限制：`cn_name` ≤ 50，`en_name` ≤ 200，`short_name` ≤ 50，`website` ≤ 200
- 返回：成功 `{"status":1,...}`，失败 `{"status":0,"info":"..."}`

> 实际线上接口在 `short_name` 被占用时会自动追加数字后缀（例如 `AICP-325`），并返回 `short_name` 字段；文档示例中的 `domain`/`full_name` 未必出现。提交后必须记录返回的 `id` 和实际 `short_name`。

## 工作流程

1. **确认学校身份**：联网检索学校中文名对应的官方拉丁文名称（作为 `en_name`）和官方简称（作为 `short_name`）。遇到一个中文名对应多所学校时，以官方站点与权威百科的对应关系为准，并在回复中说明判断依据。
2. **确定官网**：使用学校官方域名作为 `website`，优先 `https://`。
3. **撰写两段简介**：
   - `introduce`：约 70 字，从一个角度写（如建校历史、办学定位、地理位置）。
   - `brief`：约 270 字，从完全不同的另一个角度写（如课程、师资、教学特色、国际交流、就业）。
   - **两段都必须以学校中文名（`cn_name`）开头**，开头不能加“该校”“这所学院”等替代称呼或垫词；学校名之后再用逗号或句号接正文。
   - 两段必须原创、角度不同，不要出现“来源”“翻译”“润色”“原文”等说明字样。
   - 按字符数（含标点）控制长度；写完先统计，再提交。
4. **提交**：使用 `scripts/submit_unvi.py`，或按同样方式用标准库 `urllib` 发送表单请求。环境可能没有安装 `requests`，不要依赖它。
5. **核对结果**：检查 `status`，记录 `id` 与实际写入的 `short_name`，向用户汇报。

## 提交脚本用法

```bash
python scripts/submit_unvi.py --cn-name "学校中文名" \
  --en-name "Official Name" --short-name "ABBREV" \
  --website "https://example.ac.kr/" \
  --introduce "70字简介" --brief "270字简介"
```

也可以把字段放进 JSON 文件：

```bash
python scripts/submit_unvi.py --data-json school.json
```

脚本只执行一次提交；不要把提交逻辑放在可被 `import` 执行的顶层代码中，避免重复入库。

## 注意事项

- 接口无鉴权，地址不要扩散到不可信范围。
- 写入后 `is_close=1`，需要后台审核才会前台展示。
- 每所学校只提交一次；重复提交会产生重复记录（简称会自动加后缀，不会覆盖）。
