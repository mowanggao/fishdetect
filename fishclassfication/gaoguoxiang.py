# -*- coding: utf-8 -*-
import torch
print(torch.__version__)       # 输出版本：2.6.0+cu124
print(torch.cuda.is_available())  # True = 能用GPU / False = 不能用GPU