# DiffVG CUDA

在 Linux 上用 `uv add` 安装 [DiffVG](https://github.com/BachiLi/diffvg) 的 CUDA 渲染器和 PyTorch 接口。安装后可以继续使用 `import pydiffvg` 和 `import diffvg`。仓库自带编译所需的上游源码，无需递归克隆、下载模型或安装 CLIPasso。

## 在其他项目中安装

将下面的 `YOUR_ACCOUNT` 替换为 GitHub 用户名。如果你用不同的仓库名，也要替换 `diffvg-cuda`。

```bash
uv add "git+https://github.com/YOUR_ACCOUNT/diffvg-cuda.git" --tag v0.1.0
uv run diffvg-check
```

同一台机器也可以直接从本地 Git 仓库安装。

```bash
uv add "git+file://$HOME/clipso/diffvg-cuda" --tag v0.1.0
uv run diffvg-check
```

分发包名是 `diffvg`。如果项目已从其他路径安装同名包，请先用 `uv remove diffvg` 移除原依赖，再选择一种安装方式。把项目的 `pyproject.toml` 和 `uv.lock` 一起提交，其他机器即可通过 `uv sync --locked` 复现。跨机器共享请使用 GitHub 地址。

## 编译环境

- 已验证 Linux x86-64、Python 3.11、PyTorch 2.5.1+cu124、CUDA Toolkit 12.4.1、RTX 4090 D。其他平台和版本组合尚未验证。
- 需要 NVIDIA 驱动、支持 CUDA 的 PyTorch、带 nvcc 的 CUDA Toolkit、兼容的 C++17 编译器、CMake 3.24 以上及 Ninja 或 Make。PyTorch 自带的运行库不能单独编译 CUDA 扩展。
- 默认编译 SM 89。换架构时在首次安装前设置 `CUDAARCHS`。例如 SM 86 用 `export CUDAARCHS=86`。若需针对多种架构构建，可设置 `export CUDAARCHS='86;89'`。
- 若需指定编译器，可设 `export CUDACXX=/path/to/cuda/bin/nvcc`。否则优先查找 `$CUDA_HOME/bin/nvcc`、`/usr/local/cuda-12.4/bin/nvcc`，最后由 CMake 探测。
- 本仓库用 uv 约束锁定测试环境。作为依赖时，调用方项目自行选择兼容的 PyTorch 版本与 GPU 构建。

首次安装会编译本地扩展。切换架构或工具链后，使用以下命令强制重建，避免复用旧的本地 wheel。

```bash
CUDAARCHS=89 uv sync --locked --reinstall-package diffvg --no-cache
uv run diffvg-check
```

## 验证与使用

`diffvg-check` 在当前可见 GPU 上绘制三次 Bézier 曲线，并对透明度之和反向传播。检查包括输出非空、梯度有限且非零，以及图像和控制点梯度均位于 CUDA。可用 `CUDA_VISIBLE_DEVICES=0 uv run diffvg-check` 选择设备。完整示例见 [check.py](diffvg_tools/check.py)。

## 在本仓库开发

```bash
uv sync --locked
uv run --locked diffvg-check
uv build
```

- `upstream/` 包含上游的 C++、CUDA 头文件和 PyTorch Python 接口。保留原始文件，方便比较和升级。
- `CMakeLists.txt` 使用原生 CUDA 语言支持，将 diffvg.cpp 和 scene.cpp 交给 nvcc，其余源文件由 C++ 编译器构建。Thrust 使用 Toolkit 提供的头文件。
- `pyproject.toml` 通过 scikit-build-core 和 pybind11 隔离构建，生成原生模块、Python 包和检查命令。源码包可移植，编译好的 wheel 受 Python ABI、操作系统及 GPU 架构限制。

本项目只封装渲染器和 PyTorch 接口，未包含 TensorFlow 接口、上游示例应用或 CPU 专用构建。没有改写光栅化算法。

## 来源与许可

原始项目为 [BachiLi/diffvg，提交 85802a7](https://github.com/BachiLi/diffvg/tree/85802a71fbcc72d79cb75716eb4da4392fd09532)。采用 [Apache-2.0](LICENSE)，来源见 [NOTICE](NOTICE)。

学术使用请引用 Tzu-Mao Li、Michal Lukáč、Michaël Gharbi 和 Jonathan Ragan-Kelley 的论文 *Differentiable Vector Graphics Rasterization for Editing and Learning*，ACM Transactions on Graphics，2020。
