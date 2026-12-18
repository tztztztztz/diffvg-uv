# DiffVG UV

本项目基于 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，让你用 uv 安装和管理 DiffVG，支持 CPU 和 CUDA 两种构建方式。

## 使用 uv 安装

在 Linux 项目目录中运行：

```bash
uv add "git+https://github.com/tztztztztz/diffvg-uv.git"
uv run diffvg-check
```

## 选择 CPU 或 CUDA

默认自动检测。要固定构建方式，在使用 DiffVG 的项目的 `pyproject.toml` 中添加以下配置：

```toml
[tool.uv.config-settings-package]
diffvg = { "cmake.define.DIFFVG_BACKEND" = "cpu" }
```

| 配置值 | 构建行为 |
| --- | --- |
| `auto`（默认） | 自动检测本机 CUDA 工具链，可用时编译 CUDA 版，否则编译 CPU 版 |
| `cpu` | 只编译 CPU 版，无需 CUDA Toolkit |
| `cuda` | 强制编译 CUDA 版，缺少所需工具链时安装失败 |

修改配置后运行 `uv sync`。

编译 CUDA 版时，请选择与 CUDA 版本兼容的 GCC。本机已验证的组合包括 CUDA 11.8 搭配 GCC 11，以及 CUDA 12.4 和 13.0 搭配 GCC 13。

默认按构建时可见的 GPU 架构编译，并保留 PTX，方便在其他兼容显卡上运行。没有可见 GPU 或编译器无法识别显卡架构时，会为工具链支持的主要架构编译，耗时较长。

通常无需手动指定架构。如需为其他机器构建，可在首次安装前设置 `CUDAARCHS`，例如 `export CUDAARCHS="80;86"`。

### 验证实际运行设备

```bash
uv run diffvg-check                # 检查默认设备
uv run diffvg-check --device cpu   # 检查 CPU
uv run diffvg-check --device cuda  # 检查 GPU，需要 CUDA 版和可用的 GPU
```

输出中的 `build` 表示编译版本，`device` 表示实际执行渲染和反向传播的设备。例如 `build=cuda | device=cpu` 表示 CUDA 版正在使用 CPU。

CUDA 版也可以在 Python 中切换设备，无需重新编译：

```python
import pydiffvg

pydiffvg.set_use_gpu(False)  # 使用 CPU
pydiffvg.set_use_gpu(True)   # 切回 GPU，需要 PyTorch 能访问 CUDA
print(pydiffvg.get_device())
```

## 相比原版 DiffVG 的改动

- 用 `pyproject.toml` 声明依赖，通过 CMake 自动编译，无需手动运行 `setup.py` 或拉取 Git 子模块。
- CPU 构建不依赖 CUDA 或 Thrust。运行时根据编译结果和 PyTorch 可用设备选择后端。
- 保留原版渲染算法和 `pydiffvg` 接口，新增 `diffvg-check` 验证前向渲染和反向传播。

## Attribution

[`upstream/`](upstream/) 中的渲染器和 PyTorch 接口源自 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，采用 [Apache License 2.0](LICENSE)。源码版本和改动说明见 [NOTICE](NOTICE)。

> Tzu-Mao Li, Michal Lukáč, Michaël Gharbi, and Jonathan Ragan-Kelley. *Differentiable Vector Graphics Rasterization for Editing and Learning*. SIGGRAPH Asia 2020.
