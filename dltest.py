import tensorflow as tf
import torch

print("TensorFlow Version:", tf.__version__)
print("TF GPU Available:", tf.config.list_physical_devices('GPU'))

print("PyTorch Version:", torch.__version__)
print("Torch GPU Available:", torch.cuda.is_available())
