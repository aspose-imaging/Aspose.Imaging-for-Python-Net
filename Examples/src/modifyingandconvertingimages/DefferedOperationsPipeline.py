import aspose.pycore as aspycore
from aspose.imaging import Image, RasterImage, Point, ImagePipeline
from aspose.imaging.imagefilters.filteroptions import BlendingMode
import os


# Initialization
def get_data_root_dir_local():
	if 'BASE_DIR' in os.environ:
		return os.environ["BASE_DIR"]
	return "."


if 'get_data_root_dir' not in dir():
	get_data_root_dir = get_data_root_dir_local

if 'get_output_dir' not in dir():
	get_output_dir = get_data_root_dir_local

# Example code:
# The path to the documents directory.
data_dir = os.path.join(get_data_root_dir(), 'ModifyingAndConvertingImages')
out_file = os.path.join(get_output_dir(), "result.png")
background_file_path = os.path.join(data_dir, "background.png");
first_overlay_file_path = os.path.join(data_dir, "overlay-1.png");
second_overlay_file_path = os.path.join(data_dir, "overlay-2.png");

with aspycore.as_of(Image.load(background_file_path), RasterImage) as background, \
        aspycore.as_of(Image.load(first_overlay_file_path), RasterImage) as firstOverlay, \
        aspycore.as_of(Image.load(second_overlay_file_path), RasterImage) as secondOverlay:
	
    pipeline = ImagePipeline()
    pipeline.blend(background, firstOverlay, Point(0, 0), 255)
    pipeline.blend(
        background,
        secondOverlay,
        BlendingMode.SCREEN,
        Point(100, 0), 
        255)

    # The target image is not changed before this call.
    pipeline.apply_pending_changes()
    background.save(out_file)

if 'SAVE_OUTPUT' not in os.environ:
	os.remove(out_file)
