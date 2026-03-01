import os
path = r'C:\Users\Dhanesh vc\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\imageio_ffmpeg\binaries'
if os.path.exists(path):
    print(os.listdir(path))
else:
    print("Path not found")
