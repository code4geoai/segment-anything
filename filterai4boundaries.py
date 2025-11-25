import pandas as pd
import os
from urllib.request import urlretrieve

df = pd.read_csv("./ai4boundaries/ai4boundaries_ftp_urls_all.csv")
#print(df.head())


print("Total records in CSV:", len(df))
# Filter rows where file_id starts with 'NL'
filtered_df = df[df['file_id'].str.startswith('NL')]
# Arrange ascending order by file_id
filtered_df = filtered_df.sort_values(by='file_id', ascending=True)
# print top 10 of filtered_df only file_id column
filtered_df = filtered_df.head(10).copy()
print(filtered_df['file_id'])

base_dir = "./ai4boundaries"
img_dir = os.path.join(base_dir, "images")
mask_dir = os.path.join(base_dir, "masks")

os.makedirs(img_dir, exist_ok=True)
os.makedirs(mask_dir, exist_ok=True)


def download_tiles(df):
    for idx, row in df.iterrows():
        field = row['file_id']
        img_url= row['sentinel2_images_file_url']
        mask_url = row['sentinel2_masks_file_url']

        img_path = os.path.join(img_dir, f"{field}.nc")
        mask_path = os.path.join(mask_dir, f"{field}.tif")

        print(f"Downloading images for field: {field}")
        try:
            urlretrieve(img_url, img_path)
            urlretrieve(mask_url, mask_path)
            print(f"Downloading complete")
        except Exception as e:
            print(f"Error downloading files for {field}: {e}")


download_tiles(filtered_df)
