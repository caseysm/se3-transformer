# Upstream Provenance

This repository is a standalone packaging of NVIDIA's SE(3)-Transformer
implementation from:

- Repository: `NVIDIA/DeepLearningExamples`
- Subtree: `DGLPyTorch/DrugDiscovery/SE3Transformer`
- Source commit used for extraction: `729963d`

The implementation is derived from the SE(3)-Transformer paper code by
Fabian Fuchs:

- Repository: `FabianFuchsML/se3-transformer-public`
- Reference commit used for comparison: `a9010df`

Local changes in this standalone fork:

- Remove `torch.jit.script` and private TorchScript profiling toggles for
  Python 3.14+ compatibility.
- Use modern `e3nn>=0.6.0` instead of NVIDIA's old `e3nn==0.3.3` pin.
- Make DLLogger and W&B logging optional runtime extras instead of mandatory
  import-time dependencies.
- Keep package/import names compatible with RFdiffusion:
  `se3-transformer` / `se3_transformer`.
