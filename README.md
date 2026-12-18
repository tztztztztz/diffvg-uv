# DiffVG CUDA

本项目基于 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)，重新整理了 CUDA 渲染器和 PyTorch 接口的构建与打包方式，方便在其他项目中用 uv 安装和管理 DiffVG。

## 使用 uv 安装

在已安装 CUDA Toolkit 的 Linux 环境中，进入你的项目目录运行：

```bash
uv add "git+https://github.com/tztztztztz/diffvg-cuda.git" --tag v0.1.0
```

## 相比原版 DiffVG 的改动

- 用 `pyproject.toml` 声明依赖，uv 会将选定的 Git 提交记录在 `uv.lock` 中。
- 用 CMake 和 scikit-build-core 在安装时自动编译 CUDA 扩展，无需手动运行 `setup.py` 或拉取 Git 子模块。
- 保留原版渲染算法和 `pydiffvg` 接口，新增 `uv run diffvg-check` 检查 GPU 渲染和反向传播。

## Attribution

本项目基于 [BachiLi/diffvg](https://github.com/BachiLi/diffvg)。[`upstream/`](upstream/) 中的渲染算法、C++/CUDA 源码及 PyTorch 接口均来自原项目，未经修改。上游代码采用 [Apache License 2.0](LICENSE)。

本仓库新增了 CUDA 构建配置、uv 打包与依赖管理，以及 GPU 验证工具。具体源码版本和改动说明见 [NOTICE](NOTICE)。

> Tzu-Mao Li, Michal Lukáč, Michaël Gharbi, and Jonathan Ragan-Kelley. *Differentiable Vector Graphics Rasterization for Editing and Learning*. SIGGRAPH Asia 2020.
