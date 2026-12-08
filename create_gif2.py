import imageio.v3 as iio
from PIL import Image, ImageOps
import numpy as np

files = ['dog_reaction1.jpg', 'dog_reaction2.jpg', 'dog_reaction3.jpg', 'dog_reaction4.jpg']
images = []

# all images needs to be of same size....so here i set size of all images as (500 x 500)
target_size = (500, 500)

for file in files:
    img = Image.open(file).convert("RGB") # all images of same color channels
    img = ImageOps.pad(img, target_size, color="black") # when shape doesn't match, black bars(edges) will be added
    images.append(np.array(img))

iio.imwrite('dog_meme.gif', images, duration=500, loop=0)
# 'dog_meme.gif' --> new gif file name
# duration=500 --> how long (in milliseconds) each image should show in gif
# loop=0 --> how many times gif should repeat...here we have kept '0', means loop forever
