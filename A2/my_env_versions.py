#!/usr/bin/env python3

import sys
import jupyterlab
import pandas as pd
import pandas_datareader
import numpy
import matplotlib
import sklearn
import django
import tensorflow
import scipy
import keras
import seaborn
import cv2  # opencv-python
import nltk
import statsmodels

print('Python version:\n{0}'.format(sys.version))
print('jupyterlab:\n{0}'.format(jupyterlab.__version__))
print('pandas:\n{0}'.format(pd.__version__))
print('pandas_datareader:\n{0}'.format(pandas_datareader.__version__), "\n")
print('numpy:\n{0}'.format(numpy.__version__))
print('matplotlib:\n{0}'.format(matplotlib.__version__))
print('sklearn:\n{0}'.format(sklearn.__version__))
print('django:\n{0}'.format(django.get_version()))
print('tensorflow:\n{0}'.format(tensorflow.__version__))
print('scipy:\n{0}'.format(scipy.__version__))
print('keras:\n{0}'.format(keras.__version__))
print('seaborn:\n{0}'.format(seaborn.__version__))
print('nltk:\n{0}'.format(nltk.__version__))
print('statsmodels:\n{0}'.format(statsmodels.__version__))
