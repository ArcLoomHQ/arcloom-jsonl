# arcloom-jsonl

将 `JsonlTrace(Path("results/traces"))` 传给 `profile.build(trace)`，用 `trace.path_for(result.run_id)` 定位文件。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/LittleBlacky/arcloom)
