from PIL import Image, ImageStat
def describe(path):
    with Image.open(path) as im:
        rgb=im.convert("RGB")
        return {"size":rgb.size,"mean_rgb":ImageStat.Stat(rgb).mean}
if __name__=="__main__":
    import sys
    print(describe(sys.argv[1]))
