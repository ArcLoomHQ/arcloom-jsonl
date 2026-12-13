# arcloom-jsonl

按运行编号把事件追加到 JSONL 文件，为离线回放和轨迹分析提供原始记录。

**Python 3.9+** · [版本 0.1.0](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom .
```

## 快速开始

写入一个事件并读回类型。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from arcloom.trace import TraceEvent
from arcloom_jsonl import JsonlTrace

with TemporaryDirectory() as folder:
    trace = JsonlTrace(Path(folder))
    trace(TraceEvent("demo", "task", 1, "2026-01-01T00:00:00Z", "started", {}))
    print(json.loads(trace.path_for("demo").read_text(encoding="utf8"))["kind"])
```

预期输出

```text
started
```

## 使用说明

将 `JsonlTrace(Path("results/traces"))` 传给 `profile.build(trace)`，用 `trace.path_for(result.run_id)` 定位文件。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
