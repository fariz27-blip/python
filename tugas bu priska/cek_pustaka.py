try:
    import numpy
    import matplotlib
    import cv2
    from PIL import Image
    print("Semua pustaka sudah terpasang!")
except ImportError as e:
    print("Ada pustaka yang belum terpasang:", e)
