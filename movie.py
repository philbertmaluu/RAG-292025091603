import moviepy.editor as mp

# Load video
video_path = "/Users/apple/downloads/Hikvision Smart Parking Solutions - Hikvision Corporate Channel (1080p, h264).mp4"
video = mp.VideoFileClip(video_path)

# OPTION 1: Crop top area (logo strip)
cropped_video = video.crop(x1=0, y1=150, x2=video.w, y2=video.h)

# Save result
cropped_video.write_videofile("video_no_logo.mp4", codec="libx264", audio_codec="aac")
