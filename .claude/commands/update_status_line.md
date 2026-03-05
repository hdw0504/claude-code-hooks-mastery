# 更新状态栏数据（Update Status Line Data）

## Purpose

更新或新增会话状态栏中的自定义键值对，以支持通过任意元数据进行动态状态栏定制。

## Variables

- `session_id` - 要更新的唯一会话标识
- `key` - 要在 extras 对象中写入（upsert）的键名
- `value` - 要为该键设置的值

## Instructions

按以下步骤更新会话 JSON 文件 `.claude/data/sessions/{session_id}.json`：
1. 根据给定 `session_id` 定位正确的会话文件
2. 加载现有 JSON 数据
3. 若不存在则创建 `extras` 对象
4. 执行键值对 upsert（存在则更新，不存在则新增）
5. 将更新后的 JSON 保存回文件

## Workflow

1. 从 `$ARGUMENTS` 解析 `session_id`（格式：`session_id key value`）
2. 验证 `.claude/data/sessions/{session_id}.json` 是否存在
3. 读取当前会话数据
4. 若不存在则初始化 `extras` 对象
5. 设置 `extras[key] = value`
6. 以正确格式写回更新后的 JSON
7. 确认更新成功

## Report

报告以下内容：
- 已更新的 Session ID
- 被修改的键
- 旧值（若存在）
- 新设置的值
- 已更新会话文件的完整路径

示例：
```
/update_status_line 4c932bd7-ee06-46e3-b26b-f32f52cc0862 project myapp
/update_status_line 4c932bd7-ee06-46e3-b26b-f32f52cc0862 status debugging
```
