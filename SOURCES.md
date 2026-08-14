# 数据来源

## 初始目录

- 来源：公开聚合目录 `ys.json`
- 地址：https://raw.githubusercontent.com/curtinlv/PKCUpdateLog/refs/heads/main/ys.json
- 初次整理日期：2026-08-15

## WCRefine 处理

WCRefine 只导入音色目录数据，没有复制来源项目代码。导入过程执行：

1. FV 映射为 `provider=finevoice`、`contentType=celebrity`。
2. Fish 映射为 `provider=fish`、`contentType=human`。
3. 原神只保留 `desc=原神` 的 64 条记录。
4. 日漫只保留 `desc` 包含“日漫”的 1037 条记录。
5. 以 `provider + providerVoiceId` 去重。
6. 统一字段为 `id/name/provider/providerVoiceId/contentType/avatar/description/sourceCategory`。

后续目录更新仍通过 [`scripts/build_catalog.py`](scripts/build_catalog.py) 转换，不直接提交上游原始文件。
