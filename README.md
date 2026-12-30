# dowp-models

Modelos de IA convertidos a ONNX para [DowP](https://github.com/MarckDP/DowP). Los archivos están en
[Releases](https://github.com/MarckDP/dowp-models/releases), cada uno con su SHA-256.

> [!IMPORTANT]
> **Solo uso no comercial.** Cada modelo conserva la licencia de sus autores. Este repositorio no
> concede ningún permiso adicional y no está afiliado a Microsoft ni a Waymo.

## MoGe-2 (normales, profundidad y geometría de una imagen)

| Archivo | Modelo original | Tamaño |
|---|---|---|
| `moge2-s.onnx` | [microsoft/moge-2-vits-normal](https://huggingface.co/microsoft/moge-2-vits-normal) | 141 MB |
| `moge2-b.onnx` | [microsoft/moge-2-vitb-normal](https://huggingface.co/microsoft/moge-2-vitb-normal) | 419 MB |
| `moge2-l.onnx` | [microsoft/moge-2-vitl-normal](https://huggingface.co/microsoft/moge-2-vitl-normal) | 1,32 GB |

**Cambios:** solo el formato, de PyTorch a ONNX (FP32, opset 14, tamaño de imagen libre). Los pesos no
se reentrenaron ni se modificaron. El script es [`moge2/exportar.py`](moge2/exportar.py).

**Autores:** Ruicheng Wang y coautores, Microsoft.
[MoGe-2: Accurate Monocular Geometry with Metric Scale and Sharp Details](https://arxiv.org/abs/2507.02546) ·
[código](https://github.com/microsoft/MoGe)

### Licencia y avisos

- **Pesos:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
  ([texto](moge2/LICENSE-CC-BY-NC-SA-4.0.txt)). Estas conversiones se comparten con la misma licencia.
- **Waymo Open Dataset:** these models are released under the
  [Waymo Dataset License Agreement for Non-Commercial Use](moge2/WAYMO-TERMS.txt), and any further
  downstream use or modification of them is subject to the terms of that agreement, including the
  non-commercial restrictions of Section 4.

  > This model was made using the Waymo Open Dataset, provided by Waymo LLC under the Waymo Dataset
  > License Agreement for Non-Commercial Use, available at waymo.com/open/terms
  > (http://waymo.com/open/terms), and your access and use of such work are governed by the terms and
  > conditions therein.
- **Otros datos de entrenamiento:** Argoverse 2, ARKitScenes, Taskonomy, Structured3D, 3D Ken Burns,
  Mid-Air, SYNTHIA, ScanNet++ y Synscapes, entre otros. Varios tienen condiciones no comerciales o solo
  de investigación; quien use los modelos debe revisarlas.

Los modelos se ofrecen tal cual, sin garantías. Si eres titular de derechos y ves un problema, abre un issue.
