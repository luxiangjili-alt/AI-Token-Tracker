# AI Token Tracker

本地统计 JSONL 日志中的输入、输出、总 Token 数和缓存命中率。使用 Python 3.8+，无需安装依赖或提供 API 密钥。

## Quick start

Save the following line as `sample.jsonl` in UTF-8.

```json
{"usage":{"cacheHit":750,"cacheMiss":250,"output":200}}
```

Run from the project directory.

```sh
python token_summary.py sample.jsonl
```

Expected output includes 1,000 input tokens, 200 output tokens, 1,200 total tokens and a 75% input cache hit rate.

每行对应一次请求，字段可直接放在顶层或 usage 对象内。至少需要一个示例中的计数字段，缺失字段按零处理。无效记录计入 skipped。请勿使用累计快照，以免重复计算。无有效记录时退出码为 1。

This tool reads local logs only. It does not query account quotas or calculate billing. Keep private logs out of public repositories.

## License

[0BSD](LICENSE)
