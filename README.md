# DiffVG UV

本项目基于 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，让你用 uv 安装和管理 DiffVG，支持 CPU 和 CUDA 两种构建方式。

## 使用 uv 安装

在 Linux 项目目录中运行：

```bash
uv add "git+https://github.com/tztztztztz/diffvg-uv.git"
uv run diffvg-check
```

默认在可用的 nvcc 和 CUDA Toolkit 12.4 及以上版本下编译 CUDA 版，否则编译 CPU 版。CUDA 默认目标为 SM 89，其他架构可在首次构建时设置 `CUDAARCHS`。

如需固定后端，在使用 DiffVG 的项目的 `pyproject.toml` 中添加以下配置，再运行 `uv sync`。将 `cpu` 换成 `cuda` 可强制使用 CUDA，删除配置则恢复自动检测。

```toml
[tool.uv.config-settings-package]
diffvg = { "cmake.define.DIFFVG_BACKEND" = "cpu" }
```

## 相比原版 DiffVG 的改动

- 用 `pyproject.toml` 声明依赖，通过 CMake 自动编译，无需手动运行 `setup.py` 或拉取 Git 子模块。
- CPU 构建不依赖 CUDA 或 Thrust。运行时根据编译结果和 PyTorch 可用设备选择后端。
- 保留原版渲染算法和 `pydiffvg` 接口，新增 `diffvg-check` 验证前向渲染和反向传播。

## Attribution

[`upstream/`](upstream/) 中的渲染器和 PyTorch 接口源自 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，采用 [Apache License 2.0](LICENSE)。源码版本和改动说明见 [NOTICE](NOTICE)。

> Tzu-Mao Li, Michal Lukáč, Michaël Gharbi, and Jonathan Ragan-Kelley. *Differentiable Vector Graphics Rasterization for Editing and Learning*. SIGGRAPH Asia 2020.
