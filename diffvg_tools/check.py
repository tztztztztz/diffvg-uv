"""Verify that the installed DiffVG wheel can render and differentiate on CUDA."""
import torch
import pydiffvg


def main():
    if not torch.cuda.is_available() or not pydiffvg.get_use_gpu():
        raise RuntimeError("CUDA unavailable. Check the driver and CUDA_VISIBLE_DEVICES.")
    device = torch.device("cuda", torch.cuda.current_device())
    points = torch.tensor([[3., 8.], [9., 25.], [15., 4.], [26., 22.]],
                          device=device, requires_grad=True)
    path = pydiffvg.Path(num_control_points=torch.tensor([2], dtype=torch.int32),
                         points=points, stroke_width=torch.tensor(2.), is_closed=False)
    group = pydiffvg.ShapeGroup(shape_ids=torch.tensor([0]), fill_color=None,
                                stroke_color=torch.tensor([0., 0., 0., 1.]))
    scene = pydiffvg.RenderFunction.serialize_scene(32, 32, [path], [group])
    image = pydiffvg.RenderFunction.apply(32, 32, 2, 2, 0, None, *scene)
    alpha = image[..., 3]
    if not torch.isfinite(image).all() or not 0 < alpha.sum().item() < alpha.numel():
        raise RuntimeError("Invalid DiffVG image.")
    alpha.sum().backward()
    grad = points.grad
    if image.device != device or grad is None or grad.device != device:
        raise RuntimeError("DiffVG did not use the selected GPU.")
    if not torch.isfinite(grad).all() or not grad.abs().sum().item():
        raise RuntimeError("Invalid DiffVG gradients.")
    print(f"DiffVG CUDA forward/backward OK | {torch.cuda.get_device_name(device)} | "
          f"torch {torch.__version__}")


if __name__ == "__main__":
    main()
