set -e
mkdir -p tmp
for row in "A 470 836" "B 543 724" "C 543 724";do
read p w h <<<"$row"
for i in 0 1 2 3;do
ffmpeg -filter_threads 2 -loglevel error -y -i plates/$p.png -vf "crop=$((w-10)):$((h-10)):$((w*(i%2)+5)):$((h*(i/2)+5)),scale=-1:2304:flags=lanczos,unsharp=5:5:0.36" -pix_fmt rgb24 -f rawvideo tmp/$p$i.raw
done
done
wc -c tmp/*.raw
