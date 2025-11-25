import xarray as xr
import rasterio as rio
import numpy as np
import matplotlib.pyplot as plt


img = "./ai4boundaries/images/NL_1022.nc"
mask = "./ai4boundaries/masks/NL_1022.tif"
ds = xr.open_dataset(img) 
#print(ds)

# Select RGB bands (assuming bands 4, 3, 2 correspond to R, G, B)
t = 0  # Select the first time step
B2 = ds['B2'].isel(time=t).values  # Blue
B3 = ds['B3'].isel(time=t).values  # Green
B4 = ds['B4'].isel(time=t).values  # Red
NDVI = ds["NDVI"].isel(time=t).values

# Build RGB composite
rgb = np.dstack((B4, B3, B2))

# Normalize for visualization
rgb_min , rgb_max = np.percentile(rgb,(2,98))
rgb_norm = (rgb - rgb_min) / (rgb_max - rgb_min)
rgb_norm = np.clip(rgb_norm,0,1)

# Load mask
with rio.open(mask) as src:
    mask_data = src.read(1)



# Visualize RGB image and mask
plt.figure(figsize= (14,6))


plt.subplot(1,3,1,)
plt.title("RGB Composite")
plt.imshow(rgb_norm)

plt.subplot(1,3,2)
plt.title("Mask")
plt.imshow(mask_data, cmap='gray')


plt.subplot(1,3,3)
plt.title("NDVI")
plt.imshow(NDVI, cmap="RdYlGn")

plt.show()  
print(rgb_norm.shape, mask_data.shape, NDVI.shape)
