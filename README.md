# DiffVG UV

本项目基于 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，让你用 uv 安装和管理 DiffVG，支持 CPU 和 CUDA 两种构建方式。

## 使用 uv 安装

在 Linux 项目目录中运行：

```bash
uv add "git+https://github.com/tztztztztz/diffvg-uv.git"
uv run diffvg-check
```

默认检测 CUDA Toolkit 12.4 及以上版本和可用的 nvcc，找不到时编译 CPU 版。首次安装前可设置 `DIFFVG_BACKEND=cpu` 或 `DIFFVG_BACKEND=cuda` 强制选择。CUDA 默认目标为 SM 89，其他架构可用 `CUDAARCHS` 指定。

## 相比原版 DiffVG 的改动

- 用 `pyproject.toml` 声明依赖，通过 CMake 自动编译，无需手动运行 `setup.py` 或拉取 Git 子模块。
- CPU 构建不依赖 CUDA 或 Thrust。运行时根据编译结果和 PyTorch 可用设备选择后端。
- 保留原版渲染算法和 `pydiffvg` 接口，新增 `diffvg-check` 验证前向渲染和反向传播。

## Attribution

[`upstream/`](upstream/) 中的渲染器和 PyTorch 接口源自 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，采用 [Apache License 2.0](LICENSE)。源码版本和改动说明见 [NOTICE](NOTICE)。

> Tzu-Mao Li, Michal Lukáč, Michaël Gharbi, and Jonathan Ragan-Kelley. *Differentiable Vector Graphics Rasterization for Editing and Learning*. SIGGRAPH Asia 2020.
