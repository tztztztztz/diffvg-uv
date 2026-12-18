"""DiffVG UV: select a device supported by both the renderer and PyTorch."""
import diffvg
import torch

use_gpu = diffvg.has_cuda and torch.cuda.is_available()
device = torch.device("cuda" if use_gpu else "cpu")


def set_use_gpu(v):
    set_device("cuda" if v else "cpu")


def get_use_gpu():
    return use_gpu


def set_device(d):
    global device, use_gpu
    selected = torch.device(d)
    if selected.type == "cuda" and not diffvg.has_cuda:
        raise RuntimeError("CPU-only DiffVG build. Set cmake.define.DIFFVG_BACKEND to cuda and rebuild.")
    device = selected
    use_gpu = device.type == "cuda"


def get_device():
    return device
