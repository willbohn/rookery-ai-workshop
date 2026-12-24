#!/bin/bash
# Run in a disposable X display, never capture the presenter's desktop.
set -eu
if [ "${1:-}" != inside ]; then exec xvfb-run -a -s '-screen 0 1280x740x24' bash "$0" inside; fi
scratch=$(mktemp -d); trap 'rm -rf "$scratch"' EXIT
export TERM=xterm-256color
for name in source moved tired; do
  case $name in
    source) cmd="python3 -c \"import inspect, quest; print(inspect.getsource(quest.simulate))\"";;
    *) cmd="python3 quest.py cases/original.json cases/$name.json";;
  esac
  # Clean shell and terminal title: no user, host, paths or shell history on camera.
  kitty --config NONE --title 'Rookery replay' --override font_size=17 --override initial_window_width=1280 --override initial_window_height=740 --override remember_window_size=no --override background='#112c33' --override foreground='#ffefce' --override window_padding_width=18 \
    bash -c "printf 'ROOKERY  /  LOCAL WORKFLOW\n\n$ %s\n\n' \"\$1\"; sleep 1.5; bash -c \"\$1\"; sleep 12" \
    bash "$cmd" >"$scratch/kitty.log" 2>&1 & pid=$!
  sleep 1; kill -0 "$pid" || { printf 'Terminal did not start\n'; exit 1; }
  ffmpeg -loglevel error -y -f x11grab -draw_mouse 0 -framerate 10 -video_size 1280x740 -i "$DISPLAY" -t 5 -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart "deck/media/term-$name.mp4"
  ffmpeg -loglevel error -y -ss 4 -i "deck/media/term-$name.mp4" -frames:v 1 "deck/media/term-$name.png"
  kill "$pid"; wait "$pid" || true
done
