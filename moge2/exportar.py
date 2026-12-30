"""Convierte los pesos oficiales de MoGe-2 (PyTorch) a ONNX, sin modificarlos.

    python exportar.py <clon de microsoft/MoGe> <model.pt> <salida.onnx>

Basado en docs/onnx.md de microsoft/MoGe. Funciona solo con CPU.
Probado con Python 3.11, PyTorch 2.16.0 y microsoft/MoGe 7ff472ddecc2f05fa2efc5396337b3e0de5f7247.
"""
import os
import sys

os.environ["XFORMERS_DISABLED"] = "1"
repo, weights, output = sys.argv[1:4]
sys.path.insert(0, repo)

import onnx
import torch
from moge.model.v2 import MoGeModel

model = MoGeModel.from_pretrained(weights).eval()
model.onnx_compatible_mode = True
with torch.no_grad():
    torch.onnx.export(
        model, (torch.rand(1, 3, 518, 518), torch.tensor(1800)), output,
        input_names=["image", "num_tokens"],
        output_names=["points", "normal", "mask", "metric_scale"],
        dynamic_axes={"image": {0: "batch_size", 2: "height", 3: "width"}},
        opset_version=14, dynamo=False)
onnx.checker.check_model(output)
print(output, os.path.getsize(output))
